"""Multi-period consecutive stock-split detection, share adjustment, and safe DB loading.

All external split confirmation I/O lives in `autopilot.gateways.splits`. This module
is pure domain logic over parsed 13F DataFrames and SQLite persistence helpers.
"""

from __future__ import annotations

import itertools
import logging
import re
from pathlib import Path

import pandas as pd
from sec_13f_analyzer import (
    COMMON_SPLIT_FACTORS,
    FUND_TYPES,
    TARGET_FUNDS,
    create_schema,
    get_connection,
    insert_fund,
    insert_holding,
    insert_security,
)

from autopilot.gateways.splits import SplitConfirmer, YFinanceSplitGateway
from autopilot.models import DetectedSplit

logger = logging.getLogger(__name__)

_PERIOD_RE = re.compile(r"^(\d{4})-Q([1-4])$")

_QUARTER_END_DATES: dict[int, str] = {
    1: "03-31",
    2: "06-30",
    3: "09-30",
    4: "12-31",
}

# Period-scoped ground-truth overrides keyed by (cusip, to_period) -> (factor, split_date).
# Overrides MUST be scoped by `to_period` so a Q2 split is never re-applied in Q3+.
KNOWN_SPLIT_OVERRIDES: dict[tuple[str, str], tuple[float, str]] = {
    ("09857L108", "2026-Q2"): (25.0, "2026-04-02"),  # BKNG 25-for-1
    ("482480100", "2026-Q2"): (10.0, "2026-06-11"),  # KLAC 10-for-1
}


def _parse_period_key(period: str) -> tuple[int, int]:
    """Parse `YYYY-QN` into a sortable `(year, quarter)` tuple."""
    match = _PERIOD_RE.match(period.strip())
    if not match:
        raise ValueError(f"Invalid reporting period format: {period!r}")
    return int(match.group(1)), int(match.group(2))


def period_split_date_window(from_period: str, to_period: str) -> tuple[str, str]:
    """Return inclusive `(start_date, end_date)` for splits between `from_period` and `to_period`.

    Starts on the prior quarter-end date (capturing after-close distributions on quarter-end,
    e.g., `2026-06-30` for `2026-Q2->2026-Q3`) and ends on the target quarter-end date.
    """
    prev_y, prev_q = _parse_period_key(from_period)
    curr_y, curr_q = _parse_period_key(to_period)
    start_date = f"{prev_y}-{_QUARTER_END_DATES[prev_q]}"
    end_date = f"{curr_y}-{_QUARTER_END_DATES[curr_q]}"
    return start_date, end_date


def _format_split_type(factor: float) -> str:
    """Format human-readable split ratio label (e.g., `2-for-1`, `1-for-2 (Reverse)`)."""
    if factor >= 1.0:
        return f"{round(factor)}-for-1"
    inv = round(1.0 / factor)
    return f"1-for-{inv} (Reverse)"


def _clean_optional_str(value: object) -> str | None:
    """Normalize pandas NaN/None/blank string to `None`."""
    if value is None or pd.isna(value):
        return None
    text = str(value).strip()
    if not text or text == "None":
        return None
    return text


def _select_candidate_factor(
    price_ratio: float,
    median_share_ratio: float,
    matched_share_ratios: pd.Series,
) -> tuple[float, bool] | None:
    """Match a CUSIP transition against strict and relaxed passive-holder split rules.

    Returns `(expected_factor, is_strict)` or `None` if no split pattern matches.
    """
    # 1. Strict rule (Project 1 parity: +/-5% price ratio, +/-30% median shares, +/-25% matched)
    strict_matches: list[tuple[float, float]] = []
    for f in COMMON_SPLIT_FACTORS:
        ff = float(f)
        if (
            abs(price_ratio - ff) / ff <= 0.05
            and median_share_ratio > 1.0
            and abs(median_share_ratio - ff) / ff <= 0.30
            and abs(float(matched_share_ratios.median()) - ff) / ff <= 0.25
        ):
            score = abs(float(matched_share_ratios.median()) - ff) / ff + abs(price_ratio - ff) / ff
            strict_matches.append((ff, score))

        rf = 1.0 / ff
        if (
            abs(price_ratio - rf) / rf <= 0.05
            and median_share_ratio < 1.0
            and abs(median_share_ratio - rf) / rf <= 0.30
            and abs(float(matched_share_ratios.median()) - rf) / rf <= 0.25
        ):
            score = abs(float(matched_share_ratios.median()) - rf) / rf + abs(price_ratio - rf) / rf
            strict_matches.append((rf, score))

    if strict_matches:
        strict_matches.sort(key=lambda item: item[1])
        return strict_matches[0][0], True

    # 2. Relaxed passive-holder rule (catches splits with >5% 90-day stock drift when at least
    # one fund held ~exact split-adjusted shares across consecutive quarters).
    if len(matched_share_ratios) < 2:
        return None

    matched_median = float(matched_share_ratios.median())
    relaxed_matches: list[tuple[float, float]] = []
    for f in COMMON_SPLIT_FACTORS:
        ff = float(f)
        if (
            abs(price_ratio - ff) / ff <= 0.30
            and bool((abs(matched_share_ratios - ff) / ff <= 0.05).any())
            and matched_median > 1.25
        ):
            score = abs(matched_median - ff) / ff + abs(price_ratio - ff) / ff
            relaxed_matches.append((ff, score))

        rf = 1.0 / ff
        if (
            abs(price_ratio - rf) / rf <= 0.30
            and bool((abs(matched_share_ratios - rf) / rf <= 0.05).any())
            and matched_median < 0.80
        ):
            score = abs(matched_median - rf) / rf + abs(price_ratio - rf) / rf
            relaxed_matches.append((rf, score))

    if relaxed_matches:
        relaxed_matches.sort(key=lambda item: item[1])
        return relaxed_matches[0][0], False

    return None


def detect_splits_multi_period(
    df: pd.DataFrame,
    *,
    split_gateway: SplitConfirmer | None = None,
    split_cache_path: Path | str | None = None,
) -> tuple[list[DetectedSplit], list[DetectedSplit], list[DetectedSplit]]:
    """Detect and confirm stock splits across every consecutive period pair.

    Returns `(detected_splits, confirmed_splits, unconfirmed_splits)` sorted deterministically
    by `(to_period, confirmation_status != 'CONFIRMED', cusip)`.
    """
    if df.empty:
        return [], [], []

    gateway = split_gateway or YFinanceSplitGateway(cache_path=split_cache_path)

    work = df.copy()
    val_col = "value_usd" if "value_usd" in work.columns else "value"
    name_col = "company_name" if "company_name" in work.columns else "issuer_name"
    if "ticker" not in work.columns:
        work["ticker"] = None
    if "put_call" not in work.columns:
        work["put_call"] = None

    # Exclude options and zero-value/zero-share rows when computing implied share prices
    eq = work[
        (work["put_call"].isna() | (work["put_call"].astype(str).str.strip() == ""))
        & (work[val_col] > 0)
        & (work["shares"] > 0)
    ].copy()
    if eq.empty:
        return [], [], []

    periods = sorted(eq["period"].astype(str).unique(), key=_parse_period_key)
    if len(periods) < 2:
        return [], [], []

    eq["implied_price"] = eq[val_col] / eq["shares"]
    meta = (
        eq.groupby("cusip", as_index=False)
        .agg(ticker=("ticker", "first"), company_name=(name_col, "first"))
        .set_index("cusip")
    )

    detected_splits: list[DetectedSplit] = []

    for p_prev, p_curr in itertools.pairwise(periods):
        pair_eq = eq[eq["period"].isin([p_prev, p_curr])]
        stats = (
            pair_eq.groupby(["cusip", "period"])
            .agg(med_price=("implied_price", "median"), med_shares=("shares", "median"))
            .unstack("period")
        )
        if p_prev not in stats["med_price"].columns or p_curr not in stats["med_price"].columns:
            continue

        stats = stats.dropna(subset=[("med_price", p_prev), ("med_price", p_curr)])
        prev_sh = pair_eq[pair_eq["period"] == p_prev].set_index(["cusip", "fund_cik"])["shares"]
        curr_sh = pair_eq[pair_eq["period"] == p_curr].set_index(["cusip", "fund_cik"])["shares"]
        matched_all = (curr_sh / prev_sh).dropna()
        start_date, end_date = period_split_date_window(p_prev, p_curr)

        for cusip, row in stats.iterrows():
            cusip_str = str(cusip)
            ticker = (
                _clean_optional_str(meta.loc[cusip_str, "ticker"])
                if cusip_str in meta.index
                else None
            )
            company = (
                _clean_optional_str(meta.loc[cusip_str, "company_name"])
                if cusip_str in meta.index
                else None
            )

            # Period-scoped overrides first
            if (cusip_str, p_curr) in KNOWN_SPLIT_OVERRIDES:
                ov_factor, ov_date = KNOWN_SPLIT_OVERRIDES[(cusip_str, p_curr)]
                detected_splits.append(
                    DetectedSplit(
                        cusip=cusip_str,
                        ticker=ticker,
                        company_name=company,
                        split_factor=float(ov_factor),
                        split_type=_format_split_type(float(ov_factor)),
                        detection_source="OVERRIDE",
                        confirmation_status="CONFIRMED",
                        split_date=ov_date,
                        applied=True,
                        from_period=p_prev,
                        to_period=p_curr,
                    )
                )
                continue

            p1 = float(row[("med_price", p_prev)])
            p2 = float(row[("med_price", p_curr)])
            s1 = float(row[("med_shares", p_prev)])
            s2 = float(row[("med_shares", p_curr)])
            if p2 <= 0 or s1 <= 0:
                continue

            pr = p1 / p2
            sr = s2 / s1
            if cusip_str in matched_all.index.get_level_values(0):
                cusip_rs = matched_all.loc[cusip_str]
                if isinstance(cusip_rs, int | float):
                    cusip_rs = pd.Series([float(cusip_rs)])
            else:
                cusip_rs = pd.Series([sr])

            matched = _select_candidate_factor(pr, sr, cusip_rs)
            if matched is None:
                continue

            expected_factor, is_strict = matched
            status, split_date, confirmed_factor = gateway.confirm_split(
                ticker,
                expected_factor,
                from_period=p_prev,
                to_period=p_curr,
                start_date=start_date,
                end_date=end_date,
            )

            if status == "CONFIRMED":
                final_factor = float(confirmed_factor or expected_factor)
                detected_splits.append(
                    DetectedSplit(
                        cusip=cusip_str,
                        ticker=ticker,
                        company_name=company,
                        split_factor=final_factor,
                        split_type=_format_split_type(final_factor),
                        detection_source="AUTO",
                        confirmation_status="CONFIRMED",
                        split_date=split_date,
                        applied=True,
                        from_period=p_prev,
                        to_period=p_curr,
                    )
                )
            elif is_strict:
                detected_splits.append(
                    DetectedSplit(
                        cusip=cusip_str,
                        ticker=ticker,
                        company_name=company,
                        split_factor=float(expected_factor),
                        split_type=_format_split_type(float(expected_factor)),
                        detection_source="AUTO",
                        confirmation_status="UNCONFIRMED",
                        split_date=None,
                        applied=False,
                        from_period=p_prev,
                        to_period=p_curr,
                    )
                )
            else:
                logger.debug(
                    "Relaxed split candidate unconfirmed (suppressed): "
                    "CUSIP=%s ticker=%s transition=%s->%s",
                    cusip_str,
                    ticker,
                    p_prev,
                    p_curr,
                )

    detected_splits.sort(
        key=lambda s: (
            s.to_period or "",
            s.confirmation_status != "CONFIRMED",
            s.cusip,
        )
    )
    confirmed_splits = [s for s in detected_splits if s.confirmation_status == "CONFIRMED"]
    unconfirmed_splits = [s for s in detected_splits if s.confirmation_status != "CONFIRMED"]
    return detected_splits, confirmed_splits, unconfirmed_splits


def apply_multi_period_splits(
    df: pd.DataFrame,
    confirmed_splits: list[DetectedSplit],
) -> pd.DataFrame:
    """Apply cumulative split factors to all periods earlier than each split's `to_period`.

    Never modifies `value_usd`/`value`. Each `(period, cusip)` cell is scaled once by the
    product of all confirmed splits occurring in subsequent periods so all quarters rest on
    a uniform post-split share basis.
    """
    work = df.copy()
    if work.empty or not confirmed_splits:
        return work

    periods = sorted(work["period"].astype(str).unique(), key=_parse_period_key)
    period_rank = {p: _parse_period_key(p) for p in periods}

    cum_factor: dict[tuple[str, str], float] = {}
    splits_by_transition: dict[tuple[str, str], int] = {}

    for sp in confirmed_splits:
        if not sp.applied or sp.split_factor <= 0 or not sp.to_period:
            continue
        target_rank = _parse_period_key(sp.to_period)
        trans_key = (sp.from_period or "?", sp.to_period)
        splits_by_transition[trans_key] = splits_by_transition.get(trans_key, 0) + 1
        for p in periods:
            if period_rank[p] < target_rank:
                cell = (p, sp.cusip)
                cum_factor[cell] = cum_factor.get(cell, 1.0) * float(sp.split_factor)

    if not cum_factor:
        return work

    pair_series = pd.Series(
        list(zip(work["period"].astype(str), work["cusip"].astype(str), strict=False)),
        index=work.index,
    )
    factors = pair_series.map(cum_factor)
    mask = factors.notna() & (work["shares"] > 0)

    if mask.any():
        work.loc[mask, "shares"] = (
            (work.loc[mask, "shares"] * factors.loc[mask]).round().astype("int64").clip(lower=1)
        )
        logger.info(
            "Applied cumulative multi-period split adjustments to %d holding row(s) "
            "across %d transition(s): %s",
            int(mask.sum()),
            len(splits_by_transition),
            ", ".join(
                f"{fp}->{tp} ({cnt} splits)"
                for (fp, tp), cnt in sorted(splits_by_transition.items())
            ),
        )
    return work


def _compute_portfolio_and_qoq_metrics_no_resplit(df: pd.DataFrame) -> pd.DataFrame:
    """Compute `pct_of_portfolio`, `qoq_change_flag`, `is_new_listing`, and `EXITED` rows.

    Expects shares in `df` to have already been split-adjusted across all loaded periods.
    """
    work = df.copy()
    if "value_usd" not in work.columns and "value" in work.columns:
        work["value_usd"] = work["value"]

    work["put_call"] = work["put_call"].apply(
        lambda x: str(x).strip() if pd.notna(x) and str(x).strip() != "" else None
    )

    all_periods = sorted(work["period"].astype(str).unique(), key=_parse_period_key)
    held_cusips_by_period: dict[str, set[str]] = {}
    for p in all_periods:
        sub_p = work[(work["period"] == p) & (work["value_usd"] > 0) & (work["shares"] > 0)]
        held_cusips_by_period[p] = set(sub_p["cusip"].unique())

    period_totals = work.groupby(["fund_cik", "period"])["value_usd"].transform("sum")
    work["pct_of_portfolio"] = (
        ((work["value_usd"] / period_totals.replace(0, pd.NA)) * 100.0).fillna(0.0).round(6)
    )

    result_frames: list[pd.DataFrame] = []

    for _fund_cik, fund_df in work.groupby("fund_cik", sort=False):
        periods = sorted(fund_df["period"].astype(str).unique(), key=_parse_period_key)
        prev_lookup: dict[tuple[str, str | None], dict] | None = None

        for period in periods:
            curr_df = fund_df[fund_df["period"] == period].copy()
            curr_lookup: dict[tuple[str, str | None], dict] = {}
            flags: list[str | None] = []
            new_listing_flags: list[int | None] = []

            p_idx = all_periods.index(period)
            prior_held_cusips: set[str] | None = (
                held_cusips_by_period[all_periods[p_idx - 1]] if p_idx > 0 else None
            )

            for row in curr_df.to_dict("records"):
                key = (row["cusip"], row["put_call"])
                curr_lookup[key] = row
                if prior_held_cusips is None:
                    new_listing_flags.append(None)
                else:
                    new_listing_flags.append(0 if row["cusip"] in prior_held_cusips else 1)

                if prev_lookup is None:
                    flags.append(None)
                elif key not in prev_lookup or prev_lookup[key]["shares"] == 0:
                    flags.append("NEW")
                else:
                    prev_shares = prev_lookup[key]["shares"]
                    if row["shares"] > prev_shares:
                        flags.append("INCREASED")
                    elif row["shares"] < prev_shares:
                        flags.append("DECREASED")
                    else:
                        flags.append("UNCHANGED")

            curr_df["qoq_change_flag"] = flags
            curr_df["is_new_listing"] = new_listing_flags
            result_frames.append(curr_df)

            if prev_lookup is not None:
                exited_rows: list[dict] = []
                for key, prev_row in prev_lookup.items():
                    if key not in curr_lookup and prev_row["shares"] > 0:
                        exited = dict(prev_row)
                        exited["period"] = period
                        exited["value"] = 0
                        exited["value_usd"] = 0
                        exited["shares"] = 0
                        exited["pct_of_portfolio"] = 0.0
                        exited["qoq_change_flag"] = "EXITED"
                        exited["is_new_listing"] = 0
                        exited_rows.append(exited)
                if exited_rows:
                    result_frames.append(pd.DataFrame(exited_rows))

            prev_lookup = curr_lookup

    return pd.concat(result_frames, ignore_index=True)


def insert_holdings_without_resplit(
    df: pd.DataFrame,
    *,
    db_path: Path | str,
    funds_map: dict[str, str] | None = None,
) -> None:
    """Persist split-adjusted holdings into SQLite without re-running single-split logic."""
    if df.empty:
        logger.warning("insert_holdings_without_resplit received empty DataFrame; skipping insert.")
        return

    resolved_db = str(db_path)
    create_schema(db_path=resolved_db)
    enriched_df = _compute_portfolio_and_qoq_metrics_no_resplit(df)

    cik_to_name = {cik.strip().zfill(10): name for name, cik in TARGET_FUNDS.items()}
    if funds_map:
        for name, cik in funds_map.items():
            cik_to_name[cik.strip().zfill(10)] = name

    conn = get_connection(db_path=resolved_db)
    try:
        with conn:
            fund_ids: dict[str, int] = {}
            for fund_cik in enriched_df["fund_cik"].unique():
                cik_norm = str(fund_cik).strip().zfill(10)
                fund_name = cik_to_name.get(cik_norm)
                if not fund_name and "fund_name" in enriched_df.columns:
                    sub = enriched_df.loc[enriched_df["fund_cik"] == fund_cik, "fund_name"].dropna()
                    fund_name = str(sub.iloc[0]) if not sub.empty else f"CIK {fund_cik}"
                fund_type = FUND_TYPES.get(cik_norm, "Hedge Fund")
                fund_ids[fund_cik] = insert_fund(
                    fund_cik,
                    fund_name or f"CIK {fund_cik}",
                    fund_type,
                    _conn=conn,
                )

            for (fund_cik, period), _ in enriched_df.groupby(["fund_cik", "period"]):
                conn.execute(
                    "DELETE FROM Fact_Holdings WHERE fund_id = ? AND period = ?",
                    (fund_ids[fund_cik], period),
                )

            security_ids: dict[str, int] = {}
            sec_cols = [
                c
                for c in [
                    "cusip",
                    "ticker",
                    "company_name",
                    "issuer_name",
                    "security_class",
                    "title_of_class",
                    "sector",
                ]
                if c in enriched_df.columns
            ]
            unique_sec_df = enriched_df[sec_cols].drop_duplicates(subset=["cusip"])
            for sec_row in unique_sec_df.to_dict("records"):
                cusip = sec_row["cusip"]
                ticker = sec_row.get("ticker")
                company_name = sec_row.get("company_name") or sec_row.get("issuer_name")
                security_class = sec_row.get("security_class") or sec_row.get("title_of_class")
                sector = sec_row.get("sector") or "Unknown"
                security_ids[cusip] = insert_security(
                    cusip=cusip,
                    ticker=ticker if pd.notna(ticker) else None,
                    company_name=company_name if pd.notna(company_name) else None,
                    sector=sector if pd.notna(sector) else "Unknown",
                    security_class=security_class if pd.notna(security_class) else None,
                    _conn=conn,
                )

            for row in enriched_df.to_dict("records"):
                put_call_val = row.get("put_call")
                put_call_clean = (
                    str(put_call_val)
                    if pd.notna(put_call_val) and put_call_val is not None
                    else None
                )
                flag_val = row.get("qoq_change_flag")
                flag_clean = str(flag_val) if pd.notna(flag_val) and flag_val is not None else None
                new_list_val = row.get("is_new_listing")
                new_list_clean = (
                    int(new_list_val)
                    if pd.notna(new_list_val) and new_list_val is not None
                    else None
                )
                insert_holding(
                    fund_id=fund_ids[row["fund_cik"]],
                    security_id=security_ids[row["cusip"]],
                    period=str(row["period"]),
                    value_usd=int(row["value_usd"]),
                    shares=int(row["shares"]),
                    pct_of_portfolio=float(row["pct_of_portfolio"]),
                    qoq_change_flag=flag_clean,
                    put_call=put_call_clean,
                    is_new_listing=new_list_clean,
                    _conn=conn,
                )

            conn.execute(
                "DELETE FROM Dim_Security "
                "WHERE security_id NOT IN (SELECT DISTINCT security_id FROM Fact_Holdings)"
            )

        logger.info(
            "Loaded %d funds, %d securities, and %d holding records into %s",
            len(fund_ids),
            len(security_ids),
            len(enriched_df),
            resolved_db,
        )
    finally:
        conn.close()

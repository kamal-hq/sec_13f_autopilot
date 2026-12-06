"""Offline unit tests for multi-period consecutive split detection, adjustment, and caching."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

import pandas as pd
from sec_13f_analyzer import TARGET_FUNDS, get_convergence_signals

from autopilot.gateways.splits import YFinanceSplitGateway
from autopilot.splits import (
    apply_multi_period_splits,
    detect_splits_multi_period,
    insert_holdings_without_resplit,
)

FIVE_FUNDS: list[tuple[str, str]] = [
    ("Berkshire Hathaway", TARGET_FUNDS["Berkshire Hathaway"]),
    ("Renaissance Technologies", TARGET_FUNDS["Renaissance Technologies"]),
    ("Citadel Advisors", TARGET_FUNDS["Citadel Advisors"]),
    ("Two Sigma Investments", TARGET_FUNDS["Two Sigma Investments"]),
    ("Bridgewater Associates", TARGET_FUNDS["Bridgewater Associates"]),
]


def _make_row(
    fund_name: str,
    fund_cik: str,
    period: str,
    cusip: str,
    ticker: str,
    company_name: str,
    shares: int,
    price: float,
    sector: str = "Technology",
) -> dict[str, Any]:
    val = round(shares * price)
    return {
        "fund_cik": fund_cik,
        "fund_name": fund_name,
        "period": period,
        "cusip": cusip,
        "ticker": ticker,
        "company_name": company_name,
        "issuer_name": company_name,
        "security_class": "COM",
        "title_of_class": "COM",
        "sector": sector,
        "shares": int(shares),
        "value": val,
        "value_usd": val,
        "put_call": None,
    }


def test_three_period_splits_q1_q2_and_q2_q3_no_double_adjustment(tmp_path: Path) -> None:
    """Q1->Q2 overrides (BKNG, KLAC) are not double-adjusted in Q3; Q2->Q3 splits (MNST, CRWD)
    adjust Q1 & Q2 shares and eliminate false-positive Q3 convergence signals.
    """
    rows: list[dict[str, Any]] = []

    for idx, (fname, fcik) in enumerate(FIVE_FUNDS):
        # BKNG (09857L108): 25:1 split between Q1 and Q2 ($4000 -> $160), steady Q2->Q3.
        # Fund 0 trims in Q2; all funds flat/trim in Q3.
        q1_bkng_sh = 100 + idx * 10
        q2_bkng_sh = (q1_bkng_sh * 25) - (50 if idx == 0 else 0)
        q3_bkng_sh = q2_bkng_sh
        rows.append(
            _make_row(
                fname, fcik, "2026-Q1", "09857L108", "BKNG", "BOOKING HLDGS", q1_bkng_sh, 4000.0
            )
        )
        rows.append(
            _make_row(
                fname, fcik, "2026-Q2", "09857L108", "BKNG", "BOOKING HLDGS", q2_bkng_sh, 160.0
            )
        )
        rows.append(
            _make_row(
                fname, fcik, "2026-Q3", "09857L108", "BKNG", "BOOKING HLDGS", q3_bkng_sh, 162.0
            )
        )

        # KLAC (482480100): 10:1 split between Q1 and Q2 ($1500 -> $150), steady Q2->Q3.
        q1_klac_sh = 200 + idx * 20
        q2_klac_sh = q1_klac_sh * 10
        q3_klac_sh = q2_klac_sh
        rows.append(
            _make_row(fname, fcik, "2026-Q1", "482480100", "KLAC", "KLA CORP", q1_klac_sh, 1500.0)
        )
        rows.append(
            _make_row(fname, fcik, "2026-Q2", "482480100", "KLAC", "KLA CORP", q2_klac_sh, 150.0)
        )
        rows.append(
            _make_row(fname, fcik, "2026-Q3", "482480100", "KLAC", "KLA CORP", q3_klac_sh, 155.0)
        )

        # MNST (61174X109): flat Q1->Q2, 2:1 split in Q2->Q3 with ~15% price drift ($96 -> $41.60).
        # One passive fund keeps exact 2.0x shares; others trim slightly post-split (1.90-1.95x).
        q1_mnst_sh = 1000 + idx * 100
        q2_mnst_sh = q1_mnst_sh
        mnst_mult = 2.0 if idx == 0 else (1.95 - idx * 0.02)
        q3_mnst_sh = round(q2_mnst_sh * mnst_mult)
        rows.append(
            _make_row(
                fname, fcik, "2026-Q1", "61174X109", "MNST", "MONSTER BEVERAGE", q1_mnst_sh, 72.0
            )
        )
        rows.append(
            _make_row(
                fname, fcik, "2026-Q2", "61174X109", "MNST", "MONSTER BEVERAGE", q2_mnst_sh, 96.0
            )
        )
        rows.append(
            _make_row(
                fname, fcik, "2026-Q3", "61174X109", "MNST", "MONSTER BEVERAGE", q3_mnst_sh, 41.6
            )
        )

        # CRWD (22788C105): flat Q1->Q2, 4:1 split in Q2->Q3 with +38.9% rally ($763->$265).
        # One passive fund holds exact 4.0x shares; others trim post-split (3.80-3.92x).
        q1_crwd_sh = 500 + idx * 50
        q2_crwd_sh = q1_crwd_sh
        crwd_mult = 4.0 if idx == 0 else (3.94 - idx * 0.03)
        q3_crwd_sh = round(q2_crwd_sh * crwd_mult)
        rows.append(
            _make_row(fname, fcik, "2026-Q1", "22788C105", "CRWD", "CROWDSTRIKE", q1_crwd_sh, 390.0)
        )
        rows.append(
            _make_row(fname, fcik, "2026-Q2", "22788C105", "CRWD", "CROWDSTRIKE", q2_crwd_sh, 763.0)
        )
        rows.append(
            _make_row(fname, fcik, "2026-Q3", "22788C105", "CRWD", "CROWDSTRIKE", q3_crwd_sh, 265.0)
        )

    df = pd.DataFrame(rows)
    expected_total_value = int(df["value_usd"].sum())

    fake_splits = {
        "MNST": {"2026-08-11": 2.0},
        "CRWD": {"2026-07-02": 4.0},
    }
    gateway = YFinanceSplitGateway(
        cache_path=tmp_path / "split_cache.json",
        fetcher=lambda t: fake_splits.get(t, {}),
    )
    detected, confirmed, unconfirmed = detect_splits_multi_period(df, split_gateway=gateway)

    assert len(unconfirmed) == 0
    assert len(detected) == 4
    conf_by_key = {(s.ticker, s.to_period): s for s in confirmed}
    assert set(conf_by_key.keys()) == {
        ("BKNG", "2026-Q2"),
        ("KLAC", "2026-Q2"),
        ("MNST", "2026-Q3"),
        ("CRWD", "2026-Q3"),
    }
    assert conf_by_key[("MNST", "2026-Q3")].split_factor == 2.0
    assert conf_by_key[("CRWD", "2026-Q3")].split_factor == 4.0

    adjusted = apply_multi_period_splits(df, confirmed)
    db_path = tmp_path / "autopilot.db"
    insert_holdings_without_resplit(adjusted, db_path=db_path)

    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        tot_val = conn.execute("SELECT SUM(value_usd) AS s FROM Fact_Holdings").fetchone()["s"]
        assert int(tot_val) == expected_total_value

        # Verify BKNG Q1 scaled by 25x (not 625x!) and Q2/Q3 unscaled
        bkng_f0 = conn.execute(
            """
            SELECT h.period, h.shares, h.qoq_change_flag
            FROM Fact_Holdings h
            JOIN Dim_Security s ON s.security_id = h.security_id
            JOIN Dim_Fund f ON f.fund_id = h.fund_id
            WHERE s.ticker = 'BKNG' AND f.cik = ?
            ORDER BY h.period
            """,
            (FIVE_FUNDS[0][1],),
        ).fetchall()
        assert [(r["period"], r["shares"], r["qoq_change_flag"]) for r in bkng_f0] == [
            ("2026-Q1", 100 * 25, None),
            ("2026-Q2", 100 * 25 - 50, "DECREASED"),
            ("2026-Q3", 100 * 25 - 50, "UNCHANGED"),
        ]

        # Verify MNST scaled 2x in BOTH Q1 and Q2, leaving passive fund UNCHANGED & others DECREASED
        mnst_q3 = conn.execute(
            """
            SELECT f.cik, h.shares, h.qoq_change_flag
            FROM Fact_Holdings h
            JOIN Dim_Security s ON s.security_id = h.security_id
            JOIN Dim_Fund f ON f.fund_id = h.fund_id
            WHERE s.ticker = 'MNST' AND h.period = '2026-Q3'
            ORDER BY f.cik
            """
        ).fetchall()
        mnst_by_cik = {r["cik"]: r["qoq_change_flag"] for r in mnst_q3}
        assert mnst_by_cik[FIVE_FUNDS[0][1]] == "UNCHANGED"
        for _, fcik in FIVE_FUNDS[1:]:
            assert mnst_by_cik[fcik] == "DECREASED"

        mnst_q1 = conn.execute(
            """
            SELECT h.shares FROM Fact_Holdings h
            JOIN Dim_Security s ON s.security_id = h.security_id
            JOIN Dim_Fund f ON f.fund_id = h.fund_id
            WHERE s.ticker = 'MNST' AND f.cik = ? AND h.period = '2026-Q1'
            """,
            (FIVE_FUNDS[0][1],),
        ).fetchone()
        assert int(mnst_q1["shares"]) == 2000

    # No false-positive convergence signals for MNST or CRWD in 2026-Q3
    sig_df = get_convergence_signals("2026-Q3", min_funds=4, db_path=str(db_path))
    if not sig_df.empty:
        assert "MNST" not in set(sig_df["ticker"].dropna())
        assert "CRWD" not in set(sig_df["ticker"].dropna())


def test_cumulative_two_splits_same_security_across_three_periods(tmp_path: Path) -> None:
    """A security splitting 2:1 in Q1->Q2 and 3:1 in Q2->Q3 scales Q1 shares by 6x and Q2 by 3x."""
    rows: list[dict[str, Any]] = []
    for idx, (fname, fcik) in enumerate(FIVE_FUNDS):
        base = 100 * (idx + 1)
        # Q1=$600 -> (2:1 in Q2) -> Q2=$300 -> (3:1 in Q3) -> Q3=$100
        # Fund 0 stays unchanged across all 3 quarters; Funds 1..4 sell 10 shares in Q3
        q1_sh = base
        q2_sh = base * 2
        q3_sh = base * 6 if idx == 0 else (base * 6 - 10)
        rows.append(
            _make_row(fname, fcik, "2026-Q1", "999999100", "TWOS", "TWO SPLITS CO", q1_sh, 600.0)
        )
        rows.append(
            _make_row(fname, fcik, "2026-Q2", "999999100", "TWOS", "TWO SPLITS CO", q2_sh, 300.0)
        )
        rows.append(
            _make_row(fname, fcik, "2026-Q3", "999999100", "TWOS", "TWO SPLITS CO", q3_sh, 100.0)
        )

    df = pd.DataFrame(rows)
    gateway = YFinanceSplitGateway(
        cache_path=tmp_path / "split_cache.json",
        fetcher=lambda t: {"2026-05-10": 2.0, "2026-08-15": 3.0} if t == "TWOS" else {},
    )
    _, confirmed, _ = detect_splits_multi_period(df, split_gateway=gateway)
    assert [(s.from_period, s.to_period, s.split_factor) for s in confirmed] == [
        ("2026-Q1", "2026-Q2", 2.0),
        ("2026-Q2", "2026-Q3", 3.0),
    ]

    adjusted = apply_multi_period_splits(df, confirmed)
    db_path = tmp_path / "cumulative.db"
    insert_holdings_without_resplit(adjusted, db_path=db_path)

    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        f0_rows = conn.execute(
            """
            SELECT h.period, h.shares, h.qoq_change_flag
            FROM Fact_Holdings h
            JOIN Dim_Fund f ON f.fund_id = h.fund_id
            WHERE f.cik = ?
            ORDER BY h.period
            """,
            (FIVE_FUNDS[0][1],),
        ).fetchall()
        assert [(r["period"], r["shares"], r["qoq_change_flag"]) for r in f0_rows] == [
            ("2026-Q1", 600, None),
            ("2026-Q2", 600, "UNCHANGED"),
            ("2026-Q3", 600, "UNCHANGED"),
        ]

        f1_q3 = conn.execute(
            """
            SELECT h.shares, h.qoq_change_flag
            FROM Fact_Holdings h
            JOIN Dim_Fund f ON f.fund_id = h.fund_id
            WHERE f.cik = ? AND h.period = '2026-Q3'
            """,
            (FIVE_FUNDS[1][1],),
        ).fetchone()
        assert (int(f1_q3["shares"]), f1_q3["qoq_change_flag"]) == (1190, "DECREASED")


def test_split_gateway_cache_first_and_period_scoped_isolation(tmp_path: Path) -> None:
    """Gateway hits cache first, isolates UNCONFIRMED by period transition, and respects offline."""
    cache_path = tmp_path / "split_cache.json"
    cache_path.write_text(
        json.dumps(
            {
                "TDUP": {
                    "confirmation_status": "UNCONFIRMED",
                    "expected_factor": 0.5,
                    "split_date": None,
                },
                "MNST|2026-Q2->2026-Q3": {
                    "confirmation_status": "CONFIRMED",
                    "confirmed_factor": 2.0,
                    "expected_factor": 2.0,
                    "from_period": "2026-Q2",
                    "split_date": "2026-08-11",
                    "to_period": "2026-Q3",
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    calls: list[str] = []

    def counting_fetcher(ticker: str) -> dict[str, float]:
        calls.append(ticker)
        if ticker == "TDUP":
            return {"2026-08-05": 0.5}
        return {}

    gw = YFinanceSplitGateway(cache_path=cache_path, fetcher=counting_fetcher)

    # 1. Period-scoped hit -> zero fetcher calls
    assert gw.confirm_split(
        "MNST",
        2.0,
        from_period="2026-Q2",
        to_period="2026-Q3",
        start_date="2026-06-30",
        end_date="2026-09-30",
    ) == ("CONFIRMED", "2026-08-11", 2.0)
    assert calls == []

    # 2. Legacy Q1->Q2 UNCONFIRMED cache hit -> zero fetcher calls
    assert gw.confirm_split(
        "TDUP",
        0.5,
        from_period="2026-Q1",
        to_period="2026-Q2",
        start_date="2026-03-31",
        end_date="2026-06-30",
    ) == ("UNCONFIRMED", None, None)
    assert calls == []

    # 3. Same ticker in Q2->Q3 is NOT blocked by legacy Q1->Q2 UNCONFIRMED entry
    assert gw.confirm_split(
        "TDUP",
        0.5,
        from_period="2026-Q2",
        to_period="2026-Q3",
        start_date="2026-06-30",
        end_date="2026-09-30",
    ) == ("CONFIRMED", "2026-08-05", 0.5)
    assert calls == ["TDUP"]

    # Subsequent Q2->Q3 call is served from period-scoped cache
    assert gw.confirm_split(
        "TDUP",
        0.5,
        from_period="2026-Q2",
        to_period="2026-Q3",
        start_date="2026-06-30",
        end_date="2026-09-30",
    ) == ("CONFIRMED", "2026-08-05", 0.5)
    assert calls == ["TDUP"]

    # 4. offline=True never calls fetcher and never mutates cache
    offline_gw = YFinanceSplitGateway(cache_path=cache_path, offline=True, fetcher=counting_fetcher)
    assert offline_gw.confirm_split(
        "CRWD",
        4.0,
        from_period="2026-Q2",
        to_period="2026-Q3",
        start_date="2026-06-30",
        end_date="2026-09-30",
    ) == ("UNCONFIRMED", None, None)
    assert calls == ["TDUP"]
    saved = json.loads(cache_path.read_text(encoding="utf-8"))
    assert "CRWD|2026-Q2->2026-Q3" not in saved
    assert saved["TDUP"]["confirmation_status"] == "UNCONFIRMED"


def test_relaxed_unconfirmed_candidate_not_added_to_unconfirmed_splits(tmp_path: Path) -> None:
    """Relaxed unconfirmed candidates are cached negatively without polluting unconfirmed_splits,
    whereas strict (+/-5%) unconfirmed candidates are still surfaced.
    """
    rows: list[dict[str, Any]] = []
    for idx, (fname, fcik) in enumerate(FIVE_FUNDS[:3]):
        # Relaxed-only volatile stock: Q2=$100 -> Q3=$42 (pr=2.38, >5% off 2.0), one fund 2.0x
        sh_q2 = 1000
        sh_q3_vol = 2000 if idx == 0 else (1800 if idx == 1 else 1700)
        rows.append(
            _make_row(fname, fcik, "2026-Q2", "111111101", "VOLT", "VOLATILE CO", sh_q2, 100.0)
        )
        rows.append(
            _make_row(fname, fcik, "2026-Q3", "111111101", "VOLT", "VOLATILE CO", sh_q3_vol, 42.0)
        )

        # Strict +/-5% candidate: Q2=$100 -> Q3=$50 (pr=2.0), all funds ~2.0x
        sh_q3_str = 2000 if idx < 2 else 1980
        rows.append(
            _make_row(fname, fcik, "2026-Q2", "222222202", "STRC", "STRICT CAND CO", sh_q2, 100.0)
        )
        rows.append(
            _make_row(
                fname, fcik, "2026-Q3", "222222202", "STRC", "STRICT CAND CO", sh_q3_str, 50.0
            )
        )

    cache_path = tmp_path / "split_cache.json"
    gw = YFinanceSplitGateway(cache_path=cache_path, fetcher=lambda _t: {})
    detected, confirmed, unconfirmed = detect_splits_multi_period(
        pd.DataFrame(rows), split_gateway=gw
    )

    assert confirmed == []
    assert [s.ticker for s in unconfirmed] == ["STRC"]
    assert [s.ticker for s in detected] == ["STRC"]

    # Both VOLT and STRC negative lookups were persisted under period-scoped keys
    saved = json.loads(cache_path.read_text(encoding="utf-8"))
    assert saved["VOLT|2026-Q2->2026-Q3"]["confirmation_status"] == "UNCONFIRMED"
    assert saved["STRC|2026-Q2->2026-Q3"]["confirmation_status"] == "UNCONFIRMED"

"""Stock split confirmation gateway isolating yfinance lookups and split caching."""

from __future__ import annotations

import json
import logging
from collections.abc import Callable
from pathlib import Path
from typing import Any, Protocol

logger = logging.getLogger(__name__)


class SplitConfirmer(Protocol):
    """Interface for confirming candidate stock splits over a quarter transition window."""

    def confirm_split(
        self,
        ticker: str | None,
        expected_factor: float,
        *,
        from_period: str,
        to_period: str,
        start_date: str,
        end_date: str,
    ) -> tuple[str, str | None, float | None]:
        """Confirm a candidate split and return `(status, split_date, confirmed_factor)`."""
        ...


def _default_yfinance_splits_fetcher(ticker: str) -> Any:
    """Fetch corporate split history via yfinance (gateway-only external call)."""
    import yfinance as yf

    return yf.Ticker(ticker).splits


def _same_split_direction(ratio: float, expected_factor: float) -> bool:
    """Return True when both split factors represent the same direction (forward or reverse)."""
    return (ratio > 1.0 and expected_factor > 1.0) or (
        0.0 < ratio < 1.0 and 0.0 < expected_factor < 1.0
    )


class YFinanceSplitGateway:
    """Cache-first stock split confirmation gateway backed by yfinance and `split_cache.json`."""

    def __init__(
        self,
        cache_path: Path | str | None = None,
        *,
        offline: bool = False,
        fetcher: Callable[[str], Any] | None = None,
    ) -> None:
        self._cache_path = Path(cache_path) if cache_path is not None else None
        self._offline = bool(offline)
        self._fetcher = fetcher or _default_yfinance_splits_fetcher

    def _load_cache(self) -> dict[str, dict[str, Any]]:
        if self._cache_path is None or not self._cache_path.exists():
            return {}
        try:
            raw = json.loads(self._cache_path.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                return {str(k): dict(v) for k, v in raw.items() if isinstance(v, dict)}
        except Exception as exc:
            logger.warning("Failed to read split cache %s: %s", self._cache_path, exc)
        return {}

    def _save_cache(self, cache: dict[str, dict[str, Any]]) -> None:
        if self._cache_path is None:
            return
        self._cache_path.parent.mkdir(parents=True, exist_ok=True)
        normalized = json.dumps(cache, indent=2, sort_keys=True) + "\n"
        self._cache_path.write_text(normalized, encoding="utf-8")

    def confirm_split(
        self,
        ticker: str | None,
        expected_factor: float,
        *,
        from_period: str,
        to_period: str,
        start_date: str,
        end_date: str,
    ) -> tuple[str, str | None, float | None]:
        """Confirm a candidate split in `[start_date, end_date]` using cache first."""
        if not ticker or str(ticker).strip() in ("", "None", "nan", "NaN"):
            return "UNCONFIRMED", None, None

        clean_ticker = str(ticker).strip().upper()
        period_key = f"{clean_ticker}|{from_period}->{to_period}"
        cache = self._load_cache()

        # 1. Period-scoped cache hit
        if period_key in cache:
            entry = cache[period_key]
            status = str(entry.get("confirmation_status", "UNCONFIRMED"))
            s_date = entry.get("split_date")
            factor_raw = entry.get("confirmed_factor") or entry.get("expected_factor")
            resolved_factor = float(factor_raw) if factor_raw is not None else None
            return status, str(s_date) if s_date else None, resolved_factor

        # 2. Backward-compatible legacy un-scoped key
        if clean_ticker in cache:
            legacy = cache[clean_ticker]
            legacy_status = str(legacy.get("confirmation_status", "UNCONFIRMED"))
            legacy_date = legacy.get("split_date")
            if (
                legacy_status == "CONFIRMED"
                and isinstance(legacy_date, str)
                and start_date <= legacy_date <= end_date
            ):
                factor_raw = (
                    legacy.get("confirmed_factor")
                    or legacy.get("expected_factor")
                    or expected_factor
                )
                return "CONFIRMED", legacy_date, float(factor_raw)
            if legacy_status == "UNCONFIRMED" and (from_period, to_period) == (
                "2026-Q1",
                "2026-Q2",
            ):
                return "UNCONFIRMED", None, None

        # 3. Offline guard: never perform network calls when offline=True
        if self._offline:
            return "UNCONFIRMED", None, None

        # 4. External split lookup via fetcher/yfinance
        try:
            splits = self._fetcher(clean_ticker)
            status = "UNCONFIRMED"
            split_date: str | None = None
            confirmed_factor: float | None = None

            if splits is not None and len(splits) > 0:
                for dt, ratio in splits.items():
                    dt_str = str(dt)[:10]
                    if not (start_date <= dt_str <= end_date):
                        continue
                    r = float(ratio)
                    if r <= 0 or not _same_split_direction(r, expected_factor):
                        continue
                    denom = max(r, expected_factor)
                    if denom > 0 and abs(r - expected_factor) / denom <= 0.35:
                        status = "CONFIRMED"
                        split_date = dt_str
                        confirmed_factor = r
                        break

            cache[period_key] = {
                "confirmation_status": status,
                "confirmed_factor": confirmed_factor,
                "expected_factor": float(expected_factor),
                "from_period": from_period,
                "split_date": split_date,
                "to_period": to_period,
            }
            self._save_cache(cache)
            return status, split_date, confirmed_factor
        except Exception as exc:
            logger.warning(
                "Split confirmation lookup failed for %s (%s->%s): %s",
                clean_ticker,
                from_period,
                to_period,
                exc,
            )
            return "UNCONFIRMED", None, None

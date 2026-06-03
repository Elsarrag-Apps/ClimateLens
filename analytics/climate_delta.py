from __future__ import annotations
import pandas as pd


def simple_delta(base: pd.Series, comparison: pd.Series) -> dict:
    b = pd.to_numeric(base, errors="coerce")
    c = pd.to_numeric(comparison, errors="coerce")
    return {
        "delta_mean": float(c.mean() - b.mean()),
        "delta_peak": float(c.max() - b.max()),
        "delta_p95": float(c.quantile(0.95) - b.quantile(0.95)),
    }

from __future__ import annotations
import pandas as pd


def summary_statistics(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    rows = []
    for col in columns:
        if col in df.columns:
            s = pd.to_numeric(df[col], errors="coerce").dropna()
            if not s.empty:
                rows.append({
                    "parameter": col,
                    "mean": s.mean(),
                    "min": s.min(),
                    "max": s.max(),
                    "p5": s.quantile(0.05),
                    "p25": s.quantile(0.25),
                    "median": s.median(),
                    "p75": s.quantile(0.75),
                    "p95": s.quantile(0.95),
                })
    return pd.DataFrame(rows)

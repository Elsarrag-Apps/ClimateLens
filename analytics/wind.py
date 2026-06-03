from __future__ import annotations
import pandas as pd


def wind_summary(df: pd.DataFrame) -> dict:
    if "wind_speed" not in df.columns:
        return {}
    ws = pd.to_numeric(df["wind_speed"], errors="coerce").dropna()
    return {
        "mean_wind_speed": float(ws.mean()),
        "p95_wind_speed": float(ws.quantile(0.95)),
        "max_wind_speed": float(ws.max()),
    }

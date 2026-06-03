from __future__ import annotations
import pandas as pd
from .degree_days import heating_degree_days, cooling_degree_days


def weather_kpis(df: pd.DataFrame, temp_col: str = "dry_bulb") -> dict:
    if temp_col not in df.columns:
        return {}
    t = pd.to_numeric(df[temp_col], errors="coerce").dropna()
    return {
        "mean_dbt": float(t.mean()),
        "peak_dbt": float(t.max()),
        "p95_dbt": float(t.quantile(0.95)),
        "hours_gt_26": int((t > 26).sum()),
        "hours_gt_28": int((t > 28).sum()),
        "hdd_15_5": heating_degree_days(t, 15.5),
        "cdd_18": cooling_degree_days(t, 18.0),
    }

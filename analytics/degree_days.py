from __future__ import annotations
import pandas as pd


def heating_degree_days(series: pd.Series, base: float = 15.5) -> float:
    return float((base - series).clip(lower=0).sum() / 24.0)


def cooling_degree_days(series: pd.Series, base: float = 18.0) -> float:
    return float((series - base).clip(lower=0).sum() / 24.0)

from __future__ import annotations
import pandas as pd

COLUMN_ALIASES = {
    "dry_bulb": ["dry bulb", "dbt", "temperature", "temp", "air temperature"],
    "relative_humidity": ["relative humidity", "rh"],
    "global_horizontal_radiation": ["global horizontal", "ghi", "global solar"],
    "direct_normal_radiation": ["direct normal", "dni"],
    "diffuse_horizontal_radiation": ["diffuse horizontal", "dhi", "diffuse solar"],
    "wind_speed": ["wind speed", "ws"],
    "wind_direction": ["wind direction", "wd"],
}


def normalise_columns(df: pd.DataFrame) -> pd.DataFrame:
    rename = {}
    lower_cols = {str(c).strip().lower(): c for c in df.columns}
    for standard, aliases in COLUMN_ALIASES.items():
        for alias in aliases:
            for lower, original in lower_cols.items():
                if alias in lower:
                    rename[original] = standard
                    break
    return df.rename(columns=rename)


def parse_cibse_csv(file_obj) -> pd.DataFrame:
    """Parse a generic CIBSE TRY/DSY CSV/TXT file using tolerant header detection."""
    try:
        df = pd.read_csv(file_obj)
    except Exception:
        df = pd.read_csv(file_obj, sep=None, engine="python")
    df = normalise_columns(df)
    return df

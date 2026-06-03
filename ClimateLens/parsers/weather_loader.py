from __future__ import annotations
from pathlib import Path
import pandas as pd
from .epw_parser import parse_epw
from .cibse_parser import parse_cibse_csv


def load_weather_file(path_or_file, filename: str | None = None) -> pd.DataFrame:
    name = filename or str(path_or_file)
    suffix = Path(name).suffix.lower()
    if suffix == ".epw":
        return parse_epw(path_or_file)
    return parse_cibse_csv(path_or_file)

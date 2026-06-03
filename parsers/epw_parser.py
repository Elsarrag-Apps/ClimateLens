from __future__ import annotations
import pandas as pd

EPW_COLUMNS = [
    "year", "month", "day", "hour", "minute", "data_source", "dry_bulb", "dew_point",
    "relative_humidity", "atmospheric_pressure", "extraterrestrial_horizontal_radiation",
    "extraterrestrial_direct_normal_radiation", "horizontal_infrared_radiation_intensity",
    "global_horizontal_radiation", "direct_normal_radiation", "diffuse_horizontal_radiation",
    "global_horizontal_illuminance", "direct_normal_illuminance", "diffuse_horizontal_illuminance",
    "zenith_luminance", "wind_direction", "wind_speed", "total_sky_cover", "opaque_sky_cover",
    "visibility", "ceiling_height", "present_weather_observation", "present_weather_codes",
    "precipitable_water", "aerosol_optical_depth", "snow_depth", "days_since_last_snowfall",
    "albedo", "liquid_precipitation_depth", "liquid_precipitation_quantity"
]


def parse_epw(file_obj) -> pd.DataFrame:
    """Parse EPW content from a path or uploaded file-like object."""
    df = pd.read_csv(file_obj, skiprows=8, header=None, names=EPW_COLUMNS)
    df["hour"] = df["hour"].clip(lower=1) - 1
    df["datetime"] = pd.to_datetime(
        dict(year=df["year"], month=df["month"], day=df["day"], hour=df["hour"]),
        errors="coerce",
    )
    return df

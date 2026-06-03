from pathlib import Path

APP_NAME = "ClimateLens"
APP_TAGLINE = "Weather File Intelligence Platform"

WEATHER_LIBRARY_ROOT = Path(
    r"P:\Managed Data\External Design Data\CIBSE Climate Data\2025 Climate Data\CIBSE2025Weatherv1.1_FULLSET\Combined_TRYDSY_All"
)

SUPPORTED_EXTENSIONS = [".epw", ".csv", ".txt"]
SLOTS = ["A", "B", "C", "D"]

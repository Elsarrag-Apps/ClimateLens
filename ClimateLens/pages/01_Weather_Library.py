import re
from pathlib import Path
import pandas as pd
import streamlit as st
from config.settings import WEATHER_LIBRARY_ROOT, SUPPORTED_EXTENSIONS, SLOTS

st.set_page_config(page_title="ClimateLens - Weather Library", page_icon="📚", layout="wide")
st.title("📚 Internal Weather Library")


def extract_metadata(path: Path) -> dict:
    text = str(path).replace("_", " ").replace("-", " ")
    name = path.name

    zone_match = re.search(r"(?:zone|zn|z)\s*0?(\d{1,2})", text, flags=re.I)
    period_match = re.search(r"(2030s|2050s|2080s|2020s)", text, flags=re.I)
    type_match = re.search(r"(DSY\s*1|DSY\s*2|DSY\s*3|DSY1|DSY2|DSY3|TRY)", text, flags=re.I)

    zone = f"Zone {int(zone_match.group(1)):02d}" if zone_match else "Unknown"
    period = period_match.group(1) if period_match else "Unknown"
    weather_type = type_match.group(1).replace(" ", "").upper() if type_match else "Unknown"

    return {
        "zone": zone,
        "period": period,
        "type": weather_type,
        "filename": name,
        "path": str(path),
    }


@st.cache_data(show_spinner="Indexing weather library...")
def index_library(root: str) -> pd.DataFrame:
    root_path = Path(root)
    rows = []
    if not root_path.exists():
        return pd.DataFrame(columns=["zone", "period", "type", "filename", "path"])
    for file in root_path.rglob("*"):
        if file.is_file() and file.suffix.lower() in SUPPORTED_EXTENSIONS:
            rows.append(extract_metadata(file))
    return pd.DataFrame(rows)


if not WEATHER_LIBRARY_ROOT.exists():
    st.error("Internal weather library is unavailable on this machine. Use File Comparison upload mode instead.")
    st.stop()

library = index_library(str(WEATHER_LIBRARY_ROOT))
st.metric("Weather files indexed", len(library))

if library.empty:
    st.warning("No supported weather files were found.")
    st.stop()

col1, col2, col3, col4 = st.columns(4)
with col1:
    zone = st.selectbox("Weather Zone", ["All"] + sorted(library["zone"].dropna().unique()))
with col2:
    period = st.selectbox("Period", ["All"] + sorted(library["period"].dropna().unique()))
with col3:
    weather_type = st.selectbox("Type", ["All"] + sorted(library["type"].dropna().unique()))
with col4:
    slot = st.selectbox("Load to slot", SLOTS)

filtered = library.copy()
if zone != "All":
    filtered = filtered[filtered["zone"] == zone]
if period != "All":
    filtered = filtered[filtered["period"] == period]
if weather_type != "All":
    filtered = filtered[filtered["type"] == weather_type]

search = st.text_input("Search filenames")
if search:
    filtered = filtered[filtered["filename"].str.contains(search, case=False, na=False)]

st.dataframe(filtered[["zone", "period", "type", "filename"]], use_container_width=True, hide_index=True)

if not filtered.empty:
    selected = st.selectbox("Select file", filtered["filename"].tolist())
    selected_row = filtered[filtered["filename"] == selected].iloc[0].to_dict()
    if st.button(f"Load selected file into Slot {slot}"):
        st.session_state.loaded_files[slot] = selected_row
        st.success(f"Loaded {selected} into Slot {slot}")

st.subheader("Loaded Slots")
st.json(st.session_state.get("loaded_files", {}))

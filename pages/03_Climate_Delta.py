import streamlit as st
import pandas as pd
from analytics.climate_delta import simple_delta

st.set_page_config(page_title="ClimateLens - Climate Delta", page_icon="Δ", layout="wide")
st.title("Δ Climate Delta")

uploaded = st.session_state.get("uploaded_data", {})
files = list(uploaded.keys())

if len(files) < 2:
    st.info("Load at least two files in File Comparison first.")
    st.stop()

base = st.selectbox("Baseline file", files)
comparison = st.selectbox("Comparison file", [f for f in files if f != base])
parameter = st.selectbox("Parameter", ["dry_bulb", "global_horizontal_radiation", "wind_speed"])

if parameter not in uploaded[base].columns or parameter not in uploaded[comparison].columns:
    st.warning("Selected parameter is not available in both files.")
    st.stop()

result = simple_delta(uploaded[base][parameter], uploaded[comparison][parameter])
st.dataframe(pd.DataFrame([result]), use_container_width=True, hide_index=True)

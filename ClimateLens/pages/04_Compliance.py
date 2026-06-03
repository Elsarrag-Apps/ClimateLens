import streamlit as st
import pandas as pd
from analytics.compliance import weather_kpis

st.set_page_config(page_title="ClimateLens - Compliance", page_icon="✅", layout="wide")
st.title("✅ Compliance Weather Indicators")

uploaded = st.session_state.get("uploaded_data", {})
files = list(uploaded.keys())

if not files:
    st.info("Load files in File Comparison first.")
    st.stop()

mode = st.selectbox("Assessment Mode", ["Part L", "TM52", "Part O", "NABERS / TM54"])
rows = []
for name, df in uploaded.items():
    row = weather_kpis(df)
    if row:
        row["file"] = name
        rows.append(row)

if rows:
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
else:
    st.warning("No dry bulb temperature column found in loaded files.")

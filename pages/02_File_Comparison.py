import streamlit as st
import pandas as pd
import plotly.express as px
from parsers.weather_loader import load_weather_file
from analytics.statistics import summary_statistics
from analytics.compliance import weather_kpis

st.set_page_config(page_title="ClimateLens - Comparison", page_icon="📊", layout="wide")
st.title("📊 File Comparison")

if "uploaded_data" not in st.session_state:
    st.session_state.uploaded_data = {}

uploads = st.file_uploader(
    "Upload weather files",
    type=["epw", "csv", "txt"],
    accept_multiple_files=True,
)

if uploads:
    for upload in uploads:
        try:
            df = load_weather_file(upload, upload.name)
            st.session_state.uploaded_data[upload.name] = df
            st.success(f"Loaded {upload.name}")
        except Exception as exc:
            st.error(f"Could not load {upload.name}: {exc}")

available = list(st.session_state.uploaded_data.keys())
if not available:
    st.info("Upload files here, or load files from the Weather Library page.")
    st.stop()

selected = st.multiselect("Select files to compare", available, default=available[:4])
parameter = st.selectbox(
    "Parameter",
    ["dry_bulb", "relative_humidity", "global_horizontal_radiation", "direct_normal_radiation", "diffuse_horizontal_radiation", "wind_speed"],
)

summary_rows = []
plot_rows = []

for name in selected:
    df = st.session_state.uploaded_data[name]
    if parameter in df.columns:
        s = pd.to_numeric(df[parameter], errors="coerce")
        for i, value in enumerate(s):
            plot_rows.append({"hour_index": i + 1, "value": value, "file": name})
    stats = summary_statistics(df, [parameter])
    if not stats.empty:
        row = stats.iloc[0].to_dict()
        row["file"] = name
        summary_rows.append(row)

if summary_rows:
    st.subheader("Summary Statistics")
    st.dataframe(pd.DataFrame(summary_rows), use_container_width=True, hide_index=True)

if plot_rows:
    st.subheader("Annual Profile")
    plot_df = pd.DataFrame(plot_rows)
    fig = px.line(plot_df, x="hour_index", y="value", color="file", title=f"Annual Profile - {parameter}")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Weather KPIs")
kpi_rows = []
for name in selected:
    kpis = weather_kpis(st.session_state.uploaded_data[name])
    if kpis:
        kpis["file"] = name
        kpi_rows.append(kpis)
if kpi_rows:
    st.dataframe(pd.DataFrame(kpi_rows), use_container_width=True, hide_index=True)

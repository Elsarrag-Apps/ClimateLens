import io
import streamlit as st
import pandas as pd

st.set_page_config(page_title="ClimateLens - Exports", page_icon="📦", layout="wide")
st.title("📦 Exports")

uploaded = st.session_state.get("uploaded_data", {})
if not uploaded:
    st.info("Load files in File Comparison first.")
    st.stop()

selected = st.selectbox("Select file to export", list(uploaded.keys()))
df = uploaded[selected]

csv = df.to_csv(index=False).encode("utf-8")
st.download_button("Download CSV", data=csv, file_name=f"{selected}_export.csv", mime="text/csv")

buffer = io.BytesIO()
with pd.ExcelWriter(buffer, engine="xlsxwriter") as writer:
    df.to_excel(writer, sheet_name="Hourly Data", index=False)

st.download_button(
    "Download Excel",
    data=buffer.getvalue(),
    file_name=f"{selected}_export.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)

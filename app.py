from pathlib import Path
import streamlit as st
from config.settings import APP_NAME, APP_TAGLINE, WEATHER_LIBRARY_ROOT

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)


def load_css() -> None:
    css_path = Path("assets/climatelens.css")
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text()}</style>", unsafe_allow_html=True)


load_css()

if "loaded_files" not in st.session_state:
    st.session_state.loaded_files = {}

st.markdown('<p class="cl-title">ClimateLens</p>', unsafe_allow_html=True)
st.markdown(f'<p class="cl-subtitle">{APP_TAGLINE}</p>', unsafe_allow_html=True)
st.write("Compare TRY, DSY and future climate weather files across CIBSE weather zones.")

library_available = WEATHER_LIBRARY_ROOT.exists()

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="cl-card">', unsafe_allow_html=True)
    st.subheader("Internal Weather Library")
    if library_available:
        st.success("Weather Library Connected")
        st.page_link("pages/01_Weather_Library.py", label="Open Weather Library", icon="📚")
    else:
        st.warning("Internal library unavailable. Upload mode is available.")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="cl-card">', unsafe_allow_html=True)
    st.subheader("Upload Weather Files")
    st.write("Upload EPW, TRY, DSY, CSV or TXT files for comparison.")
    st.page_link("pages/02_File_Comparison.py", label="Upload / Compare Files", icon="📤")
    st.markdown("</div>", unsafe_allow_html=True)

st.divider()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Comparison Slots", "A–D")
c2.metric("Library Mode", "On" if library_available else "Fallback")
c3.metric("File Types", "EPW / CSV / TXT")
c4.metric("Outputs", "Charts / Excel / PDF")

import streamlit as st

st.set_page_config(page_title="HeartCluster | Analisis Penyakit Jantung", page_icon="🫀", layout="wide")
st.markdown("""
<style>
.block-container {max-width: 1350px; padding-top: 2.5rem; padding-bottom: 3rem;}
[data-testid="stSidebar"] {border-right: 1px solid #dce6ef;}
[data-testid="stMetric"] {background: white; border: 1px solid #dce6ef; border-radius: 14px; padding: 16px;}
[data-testid="stSidebarNavLink"][aria-current="page"] {background: #dcefed; border-radius: 8px;}
.hero {background: #14354b; color: white; padding: 30px; border-radius: 18px; margin-bottom: 24px;}
.hero h1 {color: white; margin: 0; font-size: 2.2rem;}
.hero p {color: #d5e8ef; margin: 8px 0 0;}
.kicker {color: #087f8c; font-weight: 700; letter-spacing: 2px; font-size: .8rem;}
</style>
""", unsafe_allow_html=True)
from pathlib import Path
st.markdown("<style>" + (Path(__file__).parent / "dashboard.css").read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)
st.sidebar.title("🫀 HeartCluster")
st.sidebar.caption("Data Mining • Aulia Wulandari")
pg = st.navigation([
    st.Page("halaman_utama.py", title="Halaman Utama", icon="🏠"),
    st.Page("hal_1.py", title="EDA", icon="📊"),
    st.Page("evaluasi.py", title="Evaluasi Model", icon="📈"),
    st.Page("hal_2.py", title="Clustering Pasien", icon="🧠")
])
st.sidebar.divider()
st.sidebar.caption("Analisis eksploratif • Bukan diagnosis medis")
pg.run()

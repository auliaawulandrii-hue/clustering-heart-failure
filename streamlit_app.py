import streamlit as st

st.set_page_config(
    page_title="Heart Failure Clustering App",
    page_icon="🫀",
    layout="wide"
)

halaman_utama = st.Page("halaman_utama.py", title="Halaman Utama", icon="🏠")
hal_1 = st.Page("hal_1.py", title="EDA", icon="📊")
hal_2 = st.Page("hal_2.py", title="Clustering Pasien", icon="🧠")

pg = st.navigation([halaman_utama, hal_1, hal_2])
pg.run()

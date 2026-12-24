import streamlit as st

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap');

    .stApp {
        background-color: #0B0D10;
        color: #F3F4F6;
        font-family: 'Inter', sans-serif;
    }

    /* Sidebar minimalis gelap */
    [data-testid="stSidebar"] {
        background-color: #0F1218;
        border-right: 1px solid #1F242D;
    }
    [data-testid="stSidebar"] [data-testid="stSidebarNavLink"] {
        border-radius: 8px;
        margin-bottom: 4px;
    }
    [data-testid="stSidebar"] [data-testid="stSidebarNavLink"][aria-current="page"] {
        background-color: #16221C;
        border-left: 3px solid #22C55E;
    }

    /* Header Editorial (Tanpa Banner Gradasi Norak) */
    .eyebrow {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.78rem;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #22C55E;
        margin-bottom: 0.6rem;
    }
    .main-heading {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2.8rem;
        font-weight: 700;
        line-height: 1.1;
        color: #FFFFFF;
        margin: 0 0 0.8rem 0;
        letter-spacing: -0.02em;
    }
    .main-sub {
        font-size: 1rem;
        color: #9CA3AF;
        max-width: 680px;
        line-height: 1.6;
        margin-bottom: 1.8rem;
    }

    /* Garis pemisah tipis */
    .hairline {
        border-top: 1px solid #1F242D;
        margin: 1.5rem 0;
    }

    /* Baris Metrik Minimalis */
    .metric-row {
        display: flex;
        flex-direction: column;
        padding: 1rem 1.2rem;
        background: #11151B;
        border: 1px solid #1F242D;
        border-radius: 10px;
    }
    .m-label {
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        color: #6B7280;
    }
    .m-value {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.7rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-top: 0.2rem;
    }
    .m-accent { color: #22C55E; }

    /* Menu List Interaktif (Bukan 3 kotak klasik) */
    .menu-item {
        background: #11151B;
        border: 1px solid #1F242D;
        border-radius: 12px;
        padding: 1.25rem 1.4rem;
        margin-bottom: 0.8rem;
        transition: border-color 0.2s ease, background 0.2s ease;
    }
    .menu-item:hover {
        border-color: #22C55E;
        background: #141B22;
    }
    .menu-num {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.8rem;
        color: #22C55E;
        font-weight: 700;
        letter-spacing: 1px;
    }
    .menu-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: #FFFFFF;
        margin: 0.2rem 0 0.3rem 0;
    }
    .menu-desc {
        font-size: 0.88rem;
        color: #9CA3AF;
        margin: 0;
        line-height: 1.5;
    }
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("**HEARTCLUSTER // v1.0**")
st.sidebar.caption("Data Mining • Aulia Wulandari")
st.sidebar.markdown("---")
st.sidebar.caption("Model aktif: `K-Means (k=2)`")

# Header Editorial
st.markdown('<div class="eyebrow">● Data Mining • Unsupervised Learning</div>', unsafe_allow_html=True)
st.markdown('<h1 class="main-heading">Segmentasi Pasien<br>Penyakit Jantung.</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="main-sub">Eksplorasi pola klinis dan pengelompokan risiko pada 918 rekam medis pasien '
    'menggunakan perbandingan algoritma <b>K-Means</b> dan <b>Agglomerative Clustering</b>.</p>',
    unsafe_allow_html=True
)

# 4 Metrik Horizontal Minimalis
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown('<div class="metric-row"><span class="m-label">Total Sampel</span><span class="m-value">918</span></div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="metric-row"><span class="m-label">Fitur Klinis</span><span class="m-value">05</span></div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="metric-row"><span class="m-label">Algoritma Terbaik</span><span class="m-value m-accent">K-Means</span></div>', unsafe_allow_html=True)
with c4:
    st.markdown('<div class="metric-row"><span class="m-label">Silhouette Score</span><span class="m-value">0.218</span></div>', unsafe_allow_html=True)

st.markdown('<div class="hairline"></div>', unsafe_allow_html=True)

# Layout Asimetris: Kiri = Navigasi List, Kanan = Ringkasan Singkat
left, right = st.columns([1.4, 1], gap="large")

with left:
    st.markdown('<div class="eyebrow" style="margin-bottom:0.8rem;">Modul Aplikasi</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="menu-item">
        <div class="menu-num">01 / EKSPLORASI</div>
        <div class="menu-title">Exploratory Data Analysis (EDA)</div>
        <p class="menu-desc">Statistik deskriptif, pembersihan nilai nol, distribusi fitur klinis, dan heatmap korelasi.</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Buka EDA ↗", key="go_eda", width="stretch"):
        st.switch_page("hal_1.py")

    st.write("")

    st.markdown("""
    <div class="menu-item">
        <div class="menu-num">02 / PREDIKSI</div>
        <div class="menu-title">Clustering Pasien Baru</div>
        <p class="menu-desc">Input usia, tekanan darah, kolesterol, MaxHR, dan Oldpeak untuk memetakan posisi cluster pasien.</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Mulai Segmentasi ↗", key="go_cluster", type="primary", width="stretch"):
        st.switch_page("hal_2.py")

with right:
    st.markdown('<div class="eyebrow" style="margin-bottom:0.8rem;">Ringkasan Model</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="menu-item">
        <div class="menu-num">BUSINESS & DATA PROBLEM</div>
        <p class="menu-desc" style="margin-top:0.5rem;">
            Mengelompokkan pasien berdasarkan profil klinis agar skrining preventif lebih terarah. 
            Anomali nilai <b>0</b> pada <code>RestingBP</code> (1) dan <code>Cholesterol</code> (172) 
            diimputasi dengan median, lalu diseragamkan dengan <code>StandardScaler</code>.
        </p>
    </div>
    <div class="menu-item">
        <div class="menu-num">PERBANDINGAN EVALUASI (k=2)</div>
        <p class="menu-desc" style="margin-top:0.5rem;">
            • <b>K-Means:</b> Silhouette <code>0.218</code> | DBI <code>1.699</code><br>
            • <b>Agglomerative:</b> Silhouette <code>0.172</code> | DBI <code>1.729</code>
        </p>
    </div>
    """, unsafe_allow_html=True)

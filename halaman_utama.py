import streamlit as st

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #FAF7F5 0%, #F3EFFA 100%);
    }

    /* Sidebar estetik */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2E1065 0%, #4C1D95 100%);
        color: #FFFFFF;
    }
    [data-testid="stSidebar"] * {
        color: #F5F3FF !important;
    }
    [data-testid="stSidebar"] [data-testid="stSidebarNavLink"][aria-current="page"] {
        background-color: rgba(255, 255, 255, 0.18);
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.25);
    }

    /* Hero Banner */
    .bento-hero {
        background: linear-gradient(135deg, #4C1D95 0%, #7C3AED 55%, #EC4899 100%);
        padding: 2.2rem 2.5rem;
        border-radius: 24px;
        color: #FFFFFF;
        box-shadow: 0 18px 35px rgba(76, 29, 149, 0.18);
        margin-bottom: 1.8rem;
    }
    .bento-chip {
        display: inline-block;
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(8px);
        padding: 0.3rem 0.9rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.6px;
        margin-bottom: 0.9rem;
    }
    .bento-hero h1 {
        color: #FFFFFF !important;
        font-size: 2.2rem;
        font-weight: 800;
        margin: 0;
        line-height: 1.2;
    }
    .bento-hero p {
        color: #F3E8FF;
        font-size: 1rem;
        margin: 0.65rem 0 0 0;
        max-width: 720px;
    }

    /* 3 Kartu Navigasi Besar */
    .nav-card {
        background: #FFFFFF;
        border-radius: 22px;
        padding: 1.7rem 1.6rem;
        border: 1px solid #EDE9FE;
        box-shadow: 0 10px 25px rgba(31, 22, 48, 0.05);
        transition: transform 0.22s ease, box-shadow 0.22s ease;
        min-height: 210px;
    }
    .nav-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 16px 32px rgba(124, 58, 237, 0.14);
    }
    .icon-box {
        width: 48px;
        height: 48px;
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.4rem;
        margin-bottom: 1rem;
    }
    .bg-lavender { background: #EDE9FE; }
    .bg-pink { background: #FCE7F3; }
    .bg-mint { background: #D1FAE5; }

    .nav-title {
        font-size: 1.25rem;
        font-weight: 800;
        color: #1F1630;
        margin-bottom: 0.45rem;
    }
    .nav-desc {
        font-size: 0.92rem;
        color: #6B7280;
        line-height: 1.55;
    }

    /* Strip Info Bawah */
    .info-strip {
        background: #FFFFFF;
        border-radius: 18px;
        padding: 1.2rem 1.6rem;
        border: 1px solid #EDE9FE;
        box-shadow: 0 6px 18px rgba(31, 22, 48, 0.04);
        margin-top: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("### 🫀 HeartCluster")
st.sidebar.caption("Data Mining • Aulia Wulandari")
st.sidebar.markdown("---")
st.sidebar.write("Navigasi cepat untuk eksplorasi data, segmentasi pasien, dan evaluasi model.")

# Banner Utama
st.markdown("""
<div class="bento-hero">
    <div class="bento-chip">✨ DATA MINING PROJECT • CLUSTERING & EVALUASI</div>
    <h1>Aplikasi Segmentasi Pasien Jantung</h1>
    <p>
        Analisis pola klinis dari <b>918 data pasien</b> dan pengelompokan risiko menggunakan 
        <b>K-Means</b> & <b>Agglomerative Clustering</b> dengan tampilan interaktif.
    </p>
</div>
""", unsafe_allow_html=True)

# 3 Kartu Besar ala Dashboard Modern
c1, c2, c3 = st.columns(3, gap="medium")

with c1:
    st.markdown("""
    <div class="nav-card">
        <div class="icon-box bg-lavender">📊</div>
        <div class="nav-title">Lihat Pola Data</div>
        <div class="nav-desc">
            Ringkasan dataset, pembersihan anomali nilai nol, grafik distribusi, dan heatmap korelasi.
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Buka EDA →", key="btn_eda", width="stretch"):
        st.switch_page("hal_1.py")

with c2:
    st.markdown("""
    <div class="nav-card">
        <div class="icon-box bg-pink">🧠</div>
        <div class="nav-title">Coba Segmentasi</div>
        <div class="nav-desc">
            Masukkan profil klinis pasien baru untuk mengetahui masuk ke cluster mana dan lihat posisinya di grafik.
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Buka Clustering →", key="btn_cluster", type="primary", width="stretch"):
        st.switch_page("hal_2.py")

with c3:
    st.markdown("""
    <div class="nav-card">
        <div class="icon-box bg-mint">🏆</div>
        <div class="nav-title">Evaluasi Model</div>
        <div class="nav-desc">
            Perbandingan K-Means vs Agglomerative Clustering menggunakan Silhouette Score dan DBI.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.caption("Model terbaik: **K-Means (k = 2)** • Silhouette **0.218**")

# Info Singkat Business & Data Problem
st.markdown("""
<div class="info-strip">
    <b>🎯 Tujuan Utama:</b> Membantu pengelompokan pasien berdasarkan <i>Age, RestingBP, Cholesterol, MaxHR,</i> dan <i>Oldpeak</i> 
    setelah imputasi nilai 0 dengan median serta <i>StandardScaler</i> agar skrining preventif lebih tepat sasaran.
</div>
""", unsafe_allow_html=True)
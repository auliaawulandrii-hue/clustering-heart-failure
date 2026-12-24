import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Custom CSS untuk tampilan modern ala SaaS Dashboard
st.markdown("""
<style>
    /* Latar belakang halaman lebih bersih */
    .stApp {
        background-color: #F4F6F9;
    }
    
    /* Hero Banner */
    .hero-card {
        background: linear-gradient(135deg, #0F2027 0%, #203A43 50%, #9E2A2B 100%);
        padding: 2.2rem 2.5rem;
        border-radius: 18px;
        color: white;
        box-shadow: 0 10px 25px rgba(15, 32, 39, 0.18);
        margin-bottom: 1.5rem;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.18);
        backdrop-filter: blur(6px);
        padding: 0.3rem 0.9rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 0.8rem;
    }
    .hero-title {
        font-size: 2.1rem;
        font-weight: 800;
        margin: 0;
        line-height: 1.2;
        color: #FFFFFF;
    }
    .hero-subtitle {
        font-size: 1rem;
        opacity: 0.9;
        margin-top: 0.6rem;
        margin-bottom: 0;
        max-width: 780px;
    }

    /* KPI Metric Cards */
    .kpi-card {
        background: #FFFFFF;
        border-radius: 14px;
        padding: 1.3rem 1.4rem;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.05);
        border-top: 4px solid #E63946;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        margin-bottom: 1rem;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.09);
    }
    .kpi-blue { border-top-color: #1D3557; }
    .kpi-teal { border-top-color: #2A9D8F; }
    .kpi-amber { border-top-color: #E9C46A; }
    .kpi-label {
        font-size: 0.82rem;
        font-weight: 600;
        color: #6C757D;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }
    .kpi-value {
        font-size: 1.85rem;
        font-weight: 800;
        color: #1D2D44;
        margin: 0.25rem 0;
    }
    .kpi-sub {
        font-size: 0.78rem;
        color: #2A9D8F;
        font-weight: 600;
    }

    /* Content Cards */
    .content-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 1.5rem 1.6rem;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.05);
        border: 1px solid #EAECEF;
        height: 100%;
        margin-bottom: 1rem;
    }
    .card-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #1D2D44;
        margin-bottom: 0.6rem;
    }
    .card-text {
        font-size: 0.93rem;
        color: #495057;
        line-height: 1.6;
    }

    /* Pill / Tag */
    .pill {
        display: inline-block;
        background: #FEE2E2;
        color: #991B1B;
        padding: 0.2rem 0.65rem;
        border-radius: 8px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-right: 0.35rem;
        margin-top: 0.5rem;
    }
    .pill-blue {
        background: #DBEAFE;
        color: #1E40AF;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar yang lebih rapi
st.sidebar.markdown("### 🫀 HeartCluster AI")
st.sidebar.caption("Data Mining • Clustering & Evaluasi")
st.sidebar.markdown("---")
st.sidebar.markdown(
    "**Panduan Cepat:**\n"
    "1. Buka **EDA** untuk melihat distribusi & korelasi data.\n"
    "2. Buka **Clustering Pasien** untuk mencoba segmentasi pasien baru."
)

# 1. HERO BANNER
st.markdown("""
<div class="hero-card">
    <div class="hero-badge">DATA MINING • K-MEANS & AGGLOMERATIVE CLUSTERING</div>
    <h1 class="hero-title">🫀 Sistem Analisis & Segmentasi Pasien Penyakit Jantung</h1>
    <p class="hero-subtitle">
        Dashboard analitik interaktif untuk melakukan <b>Exploratory Data Analysis (EDA)</b> 
        serta pengelompokan profil klinis pasien berbasis <i>unsupervised learning</i> 
        pada Heart Failure Prediction Dataset.
    </p>
</div>
""", unsafe_allow_html=True)

# 2. KPI CARDS
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown("""
    <div class="kpi-card kpi-blue">
        <div class="kpi-label">Total Dataset</div>
        <div class="kpi-value">918</div>
        <div class="kpi-sub">👥 Pasien Klinis</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="kpi-card kpi-teal">
        <div class="kpi-label">Fitur Analisis</div>
        <div class="kpi-value">5 / 12</div>
        <div class="kpi-sub">📊 Numerik Ter-scaling</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-label">Model Terbaik</div>
        <div class="kpi-value">K-Means</div>
        <div class="kpi-sub">⭐ Optimal pada k = 2</div>
    </div>
    """, unsafe_allow_html=True)
with c4:
    st.markdown("""
    <div class="kpi-card kpi-amber">
        <div class="kpi-label">Silhouette Score</div>
        <div class="kpi-value">0.218</div>
        <div class="kpi-sub">📈 Unggul vs Agglo (0.172)</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# 3. BUSINESS & DATA PROBLEM CARDS
col_a, col_b = st.columns(2, gap="medium")
with col_a:
    st.markdown("""
    <div class="content-card">
        <div class="card-title">🎯 Business Problem</div>
        <div class="card-text">
            Fasilitas kesehatan membutuhkan pengelompokan (segmentasi) pasien berdasarkan profil klinis 
            seperti usia, tekanan darah, kolesterol, detak jantung maksimum, dan depresi ST agar 
            program skrining, edukasi, dan pemantauan preventif dapat diprioritaskan lebih tepat sasaran.
        </div>
        <span class="pill">Skrining Preventif</span>
        <span class="pill pill-blue">Segmentasi Pasien</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="content-card">
        <div class="card-title">🛠️ Data Problem & Solusi Preprocessing</div>
        <div class="card-text">
            Skala antar fitur numerik berbeda jauh serta ditemukan anomali nilai <b>0</b> yang tidak wajar 
            secara medis pada <b>RestingBP (1 data)</b> dan <b>Cholesterol (172 data)</b>. 
            Solusi dilakukan dengan imputasi median dan <i>feature scaling</i> menggunakan <b>StandardScaler</b>.
        </div>
        <span class="pill">Imputasi Median</span>
        <span class="pill pill-blue">StandardScaler</span>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# 4. EVALUASI MODEL: GRAFIK + TABEL BERDAMPINGAN
st.markdown("### 📈 Evaluasi & Perbandingan Model Clustering")
col_chart, col_table = st.columns([1.2, 1], gap="medium")

eval_data = pd.DataFrame({
    "k": [2, 3, 4, 5],
    "K-Means Silhouette": [0.218, 0.178, 0.181, 0.187],
    "K-Means DBI": [1.699, 1.752, 1.612, 1.474],
    "Agglo Silhouette": [0.172, 0.143, 0.150, 0.154],
    "Agglo DBI": [1.729, 2.052, 1.770, 1.561]
})

with col_chart:
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FAFBFD")

    x = np.arange(len(eval_data["k"]))
    width = 0.35
    bars1 = ax.bar(x - width/2, eval_data["K-Means Silhouette"], width, label="K-Means", color="#E63946", edgecolor="none")
    bars2 = ax.bar(x + width/2, eval_data["Agglo Silhouette"], width, label="Agglomerative", color="#1D3557", edgecolor="none")

    ax.set_xticks(x)
    ax.set_xticklabels([f"k = {k}" for k in eval_data["k"]], fontsize=9, fontweight="bold")
    ax.set_ylabel("Silhouette Score", fontsize=9)
    ax.set_title("Perbandingan Silhouette Score (Lebih Tinggi = Lebih Baik)", fontsize=10, fontweight="bold", color="#1D2D44", pad=10)
    ax.set_ylim(0, 0.27)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=9)

    for b in bars1:
        ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.005, f"{b.get_height():.3f}", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#E63946")
    for b in bars2:
        ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.005, f"{b.get_height():.3f}", ha="center", va="bottom", fontsize=8, color="#1D3557")

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with col_table:
    st.markdown("<div style='margin-top: 0.4rem;'></div>", unsafe_allow_html=True)
    st.dataframe(
        eval_data.style.highlight_max(subset=["K-Means Silhouette"], color="#FEE2E2"),
        use_container_width=True,
        hide_index=True
    )
    st.info("💡 **Kesimpulan:** K-Means dengan **k = 2** dipilih untuk diserialisasi karena meraih **Silhouette Score tertinggi (0.218)** dan **DBI lebih rendah (1.699)** dibanding Agglomerative.")
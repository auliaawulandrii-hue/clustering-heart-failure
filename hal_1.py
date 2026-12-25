import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "dataset/heart.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()
kolom_angka = ["Age", "RestingBP", "Cholesterol", "MaxHR", "Oldpeak"]

st.sidebar.markdown("#### Halaman EDA")
tampilkan_bersih = st.sidebar.checkbox("Terapkan Pembersihan Nilai 0 (Imputasi Median)", value=True)

df_tampil = df.copy()
if tampilkan_bersih:
    df_tampil["RestingBP"] = df_tampil["RestingBP"].replace(
        0, df_tampil.loc[df_tampil["RestingBP"] > 0, "RestingBP"].median()
    )
    df_tampil["Cholesterol"] = df_tampil["Cholesterol"].replace(
        0, df_tampil.loc[df_tampil["Cholesterol"] > 0, "Cholesterol"].median()
    )

st.markdown('<div class="section-head"><small>01 / DATA EXPLORER</small><h1>Exploratory Data Analysis</h1><p>Kenali pola, distribusi dan kualitas data pasien.</p></div>', unsafe_allow_html=True)
st.caption("Gunakan filter untuk mengeksplorasi karakteristik pasien.")
a, b = st.columns(2)
with a:
    usia = st.slider("Rentang usia", int(df.Age.min()), int(df.Age.max()), (int(df.Age.min()), int(df.Age.max())))
with b:
    sex = st.multiselect("Jenis kelamin", sorted(df.Sex.unique()), default=sorted(df.Sex.unique()))
df_tampil = df_tampil[df_tampil.Age.between(*usia) & df_tampil.Sex.isin(sex)].copy()
if df_tampil.empty:
    st.warning("Tidak ada data sesuai filter.")
    st.stop()
st.download_button("Unduh data hasil filter", df_tampil.to_csv(index=False), "eda_heart.csv", "text/csv")
st.write("Eksplorasi distribusi data, anomali nilai nol, hubungan antar fitur, dan korelasi.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Jumlah Baris", len(df_tampil))
c2.metric("Jumlah Kolom", len(df_tampil.columns))
c3.metric("Missing Values", int(df_tampil.isna().sum().sum()))
c4.metric("Anomali Chol = 0", int((df_tampil["Cholesterol"] == 0).sum()))

tab1, tab2, tab3 = st.tabs(["📋 Data & Statistik", "📈 Distribusi & Hubungan", "🔥 Korelasi"])

with tab1:
    st.subheader("Sampel Data Pasien")
    st.dataframe(df_tampil.head(10), use_container_width=True)
    st.subheader("Statistik Deskriptif (Fitur Numerik)")
    st.dataframe(df_tampil[kolom_angka].describe().T.round(2), use_container_width=True)

with tab2:
    col1, col2 = st.columns(2)
    with col1:
        fitur_pilih = st.selectbox("Pilih fitur untuk melihat distribusi:", kolom_angka)
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(data=df_tampil, x=fitur_pilih, kde=True, color="#e63946", ax=ax)
        ax.set_title(f"Distribusi {fitur_pilih}")
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.markdown("**Scatter Plot: Usia vs Detak Jantung Maksimum (MaxHR)**")
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.scatterplot(
            data=df_tampil, x="Age", y="MaxHR",
            hue="HeartDisease", palette="coolwarm", alpha=0.75, ax=ax
        )
        ax.set_title("Age vs MaxHR berdasarkan Status HeartDisease")
        st.pyplot(fig)
        plt.close(fig)

with tab3:
    st.subheader("Matriks Korelasi Fitur Numerik")
    corr = df_tampil[kolom_angka + ["HeartDisease"]].corr()
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="Blues", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Heatmap Korelasi")
    st.pyplot(fig)
    plt.close(fig)
    st.info("Catatan: Korelasi tidak selalu menunjukkan hubungan sebab-akibat.")

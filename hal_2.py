import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model_cluster_pipeline.pkl"
DATA_PATH = BASE_DIR / "dataset/heart.csv"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

@st.cache_data
def load_clean_data():
    df = pd.read_csv(DATA_PATH)
    df["RestingBP"] = df["RestingBP"].replace(0, df.loc[df["RestingBP"] > 0, "RestingBP"].median())
    df["Cholesterol"] = df["Cholesterol"].replace(0, df.loc[df["Cholesterol"] > 0, "Cholesterol"].median())
    return df

st.sidebar.markdown("#### Halaman Clustering")
st.markdown('<div class="section-head"><small>03 / CLUSTER STUDIO</small><h1>Patient Segmentation</h1><p>Temukan kelompok karakteristik berdasarkan lima fitur klinis.</p></div>', unsafe_allow_html=True)
st.write("Masukkan lima atribut klinis untuk mengetahui kelompok dengan karakteristik serupa.")
st.info("Hasil segmentasi merupakan analisis eksploratif, bukan diagnosis atau penilaian risiko medis.")

if not MODEL_PATH.exists():
    st.error("File `model_cluster_pipeline.pkl` tidak ditemukan! Jalankan `python train_model.py` terlebih dahulu.")
    st.stop()

model = load_model()
df = load_clean_data()
fitur = ["Age", "RestingBP", "Cholesterol", "MaxHR", "Oldpeak"]

with st.form("form_cluster"):
    c1, c2, c3 = st.columns(3)
    with c1:
        age = st.number_input("Usia (Age)", min_value=18, max_value=100, value=54, step=1)
        resting_bp = st.number_input("Tekanan Darah (RestingBP)", min_value=60, max_value=220, value=130, step=1)
    with c2:
        cholesterol = st.number_input("Kolesterol (Cholesterol)", min_value=80, max_value=650, value=237, step=1)
        max_hr = st.number_input("Detak Jantung Maks (MaxHR)", min_value=60, max_value=220, value=140, step=1)
    with c3:
        oldpeak = st.number_input("Oldpeak (ST Depression)", min_value=-3.0, max_value=7.0, value=1.0, step=0.1)

    submit = st.form_submit_button("🔍 Tentukan Cluster Pasien", type="primary")

if submit:
    try:
        data_baru = pd.DataFrame([{
            "Age": age,
            "RestingBP": resting_bp,
            "Cholesterol": cholesterol,
            "MaxHR": max_hr,
            "Oldpeak": oldpeak
        }])

        cluster_pred = int(model.predict(data_baru)[0])
        df["Cluster"] = model.predict(df[fitur])
        profil = df.groupby("Cluster")[fitur].mean().round(2)

        st.subheader("Hasil Segmentasi")
        st.metric("Pasien Masuk ke Kelompok", f"Cluster {cluster_pred}")
        st.success(f"Berdasarkan kedekatan jarak pada 5 fitur klinis, pasien berada di **Cluster {cluster_pred}**.")

        st.subheader("Perbandingan Profil Rata-rata Tiap Cluster")
        st.dataframe(profil, use_container_width=True)

        # Visualisasi posisi pasien baru
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.scatterplot(data=df, x="Age", y="MaxHR", hue="Cluster", palette="viridis", alpha=0.6, ax=ax)
        ax.scatter(age, max_hr, color="red", s=180, marker="X", label="Pasien Baru", edgecolor="black")
        ax.set_title("Posisi Pasien Baru terhadap Sebaran Cluster (Age vs MaxHR)")
        ax.legend()
        st.pyplot(fig)
        plt.close(fig)

        with st.expander("Lihat data yang dikirim ke model"):
            st.dataframe(data_baru, use_container_width=True)

    except Exception as e:
        st.error(f"Terjadi kesalahan saat memproses prediksi cluster: {e}")

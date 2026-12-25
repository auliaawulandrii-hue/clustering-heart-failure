import streamlit as st
import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "dataset" / "heart.csv")
st.markdown('<div class="hero"><div style="color:#8ee1d8;letter-spacing:2px;font-size:12px">DATA MINING / UNSUPERVISED LEARNING</div><h1>Heart Health Analytics</h1><p>Eksplorasi dan segmentasi karakteristik pasien penyakit jantung.</p></div>', unsafe_allow_html=True)
a,b,c,d = st.columns(4)
a.metric("Total pasien", len(df))
b.metric("Fitur model", 5)
c.metric("Rata-rata usia", f"{df.Age.mean():.1f} tahun")
d.metric("Model tersimpan", "K-Means")
left,right = st.columns([1.2,1])
with left:
    with st.container(border=True):
        st.subheader("Distribusi status penyakit jantung")
        counts = df.HeartDisease.map({0:"Tanpa penyakit",1:"Penyakit jantung"}).value_counts()
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(6, 3.2))
        fig.patch.set_alpha(0)
        ax.pie(counts.values, colors=["#087F8C","#B9DCD8"], startangle=90, wedgeprops={"width":0.25,"edgecolor":"white","linewidth":3})
        ax.text(0,0.08,str(len(df)),ha="center",fontsize=25,fontweight="bold",color="#183047")
        ax.text(0,-0.18,"Total pasien",ha="center",fontsize=10,color="#64748b")
        ax.legend(counts.index,loc="center left",bbox_to_anchor=(0.95,0.5),frameon=False)
        st.pyplot(fig)
        plt.close(fig)
        st.caption(" • ".join(f"{name}: {value} ({value/len(df):.1%})" for name,value in counts.items()))
        st.caption("Status penyakit hanya untuk interpretasi, bukan fitur clustering.")
with right:
    with st.container(border=True):
        st.subheader("Kualitas dataset")
        st.metric("Missing values", int(df.isna().sum().sum()))
        st.metric("Duplikat", int(df.duplicated().sum()))
        st.write(f"Kolesterol = 0: **{(df.Cholesterol == 0).sum()}**")
        st.write(f"Tekanan darah = 0: **{(df.RestingBP == 0).sum()}**")
st.subheader("Tujuan proyek")
a,b = st.columns(2)
with a:
    with st.container(border=True):
        st.markdown("**Business problem**")
        st.write("Mengidentifikasi kelompok pasien dengan karakteristik klinis serupa untuk memahami pola dalam dataset.")
with b:
    with st.container(border=True):
        st.markdown("**Data problem**")
        st.write("Perbedaan skala fitur dan nilai nol tidak valid memerlukan imputasi median serta standardisasi sebelum clustering.")
st.subheader("Jelajahi aplikasi")
for col, title, desc, path in zip(st.columns(3), ["Eksplorasi data","Evaluasi model","Segmentasi pasien"], ["Distribusi, statistik dan korelasi.","Elbow, Silhouette dan perbandingan algoritma.","Input lima fitur untuk menentukan cluster."], ["hal_1.py","evaluasi.py","hal_2.py"]):
    with col:
        with st.container(border=True):
            st.markdown("**"+title+"**")
            st.write(desc)
            st.page_link(path, label="Buka halaman")

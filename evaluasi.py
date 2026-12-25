import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, davies_bouldin_score

BASE = Path(__file__).parent
FEATURES = ["Age","RestingBP","Cholesterol","MaxHR","Oldpeak"]

@st.cache_data
def evaluate():
    df = pd.read_csv(BASE / "dataset" / "heart.csv")
    for col in ["RestingBP","Cholesterol"]:
        df[col] = df[col].replace(0, df.loc[df[col]>0,col].median())
    X = df[FEATURES].dropna()
    scaled = StandardScaler().fit_transform(X)
    rows = []
    for k in range(2,7):
        for name, model in [("K-Means", KMeans(n_clusters=k,random_state=42,n_init=10)),("Agglomerative",AgglomerativeClustering(n_clusters=k))]:
            labels = model.fit_predict(scaled)
            rows.append({"Model":name,"K":k,"Silhouette":silhouette_score(scaled,labels),"DBI":davies_bouldin_score(scaled,labels),"Inertia":getattr(model,"inertia_",None)})
    return pd.DataFrame(rows), df.loc[X.index].copy()

st.markdown('<div class="section-head"><small>02 / MODEL LAB</small><h1>Model Performance</h1><p>Bandingkan algoritma dan jelajahi profil setiap cluster.</p></div>', unsafe_allow_html=True)
st.caption("Perbandingan dua algoritma pada lima fitur numerik yang sama.")
scores, df = evaluate()
km = scores[(scores.Model=="K-Means") & (scores.K==2)].iloc[0]
agg = scores[(scores.Model=="Agglomerative") & (scores.K==2)].iloc[0]
a,b,c = st.columns(3)
a.metric("Silhouette K-Means (K=2)",f"{km.Silhouette:.3f}")
b.metric("Silhouette Agglomerative (K=2)",f"{agg.Silhouette:.3f}")
c.metric("DBI K-Means (K=2)",f"{km.DBI:.3f}")
a,b = st.columns(2)
with a:
    st.subheader("Elbow Method")
    st.line_chart(scores[scores.Model=="K-Means"].set_index("K")["Inertia"])
with b:
    st.subheader("Silhouette Score")
    st.line_chart(scores.pivot(index="K",columns="Model",values="Silhouette"))
st.dataframe(scores.round(3),hide_index=True,use_container_width=True)
st.caption("Silhouette mendekati 1 lebih baik; DBI mendekati 0 lebih baik. Evaluasi ini bersifat intrinsik pada dataset.")
st.info("Model yang telah diserialisasi adalah K-Means K=2. Nilai silhouette yang rendah menunjukkan pemisahan cluster terbatas.")
model = joblib.load(BASE / "model_cluster_pipeline.pkl")
df["Cluster"] = model.predict(df[FEATURES]).astype(str)
st.subheader("Profil cluster model tersimpan")
a,b = st.columns(2)
with a:
    st.bar_chart(df.Cluster.value_counts().sort_index())
with b:
    st.dataframe(df.groupby("Cluster")[FEATURES].mean().round(2),use_container_width=True)
st.subheader("Status penyakit berdasarkan cluster")
st.dataframe(pd.crosstab(df.Cluster,df.HeartDisease),use_container_width=True)
st.download_button("Unduh hasil clustering",df.to_csv(index=False),"hasil_clustering.csv","text/csv")

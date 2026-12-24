import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score, davies_bouldin_score

df = pd.read_csv("dataset/heart.csv")

# Membersihkan anomali nilai 0 pada RestingBP dan Cholesterol
median_bp = df.loc[df["RestingBP"] > 0, "RestingBP"].median()
median_chol = df.loc[df["Cholesterol"] > 0, "Cholesterol"].median()
df["RestingBP"] = df["RestingBP"].replace(0, median_bp)
df["Cholesterol"] = df["Cholesterol"].replace(0, median_chol)

# 2. Menentukan fitur numerik
fitur = ["Age", "RestingBP", "Cholesterol", "MaxHR", "Oldpeak"]
X = df[fitur].dropna()

# 3. Scaling untuk evaluasi
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Evaluasi & Perbandingan 2 Model (K-Means vs Agglomerative)
print("=== Evaluasi K-Means ===")
for k in range(2, 7):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaled)
    sil = silhouette_score(X_scaled, labels)
    dbi = davies_bouldin_score(X_scaled, labels)
    print(f"k={k} | Inertia={km.inertia_:.2f} | Silhouette={sil:.3f} | DBI={dbi:.3f}")

print("\n=== Evaluasi Agglomerative Clustering ===")
for k in range(2, 7):
    agg = AgglomerativeClustering(n_clusters=k)
    labels = agg.fit_predict(X_scaled)
    sil = silhouette_score(X_scaled, labels)
    dbi = davies_bouldin_score(X_scaled, labels)
    print(f"k={k} | Silhouette={sil:.3f} | DBI={dbi:.3f}")

# 5. Serialisasi Pipeline Terbaik (StandardScaler + KMeans k=2)
pipeline = make_pipeline(
    StandardScaler(),
    KMeans(n_clusters=2, random_state=42, n_init=10)
)
pipeline.fit(X)

# Simpan profil rata-rata tiap cluster untuk interpretasi di Streamlit
df_hasil = df.loc[X.index].copy()
df_hasil["Cluster"] = pipeline.predict(X)
profil = df_hasil.groupby("Cluster")[fitur].mean().round(2)
print("\n=== Profil Rata-rata Tiap Cluster ===")
print(profil)

joblib.dump(pipeline, "model_cluster_pipeline.pkl")
print("\nModel berhasil disimpan sebagai model_cluster_pipeline.pkl")

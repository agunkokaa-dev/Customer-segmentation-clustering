import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def scale_data(df: pd.DataFrame) -> pd.DataFrame:
    rfm_log = np.log1p(df)
    scaler = StandardScaler()
    scaled = scaler.fit_transform(rfm_log)
    return pd.DataFrame(scaled, columns=rfm_log.columns)

def optimal_k(data: pd.DataFrame, k_optimal=10) -> list:
    wcss = []
    for k in range(1, k_optimal + 1):
        kmeans = KMeans(n_clusters=k, init="k-means++", random_state=42)
        kmeans.fit(data)
        wcss.append(kmeans.inertia_)
    return wcss

def run_clustering(data: pd.DataFrame, k: int):
    model = KMeans(n_clusters=k, init="k-means++", random_state=42)
    clusters = model.fit_predict(data)
    return clusters

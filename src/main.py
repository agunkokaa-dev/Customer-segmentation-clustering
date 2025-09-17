import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib.pyplot as plt
import seaborn as sns

from src.preprocess import load_data, clean_data, create_rfm
from src.model import scale_data, optimal_k, run_clustering


def visualize_clusters(rfm):
    plt.figure(figsize=(8,6))
    sns.scatterplot(
        x="Recency", y="Monetary",
        hue="Cluster", data=rfm, palette="Set2", s=100
    )
    plt.title("Customer Segmentation (RFM)")
    plt.xlabel("Recency (days)")
    plt.ylabel("Monetary (total spend)")
    plt.legend(title="Cluster")
    plt.show()


def main():
    df = load_data(r"D:\AI\Mechine Learning\Customer Segmentation Clustering\data\archive (1)\online_retail_II.csv")
    df = clean_data(df)
    rfm = create_rfm(df)

    scale_rfm = scale_data(rfm)
    k_optimal = 4
    clusters = run_clustering(scale_rfm, k_optimal)

    rfm["Cluster"] = clusters

    # 🔹 Print hasil
    print("\n🔹 RFM with clusters:")
    print(rfm.head())

    print("\n🔹 Rata-rata tiap cluster:")
    print(rfm.groupby("Cluster").mean().round(2))

    # 🔹 Visualisasi
    visualize_clusters(rfm)


if __name__ == "__main__":
    main()

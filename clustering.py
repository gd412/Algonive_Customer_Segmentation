from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# 🔥 Step 1: Elbow Method
def find_optimal_clusters(X_scaled):
    inertia = []

    K = range(1, 11)
    for k in K:
        kmeans = KMeans(n_clusters=k, random_state=42)
        kmeans.fit(X_scaled)
        inertia.append(kmeans.inertia_)

    plt.figure(figsize=(8,5))
    plt.plot(K, inertia, marker='o')
    plt.title("Elbow Method")
    plt.xlabel("Number of Clusters")
    plt.ylabel("Inertia")
    plt.show()


# 🔥 Step 2: Clustering Function
def perform_clustering(rfm):
    X = rfm[['Recency', 'Frequency', 'Monetary']]

    # Scaling
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 🔥 Show elbow graph
    find_optimal_clusters(X_scaled)

    # 👉 CHANGE THIS AFTER SEEING GRAPH
    kmeans = KMeans(n_clusters=4, random_state=42)

    # Fit model
    rfm['Cluster'] = kmeans.fit_predict(X_scaled)

    return rfm, kmeans
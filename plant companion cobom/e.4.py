# -----------------------------------------------
# Compare Agglomerative, K-Means, and DBSCAN
# -----------------------------------------------

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.cluster import KMeans, DBSCAN
from scipy.spatial.distance import pdist, squareform
from collections import Counter

# Step 1: Generate synthetic dataset
X, _ = make_classification(
    n_samples=200, 
    n_features=10, 
    n_informative=5,
    n_clusters_per_class=2, 
    random_state=0
)

# ------------------------------
# Step 2: Agglomerative clustering (manual implementation)
# ------------------------------
def agglomerative_clustering(X, n_clusters):
    # Compute full distance matrix
    D = squareform(pdist(X, metric='euclidean'))
    np.fill_diagonal(D, np.inf)  # ignore self-distance
    
    clusters = [{i} for i in range(len(X))]
    distances = D.copy()
    
    while len(clusters) > n_clusters:
        i, j = np.unravel_index(np.argmin(distances), distances.shape)
        clusters[i] = clusters[i].union(clusters[j])
        clusters.pop(j)
        
        mask = np.ones(distances.shape[0], dtype=bool)
        mask[j] = False
        distances = distances[mask][:, mask]
        
        # Update distances for the merged cluster
        for k in range(len(clusters)):
            if k == i:
                continue
            min_dist = np.inf
            for a in clusters[i]:
                for b in clusters[k]:
                    dist = np.linalg.norm(X[a] - X[b])
                    if dist < min_dist:
                        min_dist = dist
            distances[i, k] = distances[k, i] = min_dist
    
    # Assign labels
    labels = np.zeros(len(X), dtype=int)
    for idx, cluster in enumerate(clusters):
        for sample in cluster:
            labels[sample] = idx
    return labels

labels_agglom = agglomerative_clustering(X, n_clusters=3)

# ------------------------------
# Step 3: K-Means clustering
# ------------------------------
labels_km = KMeans(n_clusters=3, random_state=0).fit_predict(X)

# ------------------------------
# Step 4: DBSCAN clustering
# ------------------------------
labels_db = DBSCAN(eps=3, min_samples=5).fit_predict(X)

# ------------------------------
# Step 5: Cluster size counts
# ------------------------------
print("Counts per cluster:")
print("Agglomerative:", Counter(labels_agglom))
print("KMeans:", Counter(labels_km))
print("DBSCAN:", Counter(labels_db))

# ------------------------------
# Step 6: Visualization (first two features)
# ------------------------------
plt.figure(figsize=(12,4))
for i, (lab, title) in enumerate(zip([labels_agglom, labels_km, labels_db],
                                     ["Agglomerative","KMeans","DBSCAN"])):
    plt.subplot(1, 3, i+1)
    plt.scatter(X[:,0], X[:,1], c=lab, cmap='tab10', s=20)
    plt.title(title)
    plt.xlabel("Feature 1")
    plt.ylabel("Feature 2")
    plt.tight_layout()

plt.show()

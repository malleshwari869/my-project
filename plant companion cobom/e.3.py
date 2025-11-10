# -----------------------------------------------
# DBSCAN Clustering on Spatial Data
# -----------------------------------------------

import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN
from sklearn.datasets import make_moons

# Step 1: Generate sample data
# make_moons creates two interleaving half circles (non-linear clusters)
X, _ = make_moons(n_samples=300, noise=0.05, random_state=0)

# Step 2: Apply DBSCAN
# eps = maximum distance between two samples to be considered neighbors
# min_samples = minimum points to form a dense region
db = DBSCAN(eps=0.2, min_samples=5)
labels = db.fit_predict(X)

# Step 3: Count clusters and noise points
n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
n_noise = list(labels).count(-1)
print(f"Estimated clusters: {n_clusters}, Noise points: {n_noise}")

# Step 4: Visualize clusters
plt.figure(figsize=(8,6))
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='Paired', s=30)
plt.title("DBSCAN Clustering")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()

# -----------------------------------------------
# Hierarchical Clustering & Dendrogram
# -----------------------------------------------

import numpy as np
from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs

# Step 1: Generate synthetic data
# 50 samples grouped into 3 clusters
X, _ = make_blobs(n_samples=50, centers=3, random_state=42)

# Step 2: Compute hierarchical clustering linkage
# 'ward' minimizes the variance of clusters being merged
Z = linkage(X, method='ward')

# Step 3: Plot the dendrogram
plt.figure(figsize=(10, 5))
dendrogram(
    Z,                  # linkage matrix
    truncate_mode='level',  # show only last p merged clusters
    p=5,                   # number of levels to show
    leaf_rotation=90.,     # rotate leaf labels for readability
    leaf_font_size=10.      # font size for leaf labels
)

# Step 4: Add title and labels
plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Sample index")
plt.ylabel("Distance")

# Step 5: Show plot
plt.show()

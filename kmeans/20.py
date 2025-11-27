'''20. Write a program to cluster a set of points using K-means for IRIS
dataset. Consider, K=3, clusters. Consider Euclidean distance as the
distance measure. Randomly initialize a cluster mean as one of the data
points. Iterate at least for 10 iterations. After iterations are over, print the
final cluster means for each of the clusters.'''

import pandas as pd
import numpy as np

df = pd.read_csv("IRIS.csv")

X = df.iloc[:, 0:4].values

np.random.seed(0)
indices = np.random.choice(len(X), 3, replace=False)
centroids = X[indices].astype(float)

k = 3
iterations = 10

for _ in range(iterations):
    distances = np.linalg.norm(X[:, np.newaxis, :] - centroids[np.newaxis, :, :], axis=2)
    labels = np.argmin(distances, axis=1)
    
    new_centroids = centroids.copy()
    for i in range(k):
        points_in_cluster = X[labels == i]
        if len(points_in_cluster) > 0:
            new_centroids[i] = points_in_cluster.mean(axis=0)
    centroids = new_centroids

print("Final cluster means (centroids):")
for i, c in enumerate(centroids):
    print(f"Cluster {i+1} mean:", c)
 
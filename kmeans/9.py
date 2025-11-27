'''9. Write a program to do the following: You have given a collection of 8
points. P1=[0.1,0.6] P2=[0.15,0.71] P3=[0.08,0.9] P4=[0.16, 0.85]
P5=[0.2,0.3] P6=[0.25,0.5] P7=[0.24,0.1] P8=[0.3,0.2]. Perform the k-mean
clustering with initial centroids as m1=P1 =Cluster#1=C1 and
m2=P8=cluster#2=C2. Answer the following 1] Which cluster does P6
belong to? 2] What is the population of a cluster around m2? 3] What is
the updated value of m1 and m2?'''

import math

points = {
    "P1": (0.1, 0.6),
    "P2": (0.15, 0.71),
    "P3": (0.08, 0.9),
    "P4": (0.16, 0.85),
    "P5": (0.2, 0.3),
    "P6": (0.25, 0.5),
    "P7": (0.24, 0.1),
    "P8": (0.3, 0.2)
}

m1 = points["P1"]
m2 = points["P8"]

def dist(p, q):
    return math.sqrt((p[0] - q[0])**2 + (p[1] - q[1])**2)

cluster1 = []
cluster2 = []

for name, p in points.items():
    d1 = dist(p, m1)
    d2 = dist(p, m2)
    if d1 <= d2:
        cluster1.append(name)
    else:
        cluster2.append(name)

p6_cluster = "C1" if "P6" in cluster1 else "C2"
print("P6 belongs to:", p6_cluster)
print("Population of cluster around m2 (C2):", len(cluster2))

def centroid(cluster):
    n = len(cluster)
    sx = sum(points[i][0] for i in cluster)
    sy = sum(points[i][1] for i in cluster)
    return (sx/n, sy/n)

new_m1 = centroid(cluster1)
new_m2 = centroid(cluster2)

print("Updated m1:", new_m1)
print("Updated m2:", new_m2)
 
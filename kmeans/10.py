'''10. Write a program to do the following: You have given a collection of 8
points. P1=[2, 10] P2=[2, 5] P3=[8, 4] P4=[5, 8] P5=[7,5] P6=[6, 4] P7=[1, 2]
P8=[4, 9]. Perform the k-mean clustering with initial centroids as m1=P1
=Cluster#1=C1 and m2=P4=cluster#2=C2, m3=P7 =Cluster#3=C3. Answer
the following 1] Which cluster does P6 belong to? 2] What is the
population of a cluster around m3? 3] What is the updated value of m1,
m2, m3?'''

import numpy as np

pts = np.array([
    [2,10],[2,5],[8,4],[5,8],[7,5],[6,4],[1,2],[4,9]
])
# m1=P1, m2=P4, m3=P7
m1, m2, m3 = pts[0].astype(float), pts[3].astype(float), pts[6].astype(float)

def assign3(pts, m1, m2, m3):
    D = np.vstack([
        np.linalg.norm(pts - m1, axis=1),
        np.linalg.norm(pts - m2, axis=1),
        np.linalg.norm(pts - m3, axis=1),
    ]).T
    labels = D.argmin(axis=1)
    c1 = np.where(labels==0)[0]; c2 = np.where(labels==1)[0]; c3 = np.where(labels==2)[0]
    return c1, c2, c3

def update(pts, idx):
    return pts[idx].mean(axis=0) if len(idx)>0 else np.array([np.nan,np.nan])

for _ in range(10):
    c1, c2, c3 = assign3(pts, m1, m2, m3)
    m1n, m2n, m3n = update(pts, c1), update(pts, c2), update(pts, c3)
    if np.allclose([m1n,m2n,m3n],[m1,m2,m3]): break
    m1, m2, m3 = m1n, m2n, m3n

p6_cluster = 1 if 5 in c1 else (2 if 5 in c2 else 3)
pop_c3 = len(c3)

print("Final m1:", m1, "m2:", m2, "m3:", m3)
print("Clusters C1:", c1, "C2:", c2, "C3:", c3)
print("1) Cluster of P6:", p6_cluster)
print("2) Population around m3:", pop_c3)
print("3) Updated m1, m2, m3 as above.")
 
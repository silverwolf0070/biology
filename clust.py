import numpy as np
import matplotlib.pyplot as plt
from scipy.cluster import hierarchy
from scipy.spatial.distance import pdist
from scipy.cluster.hierarchy import fcluster

X = np.genfromtxt("bio.csv", delimiter=" ")

distance_matrix = pdist(X, metric='euclidean')
Z = hierarchy.linkage(distance_matrix, method='average')

# plt.figure(figsize=(12, 6))
# hierarchy.dendrogram(Z, 
#                      truncate_mode='lastp',
#                      p=30,
#                      leaf_rotation=90,
#                      leaf_font_size=10,
#                      show_contracted=True)
# plt.title("Дендрограмма (иерархическая кластеризация)")
# plt.xlabel("Объекты / Кластеры")
# plt.ylabel("Расстояние (евклидово)")
# plt.grid(True, alpha=0.3)
# plt.tight_layout()
# plt.show()

plt.figure(figsize=(10, 5))
i=1
for z in Z:
    plt.plot(i, z[2], marker='o', color='blue')
    i+=1
plt.title("Расстояние между кластерами")
plt.xlabel("Номер шага")
plt.ylabel("Расстояние")
plt.show()

threshold = 10.0
clusters = fcluster(Z, t=threshold, criterion='distance')
n_clusters = len(set(clusters))
print(f"Найдено {n_clusters} кластеров")
print("Метки кластеров:", clusters)

plt.figure(figsize=(15, 10))

scatter = plt.scatter(X[:, 0], X[:, 1], 
                         c=clusters, 
                         cmap='viridis', 
                         s=80, 
                         edgecolor='k',
                         alpha=0.8)
    
plt.title("Результат кластерного анализа")
plt.xlabel("Антиженская продолжительность жизни")
plt.ylabel("Антикоэффициент младенческой смертности")

for i in range(n_clusters):
        cluster_points = X[clusters == i+1]
        plt.annotate(f'Кластер {i+1}', 
                    (cluster_points[:, 0].mean(), cluster_points[:, 1].mean()),
                    fontsize=12, weight='bold',
                    bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))

plt.colorbar(scatter, label='Кластер')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
from geopy import distance
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def initialization_distance(latitude=[], longtitude=[], lable=[]):
    list_distance = []
    for i in range(len(lable)):
        series_of_distance = []
        for j in range(len(lable)):
            one_distance = distance.distance((latitude[i], longtitude[i]), (latitude[j], longtitude[j])).km
            one_distance = round((one_distance), 4)
            series_of_distance.append(one_distance)
        list_distance.append(series_of_distance)
        
    # # Printing distance
    # print(list_distance)
    
    return list_distance

def optimize_k_means(data, k_max):
    means = []
    inertias = []

    for k in range(1, k_max):
        kmeans = KMeans(n_clusters=k)
        kmeans.fit(data)
        
        means.append(k)
        inertias.append(kmeans.inertia_)
      
    fig=plt.subplots(figsize=(k_max+1, k_max+1))
    plt.plot(means, inertias, "o-")
    plt.xlabel("Number of Cluster")
    plt.ylabel("Intertia")
    plt.grid(True)
    plt.show()

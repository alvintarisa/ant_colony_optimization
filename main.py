from matplotlib.colors import ListedColormap
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import pandas as pd

import util
import ant_colony_optimization

def main():
    x = [-7.5676, -7.5663, -7.5863, -7.5701, -7.5165, -7.5166, -7.5542, -7.5511, -7.5779, -7.5341, -7.5315, -7.5837, -7.5665, -7.5661, -7.5908, -7.5783, -7.5875, -7.5545, -7.5534, -7.5940, -7.5384, -7.5666, -7.5677, -7.5486, -7.5434, -7.5548]
    y = [112.5021, 112.5030, 112.5476, 112.5425, 112.5130, 112.5068, 112.5114, 112.5114, 112.5000, 112.5124, 112.5134, 112.5191, 112.5351, 112.5099, 112.5126, 112.5332, 112.5329, 112.5225, 112.5292, 112.5322, 112.5376, 112.5252, 112.5242, 112.5392, 112.5360, 112.5156]
    label = ["SDN Gedangan 1", "SDN Gedangan 2", "SDN Jiyu 1", "SDN Jiyu 2", "SDN Kaligoro", "SDN Karangasem", "SDN Karangdiyeng 1", "SDN Karangdiyeng 2", "SDN Kepuharum", "SDN Kepuhpandak 1", "SDN Kepuhpandak 2", "SDN Kertosari", "SDN Ketidur", "SDN Kutorejo", "SDN Payungrejo", "SDN Sampangagung 1", "SDN Sampangagung 2", "SDN Sawo 1 Kutorejo", "SDN Sawo 2 Kutorejo", "SDN Simbaringin", "SDN Singowangi", "SDN Windurejo 1", "SDN Windurejo 2", "SDN Wonodadi 1", "SDN Wonodadi 2", "SD Islam Roudlotul Qur’an"]
    
    
    xpoints = x
    ypoints = y
    
    plt.plot(xpoints, ypoints, "o")
    plt.show()
    
    df = pd.DataFrame(list(zip(x, y, label)), columns=["Latitude", "Longtitude", "Label"])
    
    # Determine the optimal number of ant(/s)
    util.optimize_k_means(df[["Latitude", "Longtitude"]], 10)

    # Based on that result, the different start to lose significant at 3 or 4. 
    # Because in real-life 3 delivery personel use less resource comapre to 4 delivery, we will use 3 instead.
    kmeans = KMeans(n_clusters=3)
    kmeans.fit(df[["Latitude", "Longtitude"]])
    df['kmeans_group'] = kmeans.labels_
    
    # We divide locations into 3 groups using KMean to optimize delivery distance
    print(df)
    
    colors = ListedColormap(['r','b','g'])
    scatter = plt.scatter(x=df['Latitude'], y=df["Longtitude"], c=df["kmeans_group"], cmap=colors)
    plt.legend(handles=scatter.legend_elements()[0], labels=["Group 1", "Group 2", "Group 3"])
    plt.show()
    group_1_Latitude = []
    group_1_Longtitude = []
    group_1_label = []
    group_2_Latitude = []
    group_2_Longtitude = []
    group_2_label = []
    group_3_Latitude = []
    group_3_Longtitude = []
    group_3_label = []
    for i in range(len(df["Latitude"])):
      if df["kmeans_group"][i] == 0:
        group_1_Latitude.append(df["Latitude"][i])
        group_1_Longtitude.append(df["Longtitude"][i])
        group_1_label.append(label[i])
      if df["kmeans_group"][i] == 1:
        group_2_Latitude.append(df["Latitude"][i])
        group_2_Longtitude.append(df["Longtitude"][i])
        group_2_label.append(label[i])
      if df["kmeans_group"][i] == 2:
        group_3_Latitude.append(df["Latitude"][i])
        group_3_Longtitude.append(df["Longtitude"][i])
        group_3_label.append(label[i])
    
    print(df["kmeans_group"][0])
    
    distance_1 = util.initialization_distance(group_1_Latitude, group_1_Longtitude, group_1_label)
    distance_2 = util.initialization_distance(group_2_Latitude, group_2_Longtitude, group_2_label)
    distance_3 = util.initialization_distance(group_3_Latitude, group_3_Longtitude, group_3_label)
    
    print("For first ant:")
    rute_terbaik_1, jarak_terdekat_1 = ant_colony_optimization.main(distance_1, group_1_label)
    print("\nFor second ant:")
    rute_terbaik_2, jarak_terdekat_2 = ant_colony_optimization.main(distance_2, group_2_label)
    print("\nFor third ant:")
    rute_terbaik_3, jarak_terdekat_3 = ant_colony_optimization.main(distance_3, group_3_label)
    
if __name__== '__main__':
    main()    

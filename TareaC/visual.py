import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Load dataset and Correct strange symbol in Goal Difference (−)
df = pd.read_csv("FIFA - 1930.csv")
df["Goal Difference"] = df["Goal Difference"].replace("−", "-", regex=True)
df["Goal Difference"] = df["Goal Difference"].astype(int)


#Vi1: Correlation heatmap
"""A correlation heatmap shows how related the variables are to each other.
    Close to 1 → strong positive relationship
    Close to -1 → strong negative relationship
    Close to 0 → almost no relationship"""

plt.figure()
correlation = df.corr(numeric_only=True)
sns.heatmap(correlation, annot=True)
plt.title("Correlation Heatmap - FIFA 1930")
plt.show()



#Vi2: histogram the Goals For
"""It is a histogram, it shows how the goals scored (Goals For) are distributed."""
plt.figure()
sns.histplot(df["Goals For"], bins=5, kde=True)
plt.title("Distribution of Goals Scored - FIFA 1930")
plt.xlabel("How many teams have that amount?")
plt.ylabel("E")
plt.show()



#Vi3: Goals For vs Goals Against
"""Cluster It's a machine learning technique that groups teams based on statistical similarity.
    The algorithm used was KMeans."""
    
features = df[["Goals For", "Goals Against", "Points"]]

scaler = StandardScaler()
scaled = scaler.fit_transform(features)

kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(scaled)

plt.figure()
sns.scatterplot(data=df, x="Goals For", y="Goals Against", hue="Cluster")
plt.title("Team Clusters - FIFA 1930")
plt.show()



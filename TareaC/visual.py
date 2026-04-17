import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Cargar el dataset completo (FIFA.csv)
df = pd.read_csv("FIFA.csv", sep=";")

# Limpiar el símbolo extraño en Goal Difference (ej: "−" a "-")
df["Goal Difference"] = df["Goal Difference"].replace("−", "-", regex=True)
df["Goal Difference"] = pd.to_numeric(df["Goal Difference"], errors="coerce")

# Asegurar tipos numéricos
numeric_cols = ["Games Played", "Win", "Draw", "Loss", "Goals For", "Goals Against", "Goal Difference", "Points", "year"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Eliminar filas con valores nulos en columnas clave
df = df.dropna(subset=numeric_cols)

# -------------------------------------------------------------------
# VISUALIZACIÓN 1: Heatmap de correlación (considerando el año)
# -------------------------------------------------------------------
plt.figure(figsize=(10, 6))
correlation = df[numeric_cols].corr()
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap - FIFA World Cup (1930-2022)")
plt.tight_layout()
plt.show()

# -------------------------------------------------------------------
# VISUALIZACIÓN 2: Distribución de goles a favor a través de los años
# -------------------------------------------------------------------
plt.figure(figsize=(12, 6))
sns.histplot(data=df, x="Goals For", bins=20, kde=True, color="green", alpha=0.6)
plt.title("Distribution of Goals Scored (All Teams, All Editions)")
plt.xlabel("Goals For")
plt.ylabel("Number of Teams")
plt.tight_layout()
plt.show()

# -------------------------------------------------------------------
# VISUALIZACIÓN 3: Clústeres (KMeans) usando año + rendimiento
# -------------------------------------------------------------------
# Seleccionar características para clustering
features = df[["Goals For", "Goals Against", "Points", "year"]]

# Estandarizar
scaler = StandardScaler()
scaled = scaler.fit_transform(features)

# Aplicar KMeans
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
df["Cluster"] = kmeans.fit_predict(scaled)

# Gráfico de clústeres (Goals For vs Goals Against, coloreado por cluster y con tamaño según año)
plt.figure(figsize=(12, 7))
scatter = sns.scatterplot(
    data=df,
    x="Goals For",
    y="Goals Against",
    hue="Cluster",
    size="year",
    sizes=(20, 200),
    palette="Set2",
    alpha=0.7
)
plt.title("Team Clusters Based on Goals & Points (with Year as Size)")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

# Opcional: mostrar centroides de los clústeres
print("Cluster centers (scaled):")
print(pd.DataFrame(scaler.inverse_transform(kmeans.cluster_centers_), columns=features.columns))
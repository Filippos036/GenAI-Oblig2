import pandas as pd
import matplotlib.pyplot as plt

# --- 1. Les inn datasettet ---
df = pd.read_csv("CSV/imdb_top20.csv")  # bytt til korrekt filbane hvis nødvendig

# --- 2. Enkel statistikk på rating ---
print("📊 Statistikker for IMDb_rating:")
print(df['IMDb_rating'].describe())  # viser count, mean, std, min, 25%, 50%, 75%, max

# --- 3. Histogram av ratingfordeling ---
plt.figure(figsize=(8,5))
plt.hist(df['IMDb_rating'], bins=8, color='skyblue', edgecolor='black')
plt.title('Fordeling av IMDb-ratinger')
plt.xlabel('IMDb_rating')
plt.ylabel('Antall filmer')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# --- 4. Boxplot for å se spredning og uteliggere ---
plt.figure(figsize=(6,4))
plt.boxplot(df['IMDb_rating'], vert=False)
plt.title('Boxplot av IMDb-ratinger')
plt.xlabel('IMDb_rating')
plt.show()

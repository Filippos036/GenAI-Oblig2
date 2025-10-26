import pandas as pd

# --- 1. Les inn datasettet ---
df = pd.read_csv("CSV/imdb_top20.csv")

# --- 2. Finn filmen med høyest rating ---
hoyest_rating = df.loc[df['IMDb_rating'].idxmax()]
print("🎬 Film med høyest rating:")
print(hoyest_rating)

# --- 3. Finn filmen med lavest rating ---
lavest_rating = df.loc[df['IMDb_rating'].idxmin()]
print("\n🎬 Film med lavest rating:")
print(lavest_rating)

# --- 4. Alternativ: Vis topp 5 og bunn 5 filmer ---
print("\n🏆 Topp 5 filmer:")
print(df.nlargest(5, 'IMDb_rating')[['Tittel', 'År', 'IMDb_rating']])

print("\n📉 Bunn 5 filmer:")
print(df.nsmallest(5, 'IMDb_rating')[['Tittel', 'År', 'IMDb_rating']])

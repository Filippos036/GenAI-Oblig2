import pandas as pd

# Les CSV-filen
df = pd.read_csv('CSV/imdb_top20.csv')

# Finn filmen med høyest rating
høyest = df.loc[df['IMDb_rating'].idxmax()]

# Finn filmen med lavest rating
lavest = df.loc[df['IMDb_rating'].idxmin()]

# Skriv ut resultatene
print("=" * 60)
print("FILM MED HØYEST IMDb-RATING:")
print("=" * 60)
print(f"Tittel: {høyest['Tittel']}")
print(f"År: {høyest['År']}")
print(f"IMDb Rating: {høyest['IMDb_rating']}")
print(f"Antall stemmer: {høyest['Antall_stemmer']:,}")

print("\n" + "=" * 60)
print("FILM MED LAVEST IMDb-RATING:")
print("=" * 60)
print(f"Tittel: {lavest['Tittel']}")
print(f"År: {lavest['År']}")
print(f"IMDb Rating: {lavest['IMDb_rating']}")
print(f"Antall stemmer: {lavest['Antall_stemmer']:,}")

print("\n" + "=" * 60)
print(f"Forskjell i rating: {høyest['IMDb_rating'] - lavest['IMDb_rating']:.2f}")
print("=" * 60)
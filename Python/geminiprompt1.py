import pandas as pd

# Angi filnavnet
file_name = "CSV/imdb_top20.csv"

# Laster inn CSV-filen i en pandas DataFrame
try:
    df = pd.read_csv(file_name)
except FileNotFoundError:
    print(f"Feil: Filen '{file_name}' ble ikke funnet.")
    exit()

# Sørg for at 'IMDb_rating' kolonnen er numerisk.
# 'errors='coerce'' vil sette ikke-numeriske verdier til NaN
df['IMDb_rating'] = pd.to_numeric(df['IMDb_rating'], errors='coerce')

# Fjerner eventuelle rader der ratingen er NaN etter konvertering
df.dropna(subset=['IMDb_rating'], inplace=True)

# 1. Finn filmen med HØYEST IMDb-rating
# idxmax() finner indeksen til den høyeste verdien i kolonnen
highest_rated_movie = df.loc[df['IMDb_rating'].idxmax()]

# 2. Finn filmen med LAVEST IMDb-rating
# idxmin() finner indeksen til den laveste verdien i kolonnen
lowest_rated_movie = df.loc[df['IMDb_rating'].idxmin()]

# Skriver ut resultatene
print("--- Resultater fra IMDb Top 20-listen ---")
print("\n🥇 Film med HØYEST IMDb-rating:")
print(f"  Tittel: {highest_rated_movie['Tittel']}")
print(f"  År: {highest_rated_movie['År']}")
print(f"  Rating: {highest_rated_movie['IMDb_rating']}")
print(f"  Antall stemmer: {highest_rated_movie['Antall_stemmer']}")

print("\n🔻 Film med LAVEST IMDb-rating:")
print(f"  Tittel: {lowest_rated_movie['Tittel']}")
print(f"  År: {lowest_rated_movie['År']}")
print(f"  Rating: {lowest_rated_movie['IMDb_rating']}")
print(f"  Antall stemmer: {lowest_rated_movie['Antall_stemmer']}")
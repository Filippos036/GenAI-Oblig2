import pandas as pd
import numpy as np

# Angi filnavnet
file_name = "CSV/imdb_top20.csv"

# Laster inn CSV-filen i en pandas DataFrame
try:
    df = pd.read_csv(file_name)
except FileNotFoundError:
    print(f"Feil: Filen '{file_name}' ble ikke funnet.")
    exit()

# --- Dataforberedelse ---

# Sørg for at kolonnene er numeriske og håndterer eventuelle feil
df['IMDb_rating'] = pd.to_numeric(df['IMDb_rating'], errors='coerce')
df['Antall_stemmer'] = pd.to_numeric(df['Antall_stemmer'], errors='coerce')

# Fjerner rader med manglende verdier (NaN) som kan ha oppstått under konvertering
df.dropna(subset=['IMDb_rating', 'Antall_stemmer'], inplace=True)

# --- Korrelasjonsanalyse ---

# Beregner Pearson's korrelasjonskoeffisient mellom de to kolonnene
# 'df.corr()' beregner korrelasjonsmatrisen for alle numeriske kolonner.
correlation_matrix = df[['IMDb_rating', 'Antall_stemmer']].corr()

# Henter ut selve korrelasjonsverdien mellom de to variablene
correlation_value = correlation_matrix.loc['IMDb_rating', 'Antall_stemmer']

# --- Resultater og Tolkning ---

print("--- Analyse av sammenheng mellom Rating og Stemmer ---")
print(f"\nPearson's Korrelasjonskoeffisient (r) er: {correlation_value:.4f}")

if correlation_value > 0.7:
    interpretation = "Sterk positiv korrelasjon: Høyere rating henger sterkt sammen med høyere antall stemmer."
elif correlation_value > 0.3:
    interpretation = "Moderat positiv korrelasjon: Høyere rating har en tendens til å ha et høyere antall stemmer."
elif correlation_value < -0.7:
    interpretation = "Sterk negativ korrelasjon: Høyere rating henger sterkt sammen med lavere antall stemmer."
elif correlation_value < -0.3:
    interpretation = "Moderat negativ korrelasjon: Høyere rating har en tendens til å ha et lavere antall stemmer."
else:
    interpretation = "Svak eller ingen lineær korrelasjon: Det er liten eller ingen lineær sammenheng mellom rating og antall stemmer i dette datasettet."

print(f"Tolkning: {interpretation}")
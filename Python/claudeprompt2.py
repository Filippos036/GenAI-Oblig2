import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Les CSV-filen
df = pd.read_csv('CSV/imdb_top20.csv')

# Beregn korrelasjon mellom år og rating
korrelasjon = df['År'].corr(df['IMDb_rating'])

# Manuell lineær regresjon (y = mx + b)
x = df['År']
y = df['IMDb_rating']
n = len(x)

# Beregn slope (m) og intercept (b)
x_mean = x.mean()
y_mean = y.mean()
slope = ((x - x_mean) * (y - y_mean)).sum() / ((x - x_mean) ** 2).sum()
intercept = y_mean - slope * x_mean

# R² (forklaringskraft)
y_pred = slope * x + intercept
ss_tot = ((y - y_mean) ** 2).sum()
ss_res = ((y - y_pred) ** 2).sum()
r_squared = 1 - (ss_res / ss_tot)

# Gruppestatistikk etter tiår
df['Tiår'] = (df['År'] // 10) * 10
tiår_stats = df.groupby('Tiår').agg({
    'IMDb_rating': ['mean', 'count']
}).round(2)

# Skriv ut resultater
print("=" * 70)
print("ANALYSE: FILMÅR VS IMDb-RATING")
print("=" * 70)

print(f"\nKorrelasjon mellom år og rating: {korrelasjon:.4f}")
if korrelasjon > 0.1:
    print("→ Positiv korrelasjon: Nyere filmer har HØYERE ratings")
elif korrelasjon < -0.1:
    print("→ Negativ korrelasjon: Eldre filmer har HØYERE ratings")
else:
    print("→ Svak/ingen klar sammenheng mellom år og rating")

print(f"\nLineær regresjon:")
print(f"  Stigning (slope): {slope:.6f}")
if slope > 0:
    print(f"  → For hvert år øker ratingen med ~{slope:.4f} poeng")
else:
    print(f"  → For hvert år synker ratingen med ~{abs(slope):.4f} poeng")
print(f"  R² (forklaringskraft): {r_squared:.4f}")
print(f"  → Modellen forklarer {r_squared*100:.1f}% av variasjonen")

print("\n" + "=" * 70)
print("GJENNOMSNITTLIG RATING PER TIÅR:")
print("=" * 70)
for tiår, row in tiår_stats.iterrows():
    print(f"{tiår}-årene: {row[('IMDb_rating', 'mean')]:.2f} (basert på {int(row[('IMDb_rating', 'count')])} filmer)")

# Finn beste og verste tiår
beste_tiår = df.groupby('Tiår')['IMDb_rating'].mean().idxmax()
verste_tiår = df.groupby('Tiår')['IMDb_rating'].mean().idxmin()
print(f"\nBeste tiår: {beste_tiår}-årene ({df.groupby('Tiår')['IMDb_rating'].mean().max():.2f})")
print(f"Svakeste tiår: {verste_tiår}-årene ({df.groupby('Tiår')['IMDb_rating'].mean().min():.2f})")

# Visualisering
plt.figure(figsize=(12, 6))

# Scatterplot med trendlinje
plt.subplot(1, 2, 1)
plt.scatter(df['År'], df['IMDb_rating'], alpha=0.6, s=100, color='steelblue')
plt.plot(df['År'], y_pred, 'r--', linewidth=2, label=f'Trendlinje (R²={r_squared:.3f})')
plt.xlabel('År', fontsize=12)
plt.ylabel('IMDb Rating', fontsize=12)
plt.title('Filmår vs IMDb-rating', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.legend()

# Gjennomsnitt per tiår
plt.subplot(1, 2, 2)
tiår_mean = df.groupby('Tiår')['IMDb_rating'].mean()
colors = plt.cm.viridis(np.linspace(0.3, 0.9, len(tiår_mean)))
plt.bar(tiår_mean.index, tiår_mean.values, width=8, alpha=0.8, edgecolor='black', color=colors)
plt.xlabel('Tiår', fontsize=12)
plt.ylabel('Gjennomsnittlig IMDb Rating', fontsize=12)
plt.title('Gjennomsnittlig rating per tiår', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3, axis='y')
plt.ylim(8.5, 9.0)

plt.tight_layout()
plt.savefig('imdb_analyse.png', dpi=300, bbox_inches='tight')
print("\n" + "=" * 70)
print("Graf lagret som 'imdb_analyse.png'")
print("=" * 70)
plt.show()
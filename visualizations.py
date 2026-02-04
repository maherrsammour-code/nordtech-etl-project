# visualizations.py
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

print("=== SKAPAR VISUALISERINGAR ===")

# 1. Ladda data från databasen
conn = sqlite3.connect('nordtech.db')
df = pd.read_sql_query("SELECT * FROM orders", conn)
conn.close()

# 2. Skapa bilder
print("1. Skapar försäljning per kategori...")
plt.figure(figsize=(10, 6))
if 'kategori' in df.columns:
    df['kategori'].value_counts().plot(kind='bar')
    plt.title('Försäljning per kategori')
    plt.tight_layout()
    plt.savefig('försäljning_per_kategori.png')
    print("   ✅ Sparat: försäljning_per_kategori.png")

print("2. Skapar totalpris distribution...")
plt.figure(figsize=(10, 6))
if 'total_pris' in df.columns:
    df['total_pris'].plot(kind='hist', bins=20)
    plt.title('Distribution av ordervärden')
    plt.xlabel('Totalt pris (SEK)')
    plt.tight_layout()
    plt.savefig('ordervärde_distribution.png')
    print("   ✅ Sparat: ordervärde_distribution.png")

# 3. Sentiment om det finns
if 'sentiment' in df.columns:
    print("3. Skapar sentiment-fördelning...")
    plt.figure(figsize=(8, 8))
    df['sentiment'].value_counts().plot(kind='pie', autopct='%1.1f%%')
    plt.title('Kundsentiment-fördelning')
    plt.ylabel('')  # Ta bort y-label på pie chart
    plt.tight_layout()
    plt.savefig('sentiment_fördelning.png')
    print("   ✅ Sparat: sentiment_fördelning.png")

print("\n🎉 ALLA VISUALISERINGAR SKAPADE!")
print("Du har nu bilder för din presentation!")

print("=== ENKEL ETL TEST ===")

import pandas as pd
import sqlite3
import os

# Skapa mappar
os.makedirs('data/databases', exist_ok=True)

# Testa att ladda data
print("1. Laddar huvuddata...")
df1 = pd.read_csv('data/raw/nordtech_data.csv', encoding='utf-8')
print(f"   ✅ {len(df1)} rader laddade")

print("2. Laddar valideringsdata...")
df2 = pd.read_csv('data/raw/nordtech_validation.csv', encoding='utf-8')
print(f"   ✅ {len(df2)} rader laddade")

print("3. Sparar till databas...")
conn = sqlite3.connect('data/databases/nordtech_database.db')

# Huvuddata (replace)
df1.to_sql('orders', conn, if_exists='replace', index=False)
print(f"   ✅ Huvuddata sparad: {len(df1)} rader")

# Valideringsdata (append)
df2.to_sql('orders', conn, if_exists='append', index=False)
print(f"   ✅ Valideringsdata tillagd: {len(df2)} rader")

conn.close()

print("\\n✅ DATABAS SKAPAD!")
print(f"   Totalt: {len(df1) + len(df2)} rader")
print(f"   Fil: data/databases/nordtech_database.db")

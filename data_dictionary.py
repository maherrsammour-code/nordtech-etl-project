# data_dictionary.py
import pandas as pd
import sqlite3

conn = sqlite3.connect('nordtech.db')
df = pd.read_sql_query("SELECT * FROM orders LIMIT 0", conn)  # Bara kolumnerna
conn.close()

print("=== DATA DICTIONARY ===")
print(f"Tabell: orders")
print(f"Antal kolumner: {len(df.columns)}")
print("-" * 50)

for col in df.columns:
    print(f"\nKolumn: {col}")
    print(f"  Datatyp: {df[col].dtype}")
    # Lägg till beskrivning baserat på kolumnnamn
    if 'pris' in col.lower():
        print(f"  Beskrivning: Pris i SEK")
    elif 'datum' in col.lower() or 'date' in col.lower():
        print(f"  Beskrivning: Datum för händelse")
    elif 'kategori' in col.lower():
        print(f"  Beskrivning: Produktkategori")
    elif 'antal' in col.lower():
        print(f"  Beskrivning: Antal enheter")
    else:
        print(f"  Beskrivning: [Lägg till beskrivning här]")

print("\n=== TRANSFORMATIONER APPLICERADE ===")
print("1. Dubbletter borttagna")
print("2. Numeriska kolumner konverterade till tal")
print("3. Totalpris beräknat (pris × antal)")
print("4. Datum-kolumner konverterade till datetime")
print("5. Sentimentanalys på textkolumner")

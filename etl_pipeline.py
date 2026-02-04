import pandas as pd
import sqlite3

print("=== HUVUD-ETL PIPELINE ===")
print("1. Laddar källdata...")

try:
    # Ladda huvuddata
    df = pd.read_csv("nordtech_data.csv", encoding="utf-8")
    print(f"   ✅ Laddat {len(df)} rader från nordtech_data.csv")
    
    # Gör ren data
    initial_rows = len(df)
    df_clean = df.drop_duplicates()
    removed = initial_rows - len(df_clean)
    print(f"   ✅ Rensade bort {removed} dubbletter")
    
    # Konvertera datatyper
    if "pris_per_enhet" in df_clean.columns:
        df_clean["pris_per_enhet"] = pd.to_numeric(df_clean["pris_per_enhet"], errors="coerce")
    if "antal" in df_clean.columns:
        df_clean["antal"] = pd.to_numeric(df_clean["antal"], errors="coerce")
    if "pris_per_enhet" in df_clean.columns and "antal" in df_clean.columns:
        df_clean["total_pris"] = df_clean["pris_per_enhet"] * df_clean["antal"]
    
    # Spara till huvuddatabas
    conn = sqlite3.connect("nordtech_database.db")
    df_clean.to_sql("orders", conn, if_exists="replace", index=False)
    conn.close()
    
    print(f"   ✅ Sparat till nordtech_database.db")
    print(f"   ✅ Tabell: orders med {len(df_clean)} rader")
    
    # Visa KPI:er
    print(f"\n2. KPI:ER:")
    print(f"   - Orderrader: {len(df_clean)} st")
    if "order_id" in df_clean.columns:
        print(f"   - Unika ordrar: {df_clean['order_id'].nunique()} st")
    
    print("\n✅ HUVUD-ETL KLAR!")
    
except Exception as e:
    print(f"❌ Fel: {e}")

import pandas as pd
import sqlite3
import numpy as np

def load_data(filepath):
    """Ladda data från CSV fil"""
    print(f"[1] Laddar data från: {filepath}")
    df = pd.read_csv(filepath, encoding='utf-8')
    print(f"    ✅ Laddat {len(df)} rader")
    return df

def clean_duplicates(df):
    """Ta bort dubbletter"""
    print("[2] Rensar dubbletter...")
    initial_rows = len(df)
    df_clean = df.drop_duplicates()
    removed = initial_rows - len(df_clean)
    print(f"    ✅ Rensade bort {removed} dubbletter")
    return df_clean

def convert_data_types(df):
    """Konvertera datatyper"""
    print("[3] Konverterar datatyper...")
    
    if 'pris_per_enhet' in df.columns:
        df['pris_per_enhet'] = pd.to_numeric(df['pris_per_enhet'], errors='coerce')
        print("    ✅ Konverterat pris_per_enhet")
    
    if 'antal' in df.columns:
        df['antal'] = pd.to_numeric(df['antal'], errors='coerce')
        print("    ✅ Konverterat antal")
    
    # Datum
    date_cols = ['orderdatum', 'leveransdatum', 'recensionsdatum']
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
            print(f"    ✅ Konverterat {col}")
    
    return df

def calculate_total_price(df):
    """Beräkna totalpris"""
    print("[4] Beräknar totalpris...")
    if 'pris_per_enhet' in df.columns and 'antal' in df.columns:
        df['total_pris'] = df['pris_per_enhet'] * df['antal']
        print("    ✅ Beräknat total_pris")
    return df

def save_to_database(df, db_path, table_name, mode='replace'):
    """Spara dataframe till SQLite databas"""
    print(f"[5] Sparar till databas ({mode})...")
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists=mode, index=False)
    conn.close()
    print(f"    ✅ Sparat {len(df)} rader till {table_name}")
    return True

def main_pipeline(input_csv, output_db, mode='replace'):
    """HUVUDFUNKTION: Kör hela ETL-pipelinen"""
    print(f"\n{'='*50}")
    print(f"KÖR ETL-PIPELINE ({mode.upper()})")
    print(f"{'='*50}")
    
    # 1. Ladda data
    df = load_data(input_csv)
    
    # 2. Rensa data
    df = clean_duplicates(df)
    df = convert_data_types(df)
    df = calculate_total_price(df)
    
    # 3. Spara till databas
    save_to_database(df, output_db, 'orders', mode)
    
    # 4. Visa KPI:er
    print("\n[6] KPI:ER:")
    print(f"    - Orderrader: {len(df)} st")
    if 'order_id' in df.columns:
        print(f"    - Unika ordrar: {df['order_id'].nunique()} st")
    if 'produkt_sku' in df.columns:
        print(f"    - Unika produkter: {df['produkt_sku'].nunique()} st")
    
    print(f"\n✅ PIPELINE KLAR!")
    return df

if __name__ == "__main__":
    print("Testkörning...")
    main_pipeline('data/raw/nordtech_data.csv', 'test.db', 'replace')

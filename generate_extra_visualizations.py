"""
generate_extra_visualizations.py - FIXED VERSION
"""

import pandas as pd
import sqlite3
import numpy as np
import matplotlib.pyplot as plt
import os

print("=== GENERERAR EXTRA VISUALISERINGAR ===")

# 1. Skapa mapp om den inte finns
viz_dir = "outputs/visualizations"
os.makedirs(viz_dir, exist_ok=True)

# 2. Ladda data från databasen
print("Laddar data från databas...")
conn = sqlite3.connect('data/databases/nordtech_database_fixed.db')
df = pd.read_sql("SELECT * FROM orders", conn)
conn.close()

print(f"Data laddad: {len(df)} rader")

# 3. Visa vilka kolumner som finns
print(f"\nKolumner i databasen: {df.columns.tolist()}")

# 4. GRAF 1: Försäljning vs Kundnöjdhet
print("\n1. Skapar Graf 1: Försäljning vs Kundnöjdhet...")

if 'betyg' in df.columns and 'produktnamn' in df.columns:
    # Beräkna produktstatistik
    product_stats = df.groupby('produktnamn').agg({
        'total_pris': 'sum',
        'betyg': 'mean',
        'antal': 'sum'
    }).reset_index()
    
    # Topp 15 produkter
    top_products = product_stats.nlargest(15, 'total_pris')
    
    # Skapa grafen
    plt.figure(figsize=(14, 8))
    
    # Bubble sizes
    bubble_sizes = top_products['antal'] / top_products['antal'].max() * 1000
    
    scatter = plt.scatter(top_products['betyg'], 
                         top_products['total_pris'],
                         s=bubble_sizes,
                         alpha=0.6,
                         c=top_products['betyg'],
                         cmap='RdYlGn')
    
    # Lägg till produktnamn (korta versioner om för långa)
    for i, row in top_products.iterrows():
        # Korta ner långa produktnamn
        product_name = row['produktnamn']
        if len(product_name) > 20:
            product_name = product_name[:17] + "..."
            
        plt.annotate(product_name, 
                    (row['betyg'], row['total_pris']),
                    xytext=(5, 5), 
                    textcoords='offset points',
                    fontsize=9,
                    alpha=0.7)
    
    plt.title('Försäljning vs Kundnöjdhet: Topp 15 Produkter', fontsize=16, fontweight='bold')
    plt.xlabel('Genomsnittligt Betyg (1-5)', fontsize=12)
    plt.ylabel('Total Försäljning (SEK)', fontsize=12)
    plt.grid(True, alpha=0.3)
    
    # Colorbar
    plt.colorbar(scatter, label='Betyg')
    
    # Trendline
    z = np.polyfit(top_products['betyg'], top_products['total_pris'], 1)
    p = np.poly1d(z)
    plt.plot(top_products['betyg'], p(top_products['betyg']), 
             "r--", alpha=0.8, label=f'Trend: y={z[0]:.0f}x{z[1]:+.0f}')
    
    plt.legend()
    plt.tight_layout()
    
    # Spara
    output_path = os.path.join(viz_dir, 'försäljning_vs_kundnöjdhet_bubble.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"   ✅ Sparad: {output_path}")
    print(f"   📈 Korrelation: {top_products['betyg'].corr(top_products['total_pris']):.2f}")
else:
    missing = []
    if 'betyg' not in df.columns:
        missing.append("'betyg'")
    if 'produktnamn' not in df.columns:
        missing.append("'produktnamn'")
    print(f"   ⚠️  Kolumner saknas: {', '.join(missing)}")

# 5. GRAF 2: Kundsegmentering (RFM Analysis)
print("\n2. Skapar Graf 2: Kundsegmentering (RFM)...")

required_cols = ['kund_id', 'orderdatum']
if all(col in df.columns for col in required_cols):
    # Beräkna RFM
    snapshot_date = df['orderdatum'].max() + pd.Timedelta(days=1)
    
    rfm = df.groupby('kund_id').agg({
        'orderdatum': lambda x: (snapshot_date - x.max()).days,
        'order_id': 'nunique',
        'total_pris': 'sum'
    }).rename(columns={
        'orderdatum': 'recency',
        'order_id': 'frequency',
        'total_pris': 'monetary'
    })
    
    # RFM scores
    rfm['r_score'] = pd.qcut(rfm['recency'], 4, labels=[4, 3, 2, 1])
    rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method='first'), 4, labels=[1, 2, 3, 4])
    rfm['m_score'] = pd.qcut(rfm['monetary'], 4, labels=[1, 2, 3, 4])
    
    # Segmentering
    def segment_customer(row):
        if row['r_score'] >= 3 and row['f_score'] >= 3 and row['m_score'] >= 3:
            return 'Champions'
        elif row['r_score'] >= 3 and row['f_score'] >= 2:
            return 'Loyal Customers'
        elif row['r_score'] >= 3:
            return 'Potential Loyalists'
        elif row['r_score'] >= 2:
            return 'Customers Needing Attention'
        else:
            return 'At Risk'
    
    rfm['segment'] = rfm.apply(segment_customer, axis=1)
    
    # Skapa 4-delad graf
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    colors = ['#2ECC71', '#3498DB', '#F1C40F', '#E74C3C', '#95A5A6']
    
    # Subplot 1: Segment distribution
    segment_counts = rfm['segment'].value_counts()
    axes[0, 0].pie(segment_counts, labels=segment_counts.index, autopct='%1.1f%%', 
                   colors=colors, startangle=90)
    axes[0, 0].set_title('Kundsegment Fördelning')
    
    # Subplot 2: Average value per segment
    segment_value = rfm.groupby('segment')['monetary'].mean().sort_values()
    axes[0, 1].barh(segment_value.index, segment_value.values, 
                    color=colors[:len(segment_value)])
    axes[0, 1].set_title('Genomsnittligt Kundvärde per Segment')
    axes[0, 1].set_xlabel('Genomsnittlig försäljning (SEK)')
    
    # Subplot 3: Top RFM scores
    rfm['rfm_score'] = rfm['r_score'].astype(str) + rfm['f_score'].astype(str) + rfm['m_score'].astype(str)
    rfm_score_counts = rfm['rfm_score'].value_counts().head(10)
    axes[1, 0].bar(rfm_score_counts.index, rfm_score_counts.values)
    axes[1, 0].set_title('Top 10 RFM Scores')
    axes[1, 0].set_xlabel('RFM Score (R-F-M)')
    axes[1, 0].set_ylabel('Antal kunder')
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # Subplot 4: Recency vs Monetary
    scatter = axes[1, 1].scatter(rfm['recency'], rfm['monetary'], 
                                c=rfm['frequency'], 
                                cmap='viridis', 
                                alpha=0.6,
                                s=50)
    plt.colorbar(scatter, ax=axes[1, 1], label='Frequency (antal köp)')
    axes[1, 1].set_title('Recency vs Monetary Value')
    axes[1, 1].set_xlabel('Recency (dagar sedan senaste köp)')
    axes[1, 1].set_ylabel('Total spend (SEK)')
    axes[1, 1].invert_xaxis()
    
    fig.suptitle('Kundsegmentering - RFM Analys', fontsize=16, fontweight='bold')
    plt.tight_layout()
    
    # Spara
    output_path = os.path.join(viz_dir, 'kundsegmentering_rfm_analysis.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"   ✅ Sparad: {output_path}")
    
    # Visa statistik
    champion_revenue = rfm[rfm['segment'] == 'Champions']['monetary'].sum()
    total_revenue = rfm['monetary'].sum()
    champion_percent = (champion_revenue / total_revenue * 100) if total_revenue > 0 else 0
    
    print(f"   📊 Champions ({len(rfm[rfm['segment'] == 'Champions'])} kunder)")
    print(f"      står för {champion_percent:.1f}% av intäkterna")
    
else:
    missing = [col for col in required_cols if col not in df.columns]
    print(f"   ⚠️  Kolumner saknas: {missing}")

print("\n" + "="*50)
print("✅ VISUALISERINGAR GENERERADE!")
print("="*50)

# Visa alla bilder som skapats
print("\n📁 ALLA VISUALISERINGAR I MAPPEN:")
viz_files = [f for f in os.listdir(viz_dir) if f.endswith('.png')]
if viz_files:
    for file in sorted(viz_files):
        filepath = os.path.join(viz_dir, file)
        size_kb = os.path.getsize(filepath) / 1024
        print(f"  - {file} ({size_kb:.0f} KB)")
else:
    print("  Inga PNG-filer hittades!")

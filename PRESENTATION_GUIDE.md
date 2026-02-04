# Presentation Guide - Nordtech ETL Project

## Grafer att Visa (5-7 minuter)

### 1. ÖVERSIKT (1 min)
- Visa: `försäljning_per_månad_from_sql.png`
- Budskap: "Vi ser tydliga säsongsmönster med topp i november"

### 2. PRODUKTANALYS (2 min)  
- Visa: `top_10_produkter_from_sql.png`
- Visa: `försäljning_per_kategori_from_sql.png`
- Budskap: "Tillbehör är största kategori, dessa 10 produkter ger mest intäkt"

### 3. KUNDNÖJDHET (2 min) - NY GRAF!
- Visa: `försäljning_vs_kundnöjdhet_bubble.png`
- Budskap: "Högre betyg = högre försäljning. Fokus på kvalitet!"

### 4. KUNDANALYS (2 min) - NY GRAF!
- Visa: `kundsegmentering_rfm_analysis.png`
- Budskap: "3% av kunderna ger 30% av intäkterna. Fokusera på dessa!"

## Key Takeaways
1. Satsa på julmarknadsföring (nov-dec)
2. Förbättra produktkvalitet för högre betyg
3. Skapa VIP-program för "Champion"-kunder
4. Expamera inom Tillbehör-kategorin

## Filer att Visa
1. `notebooks/eda/eda_analysis.ipynb` - Datautforskning
2. `notebooks/kpi_visualization/feature_engineering_complete.ipynb` - Huvudanalys
3. `outputs/visualizations/` - Alla grafer
4. `docs/data_dictionary.csv` - Dokumentation

## Testa Innantill
- "Vår pipeline är robust - den klarade valideringsdata"
- "Vi använde append för att kombinera dataset"
- "Alla KPI:er kommer från SQL-databasen, inte CSV"

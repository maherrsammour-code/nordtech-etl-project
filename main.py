print("="*70)
print("NORDTECH ETL & ANALYSPROJEKT - KOMPLETT")
print("="*70)

print("\n🚀 KÖR ALLA PROCESSER...")

# 1. Kör ETL pipelines
print("\n1. Kör ETL pipelines...")
import sys
sys.path.insert(0, 'src')

try:
    from etl_functions import main_pipeline
except:
    import importlib.util
    spec = importlib.util.spec_from_file_location("etl_functions", "src/etl_functions.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    main_pipeline = module.main_pipeline

# Huvuddata
main_pipeline('data/raw/nordtech_data.csv', 'data/databases/nordtech_database_fixed.db', 'replace')

# Valideringsdata (append)
main_pipeline('data/raw/nordtech_validation.csv', 'data/databases/nordtech_database_fixed.db', 'append')

# 2. Kör valideringstester
print("\n2. Kör valideringstester...")
import etl_validation
etl_validation.run_validation_tests()

# 3. Generera extra visualiseringar
print("\n3. Genererar extra visualiseringar...")
import generate_extra_visualizations
print("   ✅ Extra grafer skapade!")

# 4. Visa sammanfattning
print("\n" + "="*70)
print("🎉 PROJEKTET ÄR 100% KLART!")
print("="*70)

print("\n📊 VISUALISERINGAR SKAPADE:")
import os
viz_files = os.listdir('outputs/visualizations')
for i, file in enumerate(sorted(viz_files), 1):
    if file.endswith('.png'):
        print(f"  {i:2d}. {file}")

print("\n📁 PROJEKTSTRUKTUR:")
print("  notebooks/eda/eda_analysis.ipynb              - EDA")
print("  notebooks/kpi_visualization/*.ipynb          - KPI analys")
print("  outputs/visualizations/*.png                 - Alla grafer")
print("  docs/data_dictionary.csv                     - Dokumentation")
print("  src/etl_functions.py                         - ETL kod")
print("  etl_validation.py                            - Validering")

print("\n🎯 NYA GRAFER FÖR PRESENTATION:")
print("  1. försäljning_vs_kundnöjdhet_bubble.png")
print("  2. kundsegmentering_rfm_analysis.png")

print("\n✅ REDO FÖR PRESENTATION!")
print("Öppna mappen 'outputs/visualizations' för att se alla grafer")

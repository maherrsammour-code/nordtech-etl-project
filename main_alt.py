import sys
import os

# Enklare import
try:
    # Importera direkt från filen
    import importlib.util
    spec = importlib.util.spec_from_file_location("etl_functions", "src/etl_functions.py")
    etl_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(etl_module)
    main_pipeline = etl_module.main_pipeline
    print("✅ Moduler laddade korrekt")
except Exception as e:
    print(f"❌ Fel vid import: {e}")
    print("\nFörsöker alternativ metod...")
    
    # Alternativ 2: Kör direkt
    exec(open("src/etl_functions.py", encoding="utf-8").read())
    from etl_functions import main_pipeline

print("=== NORDTECH ETL-PROJEKT ===")
print("1. Bearbetar HUVUDDATA...")
# ... resten av koden som tidigare ...

print("=== KÖR ETL-PIPELINE ===")

# Kör etl_functions.py som ett script
print("1. Kör huvud-ETL...")
exec(open("src/etl_functions.py", encoding="utf-8").read())

# Importera efter exec
from etl_functions import main_pipeline

# Kör pipelines
print("\n" + "="*50)
main_pipeline('data/raw/nordtech_data.csv', 'data/databases/nordtech_database.db', 'replace')

print("\n" + "="*50)
main_pipeline('data/raw/nordtech_validation.csv', 'data/databases/nordtech_database.db', 'append')

print("\n✅ ALLT KLART!")

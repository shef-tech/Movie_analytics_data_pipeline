import os

os.system("python scripts/ingest_data.py")
os.system("python scripts/transform_data.py")
os.system("python scripts/load_to_db.py")

print("Full pipeline executed successfully.")
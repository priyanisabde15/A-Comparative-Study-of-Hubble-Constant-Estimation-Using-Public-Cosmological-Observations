"""
01_data_collection.py

Purpose:
Collect and validate datasets required for
Method 1 and Method 2 of the Hubble Constant project.
"""
from pathlib import Path

# Get root folder of the project
PROJECT_ROOT = Path(__file__).resolve().parent.parent
print(PROJECT_ROOT)

# Data folders
DATA = PROJECT_ROOT / "data"

RAW_DATA = DATA / "raw"
PROCESSED_DATA = DATA / "processed"
METADATA = DATA / "metadata"

print("\nProject Directory:")
print(PROJECT_ROOT)

print("\nData Directory:")
print(DATA)

print("\nRaw Data Directory:")
print(RAW_DATA)

print("\nProcessed Data Directory:")
print(PROCESSED_DATA)

print("\nMetadata Directory:")
print(METADATA)


































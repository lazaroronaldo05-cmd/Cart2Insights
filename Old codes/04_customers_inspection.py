import pandas as pd
from pathlib import Path

# Locate project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load customers dataset
DATA_PATH = PROJECT_DIR / "Dataset" / "olist_customers_dataset.csv"

customers = pd.read_csv(DATA_PATH)

# Basic inspection
print("CUSTOMERS DATASET")
print("\nShape:", customers.shape)

print("\nFirst 5 rows:")
print(customers.head())

print("\nColumn data types:")
print(customers.dtypes)

print("\nMissing values:")
print(customers.isnull().sum())

print("\nDuplicate rows:")
print(customers.duplicated().sum())

print("\nDuplicate customer IDs:")
print(customers["customer_id"].duplicated().sum())

# Create cleaned data folder
CLEANED_DIR = PROJECT_DIR / "Data" / "Cleaned"
CLEANED_DIR.mkdir(parents=True, exist_ok=True)

# Save dataset
OUTPUT_PATH = CLEANED_DIR / "customers_cleaned.csv"

customers.to_csv(OUTPUT_PATH, index=False)

print("\nCustomers dataset saved successfully!")
print("Location:", OUTPUT_PATH)

print("\nUnique customer IDs:")
print(customers["customer_id"].nunique())

print("\nUnique actual customers:")
print(customers["customer_unique_id"].nunique())

print("\nRepeated actual customer IDs:")
print(customers["customer_unique_id"].duplicated().sum())
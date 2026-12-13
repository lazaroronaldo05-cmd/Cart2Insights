import pandas as pd
from pathlib import Path

# Locate project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load products dataset
DATA_PATH = PROJECT_DIR / "Dataset" / "olist_products_dataset.csv"

products = pd.read_csv(DATA_PATH)

# Basic inspection
print("PRODUCTS DATASET")

print("\nShape:")
print(products.shape)

print("\nData types:")  
print(products.dtypes)

print("\nMissing values:")
print(products.isnull().sum())

print("\nDuplicate rows:")
print(products.duplicated().sum())

print("\nDuplicate product IDs:")
print(products["product_id"].duplicated().sum())

# Products with missing category
missing_category = products[
    products["product_category_name"].isnull()
]

print("\nTotal products with missing category:")
print(len(missing_category))

# Check whether all four columns are missing together
print("\nMissing values in the same rows:")

columns_to_check = [
    "product_category_name",
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty"
]

print(
    products[columns_to_check]
    .isnull()
    .all(axis=1)
    .sum()
)

# Create a separate copy
products_cleaned = products.copy()

# Replace missing product categories
products_cleaned["product_category_name"] = (
    products_cleaned["product_category_name"].fillna("unknown")
)

# Create cleaned data folder
CLEANED_DIR = PROJECT_DIR / "Data" / "Cleaned"
CLEANED_DIR.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
OUTPUT_PATH = CLEANED_DIR / "products_cleaned.csv"

products_cleaned.to_csv(OUTPUT_PATH, index=False)

print("\nProducts dataset saved successfully!")

print("\nRemaining missing values:")
print(products_cleaned.isnull().sum())

print("\nFinal shape:", products_cleaned.shape)
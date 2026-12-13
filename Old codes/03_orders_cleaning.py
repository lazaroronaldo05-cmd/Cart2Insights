import pandas as pd
from pathlib import Path

# Project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_PATH = PROJECT_DIR / "Dataset" / "olist_orders_dataset.csv"

# Load original dataset
orders = pd.read_csv(DATA_PATH)

# Create a copy for cleaning
orders_cleaned = orders.copy()

# Convert timestamp columns to datetime
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders_cleaned[col] = pd.to_datetime(
        orders_cleaned[col],
        errors="coerce"
    )

# Check the result
print("Original shape:", orders.shape)
print("Cleaned shape:", orders_cleaned.shape)

# Check missing customer delivery dates by order status

print("\nMissing customer delivery dates by status:")

print(
    orders_cleaned.groupby("order_status")[
        "order_delivered_customer_date"
    ].apply(lambda x: x.isnull().sum())
)

# Create cleaned data folder if it doesn't exist
CLEANED_DIR = PROJECT_DIR / "Data" / "Cleaned"
CLEANED_DIR.mkdir(parents=True, exist_ok=True)

# Save prepared orders dataset
OUTPUT_PATH = CLEANED_DIR / "orders_cleaned.csv"

orders_cleaned.to_csv(OUTPUT_PATH, index=False)

print("\nPrepared dataset saved successfully!")
print("Location:", OUTPUT_PATH)
import pandas as pd
from pathlib import Path

# Project dataset folder
data_path = Path("Dataset")

# List all CSV files
files = list(data_path.glob("*.csv"))

print("TOTAL DATASETS:", len(files))

# Inspect each dataset
for file in files:
    print("\n" + "=" * 60)
    print("DATASET:", file.name)
    print("=" * 60)

    df = pd.read_csv(file)

    print("\nShape:", df.shape)
    print("\nFirst 5 rows:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

print("\nALL DATASETS INSPECTED SUCCESSFULLY!")

## MISSING VALUE ANALYSIS

print("\nDETAILED MISSING VALUE ANALYSIS")

for file in files:
    df = pd.read_csv(file)

    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if not missing.empty:
        print("\nDataset:", file.name)
        print(missing)


print("\nMISSING VALUES BY ORDER STATUS:")

orders = pd.read_csv("Dataset/olist_orders_dataset.csv")

for column in [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]:
    print("\n", column)
    print(
        orders[orders[column].isnull()]
        ["order_status"]
        .value_counts()
    )
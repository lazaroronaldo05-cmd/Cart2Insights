import pandas as pd
from pathlib import Path

# Project dataset folder
data_path = Path("Dataset")

# List all CSV files
files = list(data_path.glob("*.csv"))

## ORDERS DATASET ANALYSIS

orders = pd.read_csv("Dataset/olist_orders_dataset.csv")

print("\nORDER STATUS COUNTS:")
print(orders["order_status"].value_counts())

print("\nOrder status vs missing delivery dates:")

print(
    orders.groupby("order_status")[
        [
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date"
        ]
    ].apply(lambda group: group.isnull().sum())
)

delivered_missing = orders[
    (orders["order_status"] == "delivered") &
    (
        orders["order_approved_at"].isnull() |
        orders["order_delivered_carrier_date"].isnull() |
        orders["order_delivered_customer_date"].isnull()
    )
]

print("\nDelivered orders with missing timestamps:")
print(len(delivered_missing))

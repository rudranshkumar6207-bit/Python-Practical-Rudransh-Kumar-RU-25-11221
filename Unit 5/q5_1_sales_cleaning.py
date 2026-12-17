# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd


def main():
    data = {
        "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 102, 107],
        "Date": pd.date_range("2026-01-01", periods=15).tolist() + [pd.Timestamp("2026-01-02"), pd.Timestamp("2026-01-07")],
        "Region": ["North", "South", "East", "West", "North", np.nan, "East", "West", "North", "South", "East", "West", "North", "South", "East", "South", "East"],
        "Category": ["Electronics", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Electronics", "Clothing", "Clothing", "Home"],
        "Product": ["Phone", "Shirt", "Laptop", "Lamp", "Jacket", "Tablet", "Chair", "Jeans", "Earbuds", "Desk", "Shoes", "Monitor", "Sofa", "Camera", "Hat", "Shirt", "Chair"],
        "Units_Sold": [3, 5, 2, np.nan, 4, 3, 2, 6, 8, 1, 5, 2, np.nan, 3, 7, 5, 2],
        "Unit_Price": [20000, 1200, 55000, 1500, 2500, 18000, 3500, 1800, 2200, 8000, 2400, 12000, 15000, 30000, 600, 1200, 3500],
    }

    df = pd.DataFrame(data)
    print(f"Initial shape: {df.shape} | Duplicates: {df.duplicated().sum()}")

    df = df.drop_duplicates().copy()
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\n--- Cleaned Data (first 5 rows via iloc) ---")
    print(df.iloc[:5])

    print("\n--- High-Value Orders (loc: Total_Sales >= 40000) ---")
    print(df.loc[df["Total_Sales"] >= 40000, ["Order_ID", "Region", "Product", "Total_Sales"]])

    print("\n--- Sales Summary by Region ---")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

    print("\n--- Sales Summary by Category ---")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

    print("\n--- Statistical Description ---")
    print(df.describe())


if __name__ == "__main__":
    main()
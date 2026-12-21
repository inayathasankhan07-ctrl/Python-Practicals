# Name: ____________________
# Roll Number: ____________________
# Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05",
             "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09", "2026-01-10",
             "2026-01-11", "2026-01-12", "2026-01-13", "2026-01-14", "2026-01-15"],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Furniture", "Clothing", "Electronics", "Furniture",
                 "Clothing", "Electronics", "Furniture", "Clothing", "Electronics",
                 "Furniture", "Clothing", "Electronics", "Furniture", "Clothing"],
    "Product": ["Phone", "Chair", "Shirt", "Laptop", "Table", "Jeans", "Tablet",
                "Desk", "Jacket", "Headphones", "Sofa", "Shoes", "Camera", "Lamp", "T-shirt"],
    "Units_Sold": [2, 3, 5, np.nan, 2, 4, 1, 3, 2, 5, 1, 2, 3, 4, 2],
    "Unit_Price": [15000, 2500, 800, 55000, np.nan, 1200, 18000, 7000, 3000,
                   2000, 30000, 2500, 22000, 1500, 900]
}

df = pd.DataFrame(data)
# Add two duplicate rows intentionally, as required by the question.
df = pd.concat([df, df.iloc[[1, 4]]], ignore_index=True)

print("Original data including duplicates and missing values:")
print(df.to_string(index=False))

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Date"] = pd.to_datetime(df["Date"])

# Series arithmetic and aligned index calculation.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\nCleaned DataFrame:")
print(df.to_string(index=False))

print("\nUsing loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])

print("\nUsing iloc (first five records):")
print(df.iloc[:5])

print("\nGrouped summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nGrouped summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nDescriptive statistics:")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nCleaned data saved to cleaned_sales.csv")

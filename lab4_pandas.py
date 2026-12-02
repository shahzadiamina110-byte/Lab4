"""CSC350 Lab 4: Pandas hands-on
Name:
Roll number:

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# =====================================================================
# Task 1: Load and explore (2 marks)
# =====================================================================
print("\n=== Task 1 ===")
import numpy as np
import pandas as pd

print("Pandas version:", pd.__version__)

# =========================
# Task 1: Load and Explore
# =========================

print("\n=== Task 1 ===")

df = pd.read_csv("sales.csv")

# 1a
print("\nFirst 5 Rows:")
print(df.head())

# 1b
print("\nShape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 1c
print("\nDescription:")
print(df.describe().round(1))

# 1d
print("\nDifferent Products:")
print(df["product"].nunique())

# =====================================================================
# Task 2: Select, filter, sort (2.5 marks)
# =====================================================================
print("\n=== Task 2 ===")

print("\n=== Task 2 ===")
# 2a. Print only the product and qty columns, first 3 rows.
print("\nProduct and Quantity:")
print(df[["product", "qty"]].head(3))
# 2b. Print the city of the row with label 3 (use loc).
print("\nCity of Row 3:")
print(df.loc[3, "city"])
# 2c. Print all orders from Lahore.
print("\nOrders from Lahore:")
print(df[df["city"] == "Lahore"])

# 2d
print("\nElectronics Orders with Price Above 1000:")
print(df[(df["category"] == "Electronics") &
         (df["price"] > 1000)][["product", "city", "price"]])
# 2e. Print the 3 orders with the largest qty (product and qty only)
print("\nTop 3 Orders by Quantity:")
print(df.nlargest(3, "qty")[["product", "qty"]])
print("\nFile saved successfully as sales_clean.csv")



# =====================================================================
# Task 3: Analyse (3 marks)
# =====================================================================
print("\n=== Task 3 ===")
import pandas as pd
import numpy as np

df = pd.read_csv("sales.csv")

# Task 3a: Calculate revenue
df["revenue"] = df["qty"] * df["price"]

print("Total Revenue:")
print(df["revenue"].sum())

# Task 3b: Total revenue for each category
print("\nRevenue by Category:")
print(df.groupby("category")["revenue"].sum())

# Task 3c: Total revenue for each city
print("\nRevenue by City:")
print(df.groupby("city")["revenue"].sum()
      .sort_values(ascending=False))

# Task 3d: Top 3 products by total quantity sold
print("\nTop 3 Products:")
print(df.groupby("product")["qty"].sum().nlargest(3))

# Task 3e: Biggest order
biggest = df["revenue"].idxmax()

print("\nBiggest Order:")
print(df.loc[biggest, ["order_id", "product", "revenue"]])

# Task 3f: Add Big and Small size column
df["size"] = np.where(df["revenue"] >= 3000,
                      "Big", "Small")

print("\nBig and Small Orders:")
print(df["size"].value_counts().reindex(
    ["Big", "Small"], fill_value=0))


# =====================================================================
# Task 4: Clean messy data (2.5 marks)
# =====================================================================
print("\n=== Task 4 ===")
import pandas as pd

# Task 4a: Read messy CSV file
m = pd.read_csv("sales_messy.csv")

print("Missing Values:")
print(m.isnull().sum())

# Task 4b: Remove duplicate rows
m = m.drop_duplicates()

# Task 4c: Fix city names
m["city"] = m["city"].str.strip().str.title()

# Task 4d: Convert qty into numbers
m["qty"] = pd.to_numeric(m["qty"], errors="coerce")

# Task 4e: Fill missing prices with median
m["price"] = m["price"].fillna(m["price"].median())

# Task 4f: Drop rows with remaining missing values
m = m.dropna()

print("\nCleaned Data:")
print(m)

print("\nShape:")
print(m.shape)

# Task 4g: Save cleaned data
m.to_csv("sales_clean.csv", index=False)

print("\nFile saved successfully!")

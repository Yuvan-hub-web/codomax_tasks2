
# ==========================================
# SALES DATA ANALYSIS PROJECT
# STEP 4: BUSINESS DATA ANALYSIS
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load cleaned dataset
input_file = BASE_DIR / "output" / "cleaned_sales_data.csv"
output_dir = BASE_DIR / "output"

df = pd.read_csv(input_file)

# Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Calculate sales revenue
df["Sales"] = df["Quantity"] * df["Unit_Price"]

print("=" * 60)
print("           SALES DATA ANALYSIS SYSTEM")
print("=" * 60)

# ------------------------------------------
# 1. OVERALL SALES PERFORMANCE
# ------------------------------------------

total_revenue = np.sum(df["Sales"])
total_orders = df["Order_ID"].nunique()
total_quantity = np.sum(df["Quantity"])
average_sales = np.mean(df["Sales"])

print("\n1. OVERALL SALES PERFORMANCE")
print("-" * 40)

print(f"Total Revenue      : Rs. {total_revenue:,.2f}")
print(f"Total Orders       : {total_orders}")
print(f"Total Units Sold   : {total_quantity}")
print(f"Average Order Sale : Rs. {average_sales:,.2f}")

# ------------------------------------------
# 2. MONTHLY SALES ANALYSIS
# ------------------------------------------

df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)

monthly_sales = monthly_sales.sort_values("Month")

print("\n2. MONTHLY SALES ANALYSIS")
print("-" * 40)
print(monthly_sales.to_string(index=False))

# Highest sales month
best_month = monthly_sales.loc[
    monthly_sales["Sales"].idxmax()
]

print("\nBest Performing Month:")
print(best_month["Month"])
print(f"Revenue: Rs. {best_month['Sales']:,.2f}")

# ------------------------------------------
# 3. PRODUCT PERFORMANCE ANALYSIS
# ------------------------------------------

product_sales = (
    df.groupby("Product")
    .agg(
        Total_Revenue=("Sales", "sum"),
        Units_Sold=("Quantity", "sum"),
        Total_Orders=("Order_ID", "nunique")
    )
    .reset_index()
)

product_sales = product_sales.sort_values(
    "Total_Revenue", ascending=False
)

print("\n3. PRODUCT PERFORMANCE")
print("-" * 40)
print(product_sales.to_string(index=False))

print("\nTop Revenue Generating Product:")
print(product_sales.iloc[0]["Product"])

# ------------------------------------------
# 4. CITY-WISE SALES ANALYSIS
# ------------------------------------------

city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

print("\n4. CITY-WISE SALES")
print("-" * 40)
print(city_sales.to_string(index=False))

print("\nBest Performing City:")
print(city_sales.iloc[0]["City"])

# ------------------------------------------
# 5. CATEGORY-WISE SALES
# ------------------------------------------

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

print("\n5. CATEGORY-WISE SALES")
print("-" * 40)
print(category_sales.to_string(index=False))

# ------------------------------------------
# 6. SAVE ANALYSIS RESULTS
# ------------------------------------------

monthly_sales.to_csv(
    output_dir / "monthly_sales.csv", index=False
)

product_sales.to_csv(
    output_dir / "product_performance.csv", index=False
)

city_sales.to_csv(
    output_dir / "city_sales.csv", index=False
)

category_sales.to_csv(
    output_dir / "category_sales.csv", index=False
)


# ------------------------------------------
# 7. PROFESSIONAL DATA VISUALIZATION
# ------------------------------------------

print("\nGenerating sales charts...")

plt.style.use("ggplot")

# CHART 1: MONTHLY SALES TREND

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_sales["Month"],
    monthly_sales["Sales"],
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    output_dir / "monthly_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# CHART 2: PRODUCT PERFORMANCE

plt.figure(figsize=(10, 5))

plt.barh(
    product_sales["Product"],
    product_sales["Total_Revenue"]
)

plt.title("Product Revenue Analysis", fontsize=16)
plt.xlabel("Revenue (Rs.)")
plt.ylabel("Products")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(
    output_dir / "product_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# CHART 3: CITY-WISE SALES

plt.figure(figsize=(10, 5))

plt.bar(
    city_sales["City"],
    city_sales["Sales"]
)

plt.title("City-wise Revenue Analysis", fontsize=16)
plt.xlabel("City")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    output_dir / "city_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# CHART 4: CATEGORY-WISE SALES

plt.figure(figsize=(8, 5))

plt.pie(
    category_sales["Sales"],
    labels=category_sales["Category"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Revenue Distribution")
plt.tight_layout()

plt.savefig(
    output_dir / "category_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("All four charts generated successfully!")


# ------------------------------------------
# 8. DETAILED BUSINESS INSIGHTS
# ------------------------------------------

print("\n" + "=" * 60)
print("             BUSINESS INSIGHTS")
print("=" * 60)

# 1. Revenue Performance
print("\n1. REVENUE PERFORMANCE")

print(f"Total Revenue: Rs. {total_revenue:,.2f}")
print(f"Average Order Value: Rs. {average_sales:,.2f}")

# 2. Monthly Performance
print("\n2. MONTHLY PERFORMANCE")

print(f"Best Month: {best_month['Month']}")
print(f"Revenue: Rs. {best_month['Sales']:,.2f}")

# 3. Product Performance
print("\n3. PRODUCT INSIGHTS")

top_product = product_sales.iloc[0]

print(f"Top Product: {top_product['Product']}")
print(f"Product Revenue: Rs. {top_product['Total_Revenue']:,.2f}")
print(f"Units Sold: {top_product['Units_Sold']}")

# 4. City Performance
print("\n4. CITY PERFORMANCE")

top_city = city_sales.iloc[0]

print(f"Top City: {top_city['City']}")
print(f"City Revenue: Rs. {top_city['Sales']:,.2f}")

# 5. Category Performance
print("\n5. CATEGORY INSIGHTS")

top_category = category_sales.iloc[0]

print(f"Top Category: {top_category['Category']}")
print(f"Category Revenue: Rs. {top_category['Sales']:,.2f}")

# 6. Final Recommendation
print("\n6. BUSINESS RECOMMENDATIONS")

print("1. Focus on high-performing products.")
print("2. Study the sales decline in May.")
print("3. Strengthen sales in lower-performing cities.")
print("4. Improve customer and location data collection.")

print("\n" + "=" * 60)
print("       BUSINESS ANALYSIS COMPLETED!")
print("=" * 60)

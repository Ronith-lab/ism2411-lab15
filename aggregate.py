# Lab 15 - Aggregate & Chart - Capstone Warm-up
# Author: Ronith Pottigari
#
# Self-Assessment 1: Could someone state each chart's key finding in 10 seconds?
# The bar charts and the line chart can be read in 10 seconds because the titles
# say what is measured and the top region is highlighted. The histogram is harder:
# a few very large orders squeeze most of the bars to the left, so limiting the
# x-axis range or using a log scale would make typical order sizes easier to see.
#
# Self-Assessment 2: Findings as numbers with context (one per required chart):
# Q1: Region South drove $610,185.68 in revenue, 31.5% of the total.
# Q2: December was the peak month at $200,429.03, 25.9% above the monthly average of $159,227.95.
# Q3: The median order was $145.00 vs. a mean of $412.76, so the distribution is right-skewed.
#
# Self-Assessment 3: What felt difficult or unclear?
# The hardest part was the setup: installing matplotlib and seaborn and getting
# the files into the right folders. The grouping and charting steps made more
# sense once I could see the printed output next to each chart.

import matplotlib
matplotlib.use("Agg")  # save charts to files without opening windows
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# parse_dates turns order_date back into datetime (CSV files have no date type)
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("Loaded:", df.shape)

# ============================================================
# Exercise 1 - Q1: Which region generates the most revenue?
# ============================================================
print("\n--- Exercise 1 ---")
region_rev = (
    df.groupby("region")["revenue"].sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)
print(region_rev)

# Dark color for the top region, light for the rest, so the leader stands out.
colors = ["#1f4e79"] + ["#9dc3e6"] * (len(region_rev) - 1)
plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color=colors)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.close()

top_region = region_rev.iloc[0]
share = top_region["revenue"] / region_rev["revenue"].sum() * 100
print(f"Top region: {top_region['region']} with ${top_region['revenue']:,.2f} ({share:.1f}% of total)")
# Finding: Region South drove $610,185.68 in revenue, 31.5% of the total.

# ============================================================
# Exercise 2 - Q2: How does revenue change month to month?
# ============================================================
print("\n--- Exercise 2 ---")
df["month"] = df["order_date"].dt.month
# reindex makes sure all 12 months appear on the x-axis, even if one is empty
monthly = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)
print(monthly)

month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
avg_month = monthly.mean()
plt.figure(figsize=(9, 5))
plt.plot(monthly.index, monthly.values, marker="o", color="#1f4e79", label="Monthly revenue")
plt.axhline(avg_month, linestyle="--", color="gray", label="Monthly average")
plt.xticks(range(1, 13), month_names)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.close()

peak_month = monthly.idxmax()
pct_above = (monthly.max() / avg_month - 1) * 100
print(f"Peak month: {month_names[peak_month - 1]} with ${monthly.max():,.2f}")
print(f"Monthly average: ${avg_month:,.2f}")
print(f"Peak is {pct_above:.1f}% above average")
# Finding: December was the peak month at $200,429.03, 25.9% above the monthly average of $159,227.95.

# ============================================================
# Exercise 3 - Q3: What does a typical order look like?
# ============================================================
print("\n--- Exercise 3 ---")
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#1f4e79", edgecolor="white")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")
# Finding: The median order was $145.00 but the mean was $412.76, so the
# distribution is right-skewed: a few very large orders pull the mean up, so the median is the better measure of a typical order.

# ============================================================
# Exercise 4 - Q4: Which product categories bring in the most revenue?
# ============================================================
print("\n--- Exercise 4 ---")
# Chart type: horizontal bar chart. Categories are names (not time), so bars
# are the right way to compare them, and horizontal bars keep long category
# names readable. Sorting largest to smallest makes the ranking obvious.
cat_rev = df.groupby("product_category")["revenue"].sum().sort_values()
print(cat_rev.sort_values(ascending=False))

plt.figure(figsize=(9, 5))
plt.barh(cat_rev.index, cat_rev.values, color="#2e75b6")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.close()
# Finding: Electronics brought in the most revenue at $627,982.77
# (32.4% of the total), so a manager should make sure that category
# stays in stock and gets priority in promotions.

# ============================================================
# Exercise 5 - Seaborn version of Q1
# ============================================================
print("\n--- Exercise 5 ---")
plt.figure(figsize=(8, 5))
sns.barplot(data=region_rev, x="region", y="revenue", color="#2e75b6")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region_seaborn.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved Seaborn version of Q1")
# Difference I observed: sns.barplot takes the DataFrame and column names
# directly (data=, x=, y=), so I didn't need to pull out each column myself,
# and its default style looks cleaner. Matplotlib needed more code but gave me
# exact control, like coloring the top region differently.

# ============================================================
# Exercise 6 - Multiple aggregations per region
# ============================================================
print("\n--- Exercise 6 ---")
summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
)
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print(summary.round(2))
print("Most orders:", summary["order_count"].idxmax())
print("Highest average order value:", summary["avg_order_value"].idxmax())
# Answer: South has the most orders (1,465), and North has the highest
# average order value ($459.07 per order).

# ============================================================
# Exercise 7 - Tidy-up
# ============================================================
# Each chart above has its own section comment block stating the business
# question it answers.
print("\nAll charts saved to charts/")

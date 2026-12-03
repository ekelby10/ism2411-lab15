import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
df = pd.read_csv("data/clean_sales.csv")
print(df[["order_id", "unit_price", "quantity_sold"]].head(10).to_string(index=False))
print("Rows with a price:", df["unit_price"].notna().sum(), "of", len(df))

print("-----Exercise 1-----")

# Q1: Revenue by region
# Business Question: Which region generates the most total revenue?

df = pd.read_csv("data/clean_sales.csv")

# DEBUGGING
print(df.head())
print(df["unit_price"].astype(str).head(20))
print(df.dtypes)

# Revenue calculation
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce")

df["revenue"] = df["unit_price"] * df["quantity_sold"]

print(df.head())

region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

by_region = (
    df.groupby("region")
    .agg({"revenue": "sum", "order_id": "count"})
    .reset_index()
)

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))

plt.bar(region_rev["region"], region_rev["revenue"], color="#006747")
bars = plt.gca().containers[0]
plt.bar_label(
    bars,
    labels=[f"${v:,.0f}" for v in region_rev["revenue"]],
    padding=3,
)
plt.gca().yaxis.set_major_formatter(lambda x, pos: f"${x:,.0f}")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

print(region_rev)

print("-----Exercise 2-----")

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce")
df["revenue"] = df["unit_price"] * df["quantity_sold"]

df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

print(monthly)

plt.figure(figsize=(10, 5))
plt.plot(
    monthly["month"],
    monthly["revenue"],
    marker="o",
    linewidth=2,
    color="#006747",
)

plt.gca().yaxis.set_major_formatter(lambda x, pos: f"${x:,.0f}")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

avg_month = monthly["revenue"].mean()
peak_pct = (monthly["revenue"].max() / avg_month - 1) * 100

print(f"Average month: ${avg_month:,.2f}")
print(f"Peak is {peak_pct:.1f}% above average")

print("-----Exercise 3-----")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="steelblue")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

plt.figure(figsize=(8, 5))
ax = sns.histplot(data=df, x="revenue", bins=20, color="#006747")

ax.bar_label(
    ax.containers[0],
    labels=[f"{int(v):,}" for v in ax.containers[0].datavalues],
    padding=2,
)

plt.gca().xaxis.set_major_formatter(lambda x, pos: f"${x:,.0f}")
plt.gca().yaxis.set_major_formatter(lambda y, pos: f"{y:,.0f}")

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print(f"Median order size: {df['revenue'].median():,.2f}")
print(f"Mean order size: {df['revenue'].mean():,.2f}")

print("-----Exercise 4-----")

avg = (
    df.groupby("product_category")["revenue"]
    .mean()
    .sort_values()
    .reset_index()
)

plt.figure(figsize=(9, 6))

bars = plt.barh(
    avg["product_category"],
    avg["revenue"],
    color="#006747",
)

plt.bar_label(
    bars,
    labels=[f"${v:,.2f}" for v in avg["revenue"]],
    padding=3,
)

plt.gca().xaxis.set_major_formatter(lambda x, pos: f"${x:,.0f}")
plt.xlim(0, avg["revenue"].max() * 1.15)

plt.title("Average Order Size by Product Category")
plt.xlabel("Average order size ($)")
plt.ylabel("Product category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

print(avg)

print("-----Exercise 6-----")

summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "count"),
    )
    .reset_index()
)

summary["avg_order_value"] = (
    summary["total_revenue"] / summary["order_count"]
).round(2)

print(summary.to_string())

# -----Exercise 7-----
# Done - comments added before each chart code
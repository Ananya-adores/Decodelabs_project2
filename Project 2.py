from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
df = pd.read_csv(Path(__file__).parent / "Dataset for Data Analytics - Sheet1.csv")
df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")
numbers = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]

# 2. Check data quality
print("Rows and columns:", df.shape)
print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())
df["CouponCode"] = df["CouponCode"].fillna("NO_COUPON")

# 3. Basic statistics (count, mean, median, quartiles, min, max)
print(df[numbers].describe().round(2))
print("Skew:\n", df[numbers].skew().round(2))

# 4. Outliers using IQR and Z-score
for col in numbers:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    iqr_count = ((df[col] < q1 - 1.5 * iqr) | (df[col] > q3 + 1.5 * iqr)).sum()

    z = (df[col] - df[col].mean()) / df[col].std()
    z_count = (z.abs() > 3).sum()

    print(col, "- IQR outliers:", iqr_count, "| Z-score outliers:", z_count)

# 5. Correlation
print(df[numbers].corr().round(2))

# 6. Category analysis
for col in ["Product", "PaymentMethod", "OrderStatus", "CouponCode", "ReferralSource"]:
    print(df.groupby(col)["TotalPrice"].agg(["count", "sum", "mean"]).round(2))

# 7. Monthly trend
monthly = df.groupby(df["Date"].dt.to_period("M"))["TotalPrice"].sum()
print(monthly)

# 8. Charts
# Histograms
bins = {
    "Quantity": [0.5, 1.5, 2.5, 3.5, 4.5, 5.5],
    "UnitPrice": range(0, 701, 100),
    "ItemsInCart": [x + 0.5 for x in range(11)],
    "TotalPrice": range(0, 3501, 500),
}

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

for ax, col in zip(axes.flat, numbers):
    counts, edges, bars = ax.hist(df[col], bins=bins[col], edgecolor="white")
    ax.bar_label(bars)
    ax.set_title("Distribution of " + col)
    ax.set_xlabel(col)
    ax.set_ylabel("Number of orders")
    ax.margins(y=0.1)

    if col in ["Quantity", "ItemsInCart"]:
        ax.set_xticks(range(1, int(df[col].max()) + 1))
    else:
        ax.set_xticks(edges)

plt.tight_layout()
plt.show()

# Boxplots
df[numbers].plot(kind="box", subplots=True, figsize=(12, 5))
plt.tight_layout()
plt.show()

# Monthly trend
monthly.plot(title="Monthly order value", figsize=(12, 5), marker="o")
plt.xlabel("Month")
plt.ylabel("Order value")
plt.grid(True)
plt.tight_layout()
plt.show()

# Order value by product
product = df.groupby("Product")["TotalPrice"].sum().sort_values()
ax = product.plot(kind="barh", title="Order value by product", figsize=(10, 5))
ax.bar_label(ax.containers[0], fmt="%.0f")
ax.margins(x=0.1)
plt.xlabel("Order value")
plt.tight_layout()
plt.show()

# 9. Key observations
lost = df["OrderStatus"].isin(["Cancelled", "Returned"]).mean()
print("Median order value:", df["TotalPrice"].median())
print("Cancelled or returned orders:", round(lost * 100, 1), "%")
print("Top product:", product.idxmax())
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset from Task 1
df = pd.read_csv("cleaned_sales_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("=== DESCRIPTIVE STATISTICS ===")
print(df[["Age", "Quantity", "Unit_Price", "Total_Sales"]].describe().round(2))

print("\n=== CATEGORY SUMMARY ===")
print(df.groupby("Category")["Total_Sales"].agg(["count", "sum", "mean"]).round(2))

print("\n=== TOP 5 CITIES BY REVENUE ===")
print(df.groupby("City")["Total_Sales"].sum().sort_values(ascending=False).head(5).round(2))

# Set clean visual style
sns.set_theme(style="whitegrid")

# 1. Histogram: Total Sales Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Total_Sales"], bins=30, kde=True, color="steelblue")
plt.title("Distribution of Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("chart1_sales_distribution.png")
plt.close()

# 2. Bar Chart: Total Revenue by Product Category
plt.figure(figsize=(8, 5))
cat_sales = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)
sns.barplot(x=cat_sales.index, y=cat_sales.values, palette="viridis")
plt.title("Total Revenue by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("chart2_revenue_by_category.png")
plt.close()

# 3. Line Chart: Monthly Sales Trend
plt.figure(figsize=(10, 5))
monthly = df.groupby(df["Order_Date"].dt.to_period("M"))["Total_Sales"].sum()
monthly.index = monthly.index.astype(str)
plt.plot(monthly.index, monthly.values, marker="o", color="darkorange", linewidth=2)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("chart3_monthly_sales_trend.png")
plt.close()

# 4. Scatter Plot: Quantity vs Total Sales
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Quantity", y="Total_Sales", hue="Category", alpha=0.7)
plt.title("Quantity vs Total Sales by Category")
plt.xlabel("Quantity")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("chart4_quantity_vs_sales.png")
plt.close()

# 5. Correlation Heatmap
plt.figure(figsize=(7, 5))
corr = df[["Age", "Quantity", "Unit_Price", "Total_Sales"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap of Numerical Features")
plt.tight_layout()
plt.savefig("chart5_correlation_heatmap.png")
plt.close()

print("\nDone! All 5 chart images have been saved in your Downloads folder.")
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# Show first rows
print("Data Preview:")
print(df.head())

# ================================
# Sales by Category
# ================================
category_sales = df.groupby("Category")["Sales"].sum()

print("\nSales by Category:")
print(category_sales)

category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

# Save chart
plt.savefig("charts/sales.png")

plt.show()


# ================================
# Profit by Region
# ================================
region_profit = df.groupby("Region")["Profit"].sum()

print("\nProfit by Region:")
print(region_profit)

region_profit.plot(kind="bar")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")

# Save chart
plt.savefig("charts/profit_by_region.png")

plt.show()
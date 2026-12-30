from math import ceil
import matplotlib.pyplot as plt
import pandas as pd

# Read sample data
# Read and validate CSV data

df = pd.read_csv("sample_data.csv")

required_columns = [
    "date",
    "food_item",
    "prepared_qty",
    "sold_qty",
    "leftover_qty",
    "unit"
]

# Check required columns
missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# Check missing values
if df[required_columns].isnull().any().any():
    raise ValueError("CSV contains missing values!")

# Convert quantity columns to numeric
quantity_columns = [
    "prepared_qty",
    "sold_qty",
    "leftover_qty"
]

for col in quantity_columns:
    df[col] = pd.to_numeric(df[col], errors="raise")

# Check negative quantities
if (df[quantity_columns] < 0).any().any():
    raise ValueError("Negative quantities are not allowed!")

# Check sales cannot exceed preparation
if (df["sold_qty"] > df["prepared_qty"]).any():
    raise ValueError("Sold quantity cannot exceed prepared quantity!")

# Check leftover calculation
if not (
    df["leftover_qty"] ==
    df["prepared_qty"] - df["sold_qty"]
).all():
    raise ValueError("Incorrect leftover quantities!")

print("CSV validation successful!")

# Calculate leftover quantity
df["leftover_qty"] = (
    df["prepared_qty"] - df["sold_qty"]
)

# Calculate waste percentage
df["waste_percentage"] = (
    df["leftover_qty"] / df["prepared_qty"]
) * 100

print("\n========== CANTEENWISE ==========")

print("\nFood Waste Report\n")

# Display food-wise report
report = df.groupby("food_item").agg(
    total_prepared=("prepared_qty", "sum"),
    total_sold=("sold_qty", "sum"),
    total_leftover=("leftover_qty", "sum")
)

report["waste_percentage"] = (
    report["total_leftover"] /
    report["total_prepared"]
) * 100

print(report.round(2))

# Overall statistics
total_prepared = df["prepared_qty"].sum()
total_sold = df["sold_qty"].sum()
total_leftover = df["leftover_qty"].sum()

print("\n========== SUMMARY ==========")
print("Total Prepared:", total_prepared)
print("Total Sold:", total_sold)
print("Total Leftover:", total_leftover)

waste = (total_leftover / total_prepared) * 100

print("Overall Waste Percentage:", round(waste, 2), "%")
# Food waste visualization

report[["total_prepared", "total_sold", "total_leftover"]].plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Canteen Food Analysis")
plt.xlabel("Food Items")
plt.ylabel("Quantity (Plates)")
plt.xticks(rotation=0)
plt.legend()
plt.tight_layout()

plt.savefig("food_analysis.png")

plt.show()

# =====================================
# FOOD PREPARATION RECOMMENDATIONS
# =====================================

print("\n========== PREPARATION RECOMMENDATIONS ==========")

SAFETY_BUFFER = 0.10  # 10% extra food

for food, row in report.iterrows():
    food_records = df[df["food_item"] == food]

    average_sales = (
        row["total_sold"] / len(food_records)
    )

    recommended_qty = ceil(
        average_sales * (1 + SAFETY_BUFFER)
    )

    print(f"{food}:")
    print(f"  Average Sales: {average_sales:.2f} plates")
    print(f"  Recommended Preparation: {recommended_qty} plates")
# =====================================
# HIGH WASTE FOOD DETECTION
# =====================================

print("\n========== HIGH WASTE FOOD ALERT ==========")

WASTE_LIMIT = 12

for food, row in report.iterrows():

    waste_percentage = row["waste_percentage"]

    if waste_percentage > WASTE_LIMIT:
        print(
            f"WARNING: {food} has high waste "
            f"({waste_percentage:.2f}%)"
        )
    else:
        print(
            f"OK: {food} waste is under control "
            f"({waste_percentage:.2f}%)"
        )
    # =====================================
# EXPORT FOOD WASTE REPORT
# =====================================

report.to_csv("canteen_report.csv")

print("\nReport exported successfully!")
print("File created: canteen_report.csv")
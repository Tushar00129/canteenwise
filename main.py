
import matplotlib.pyplot as plt
import pandas as pd

# Read sample data
df = pd.read_csv("sample_data.csv")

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

print("\n====== PREPARATION RECOMMENDATIONS ======")

SAFETY_BUFFER = 0.10

for food, row in report.iterrows():

    average_sales = row["total_sold"] / len(
        df[df["food_item"] == food]
    )

    recommended_qty = round(
        average_sales * (1 + SAFETY_BUFFER)
    )

    print("\nFood Item:", food)
    print("Average Daily Sales:", round(average_sales, 2))
    print("Recommended Preparation:", recommended_qty, "plates")


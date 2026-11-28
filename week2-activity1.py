import matplotlib.pyplot as plt
import pandas as pd


VALUE_COLUMN = "Value ($)"
PROMISED_DAYS = {"Standard": 3, "Express": 2}

orders = pd.DataFrame(
    {
        "Order": ["O01", "O02", "O03", "O04", "O05", "O06", "O07", "O08"],
        "Method": [
            "Standard",
            "Express",
            "Standard",
            "Express",
            "Standard",
            "Express",
            "Standard",
            "Express",
        ],
        "Items": [1, 2, 3, 4, 2, 1, 4, 3],
        VALUE_COLUMN: [12, 23, 31, 38, None, 15, 42, 29],
        "Delivery days": [4, 1, 3, 2, 5, 2, 4, 1],
        "Rating": [
            "Fair",
            "Excellent",
            "Good",
            "Good",
            "Poor",
            "Good",
            "Fair",
            "Excellent",
        ],
        "Late?": ["Yes", "No", "No", "No", "Yes", "No", "Yes", "No"],
    }
)

print("Shop orders: inspect and clean")
print("First five rows:")
print(orders.head().to_string(index=False))
print("\nColumn types:")
print(orders.dtypes.to_string())
print("\nMissing values by column:")
print(orders.isna().sum().to_string())
print(
    "\nHandling the missing value: O05 has no recorded order value. "
    "Keep it as missing rather than guessing or imputing a value. "
    "Exclude it only from calculations that require order value."
)

known_values = orders[VALUE_COLUMN].dropna()
print("\nOrder value summary using the seven known values:")
print(f"Known values: {known_values.count()}")
print(f"Missing order values: {orders[VALUE_COLUMN].isna().sum()}")
print(f"Mean: ${known_values.mean():.2f}")
print(f"Median: ${known_values.median():.2f}")
print(f"Sample standard deviation: ${known_values.std(ddof=1):.2f}")
print("O05's order value remains unknown.")

print("\nShop orders: compare methods")
method_summary = (
    orders.groupby("Method")["Delivery days"]
    .agg(count="count", mean="mean", median="median", sample_std="std")
    .reindex(["Standard", "Express"])
)
print(method_summary.to_string(float_format=lambda value: f"{value:.2f}"))
print("\nMean delivery time compared with the promise:")
for method, mean_days in method_summary["mean"].items():
    print(
        f"{method}: {mean_days:.2f} actual days on average; "
        f"{PROMISED_DAYS[method]} days promised."
    )

valid_pairs = orders[["Items", VALUE_COLUMN]].dropna()
item_value_correlation = valid_pairs["Items"].corr(valid_pairs[VALUE_COLUMN])
print("\nShop orders: interpret a correlation")
print(f"Orders with both item count and order value: {len(valid_pairs)}")
print(f"Pearson correlation: {item_value_correlation:.3f}")
print(
    "A positive association means orders with more items tend to cost more, "
    "but different item prices can change the value for the same item count. "
    "This small observational dataset does not establish cause and effect."
)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

method_summary["mean"].plot(
    kind="bar",
    ax=axes[0],
    color=["steelblue", "darkorange"],
)
axes[0].set_title("Mean delivery time by method")
axes[0].set_xlabel("Delivery method")
axes[0].set_ylabel("Mean delivery time (days)")
axes[0].tick_params(axis="x", rotation=0)
axes[0].grid(axis="y", alpha=0.3)

axes[1].scatter(valid_pairs["Items"], valid_pairs[VALUE_COLUMN], color="teal")
axes[1].set_title("Items and order value")
axes[1].set_xlabel("Number of items")
axes[1].set_ylabel("Order value ($)")
axes[1].grid(alpha=0.3)

fig.tight_layout()
plt.show()

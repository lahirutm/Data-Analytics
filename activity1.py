import pandas as pd


sales = pd.DataFrame(
    {
        "Month": [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
        ],
        "Revenue (NZD)": [80_000, 85_000, 82_000, 95_000, 110_000, 130_000],
        "Products Sold": [400, 420, 410, 450, 500, 550],
    }
)

sales["Average Revenue per Product (NZD)"] = (
    sales["Revenue (NZD)"] / sales["Products Sold"]
)
sales["Revenue Change (NZD)"] = sales["Revenue (NZD)"].diff()
sales["Revenue Change (%)"] = sales["Revenue (NZD)"].pct_change() * 100

total_revenue = sales["Revenue (NZD)"].sum()
average_monthly_revenue = sales["Revenue (NZD)"].mean()
highest_revenue_month = sales.loc[sales["Revenue (NZD)"].idxmax(), "Month"]
lowest_revenue_month = sales.loc[sales["Revenue (NZD)"].idxmin(), "Month"]
total_products_sold = sales["Products Sold"].sum()
january_to_june_revenue_increase = (
    (sales.loc[5, "Revenue (NZD)"] - sales.loc[0, "Revenue (NZD)"])
    / sales.loc[0, "Revenue (NZD)"]
    * 100
)
february_to_march_change = sales.loc[2, "Revenue Change (NZD)"]
february_to_march_change_pct = sales.loc[2, "Revenue Change (%)"]
revenue_increased_every_month = sales["Revenue (NZD)"].is_monotonic_increasing
products_increased_january_to_june = (
    sales.loc[5, "Products Sold"] > sales.loc[0, "Products Sold"]
)
average_revenue_per_product_increased = (
    sales.loc[5, "Average Revenue per Product (NZD)"]
    > sales.loc[0, "Average Revenue per Product (NZD)"]
)

print(f"Total revenue (six months): NZD {total_revenue:,.2f}")
print(f"Average monthly revenue: NZD {average_monthly_revenue:,.2f}")
print(f"Highest revenue month: {highest_revenue_month}")
print(f"Lowest revenue month: {lowest_revenue_month}")
print(f"Total products sold: {total_products_sold:,}")
print("Average revenue per product by month:")
print(
    sales[["Month", "Average Revenue per Product (NZD)"]].to_string(
        index=False,
        formatters={
            "Average Revenue per Product (NZD)": lambda value: f"NZD {value:,.2f}"
        },
    )
)
print(f"January-to-June revenue increase: {january_to_june_revenue_increase:.2f}%")
print(f"Revenue increased every month: {revenue_increased_every_month}")
print(
    "Month with a revenue decline: "
    f"{sales.loc[sales['Revenue Change (NZD)'].idxmin(), 'Month']}"
)
print(
    "February-to-March revenue change: "
    f"NZD {february_to_march_change:,.2f} "
    f"({february_to_march_change_pct:.2f}%)"
)
print(
    "Products sold increased from January to June: "
    f"{products_increased_january_to_june}"
)
print(
    "Average revenue per product increased from January to June: "
    f"{average_revenue_per_product_increased}"
)

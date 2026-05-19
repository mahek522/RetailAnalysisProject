from retailAnalysis import merged_df
import matplotlib.pyplot as plt
import pandas as pd

merged_df["order_date"] = pd.to_datetime(
    merged_df["order_date"]
)

merged_df["Month"] = merged_df[
    "order_date"
].dt.to_period("M")

monthly_sales = merged_df.groupby(
    "Month"
)["Revenue"].sum()

plt.figure(figsize=(12,6))

monthly_sales.plot(marker='o')

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Revenue")

plt.savefig("../visuals/monthly_sales.png")

plt.show()
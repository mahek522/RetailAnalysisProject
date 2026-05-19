from retailAnalysis import merged_df
import matplotlib.pyplot as plt
import seaborn as sns
category_revenue = merged_df.groupby(
    "category"
)["Revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(10,6))

sns.barplot(
    x=category_revenue.index,
    y=category_revenue.values
)

plt.xticks(rotation=45)

plt.title("Category Revenue")

plt.savefig("../visuals/category_revenue.png")

plt.show()
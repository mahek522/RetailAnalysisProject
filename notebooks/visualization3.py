from retailAnalysis import merged_df
import matplotlib.pyplot as plt

payment_counts = merged_df[
    "payment_mode"
].value_counts()

plt.figure(figsize=(8,8))

plt.pie(
    payment_counts,
    labels=payment_counts.index,
    autopct='%1.1f%%'
)

plt.title("Payment Mode Distribution")

plt.savefig("../visuals/payment_distribution.png")

plt.show()
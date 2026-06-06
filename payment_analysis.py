import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("digital_wallet_transactions.csv")

# Display first 5 rows
print("First 5 Rows:\n")
print(df.head())

# Display columns
print("\nColumns in Dataset:\n")
print(df.columns)

# Count payment methods
payment_counts = df['payment_method'].value_counts()

# Display counts
print("\nPayment Method Counts:\n")
print(payment_counts)

# Graph style
sns.set_style("whitegrid")

# Create figure
plt.figure(figsize=(10, 6))

# Custom colors
colors = ['#4285F4', '#34A853', '#FBBC05', '#EA4335', '#9C27B0']

# Create bar chart
bars = plt.bar(
    payment_counts.index,
    payment_counts.values,
    color=colors[:len(payment_counts)]
)

# Titles and labels
plt.title(
    "Comparative Analysis of Payment Method Usage in Urban Society",
    fontsize=14,
    fontweight='bold'
)

plt.xlabel("Payment Method", fontsize=12)
plt.ylabel("Number of Transactions", fontsize=12)

# Add values on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f'{int(height)}',
        ha='center',
        va='bottom',
        fontsize=10
    )

# Grid
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Adjust layout
plt.tight_layout()

# Save graph
plt.savefig("payment_method_analysis.png", dpi=300)

# Show graph
plt.show()

print("\nGraph saved as payment_method_analysis.png")
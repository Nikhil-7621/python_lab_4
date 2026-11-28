import pandas as pd

# Input
n = int(input())

data = []

for _ in range(n):
    category, value = input().split()
    data.append([category, value])

# Create DataFrame
df = pd.DataFrame(data, columns=["Category", "Value"])

# Convert NA to NaN and numeric values
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

# Count missing values
missing_count = df["Value"].isna().sum()

# Fill missing values with category mean
df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

# Print number of filled values
print("Missing Values Filled:", missing_count)

# Category averages in alphabetical order
category_avg = df.groupby("Category")["Value"].mean().sort_index()

for category, avg in category_avg.items():
    print(f"{category}: {avg:.2f}")
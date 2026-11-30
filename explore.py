# Self-assessment
# 1. A boolean filter checks a rule for each row and keeps the rows where the
#    rule is true. For example, checking region == "South" keeps South orders.
# 2. df["revenue"] gives me a Series. Calling .mean() on it gives one number.
#    df[["revenue"]] gives me a one-column DataFrame. I would use that form
#    when I need to pass a table with a named column to another function.
# 3. I would choose pandas because I can repeat the analysis on next month's
#    sales by running the same script. It applies the same filters and writes
#    the updated CSV in one run.

from pathlib import Path

import pandas as pd


# Exercise 1. Load and inspect the sales data.
data_folder = Path(__file__).resolve().parent / "data"
df = pd.read_csv(data_folder / "retail_sales.csv")
print("Exercise 1 - Sales data")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.dtypes)

# Exercise 2. Filter orders from the South.
south = df[df["region"] == "South"]
print("\nExercise 2 - South orders:", len(south))
print(south.head())

# Exercise 3. Show the five highest-revenue orders with their original indices.
top_five = df.sort_values("revenue", ascending=False).head(5)
print("\nExercise 3 - Top five orders by revenue")
print(top_five)

# Exercise 4. Apply both conditions to each order.
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("\nExercise 4 - South orders over $1,000:", len(big_south))
print(big_south.head())

# Exercise 5. Calculate the price per unit for each order.
df["per_unit"] = df["revenue"] / df["quantity"]
print("\nExercise 5 - Sales with price per unit")
print(df.head())
print("Mean price per unit:", df["per_unit"].mean())

# Exercise 6. List regions and count how often each appears.
print("\nExercise 6 - Unique regions")
print(df["region"].unique())
print("Orders by region:")
print(df["region"].value_counts())
# value_counts() skips missing regions, so show how many rows that leaves out.
print("Orders with a missing region:", df["region"].isna().sum())

# Exercise 7. Select three columns in a separate DataFrame.
selected = df[["region", "product", "revenue"]]
print("\nExercise 7 - Shape of the three-column table:", selected.shape)

# Exercise 8. Save the full DataFrame and check the header of the saved file.
output_file = data_folder / "explored.csv"
df.to_csv(output_file, index=False)
print("\nExercise 8 - Saved data/explored.csv")
with output_file.open(encoding="utf-8") as saved_file:
    print("CSV header:", saved_file.readline().strip())

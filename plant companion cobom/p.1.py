# -----------------------------------------------
# DataFrame Operations: Filtering, Slicing, Query
# -----------------------------------------------

import pandas as pd
import numpy as np

# Step 1: Create a sample dataset
np.random.seed(0)  # for reproducible random numbers

df = pd.DataFrame({
    'A': np.arange(10),  # 0 to 9
    'B': np.random.randn(10),  # random floats from normal distribution
    'C': np.random.choice(['X','Y','Z'], size=10),  # random categories
    'D': np.random.randint(0, 100, size=10)  # random integers 0-99
})

print("Original DataFrame:")
print(df)
print("\n------------------------------------\n")

# ------------------------------
# 1️⃣ Conditional filtering
# Example: Select rows where A>4 AND B>0
# ------------------------------
mask = (df['A'] > 4) & (df['B'] > 0)
filtered = df[mask]

print("Conditional filtering (A>4 AND B>0):")
print(filtered)
print("\n------------------------------------\n")

# ------------------------------
# 2️⃣ Slicing by index position
# Example: Select rows 2 to 4 and columns A, B, C
# ------------------------------
sliced = df.iloc[2:5, :3]  # rows 2,3,4 and columns 0,1,2
print("Slicing by index position (rows 2-4, columns A,B,C):")
print(sliced)
print("\n------------------------------------\n")

# ------------------------------
# 3️⃣ Using .query()
# Example: Select rows where C=='X' AND D<50
# ------------------------------
q = df.query("C == 'X' and D < 50")
print("Using .query() (C=='X' and D<50):")
print(q)
print("\n------------------------------------\n")

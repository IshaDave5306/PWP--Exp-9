# 1
import pandas as pd

# Create two Pandas Series
s1 = pd.Series([10, 20, 30, 40, 50])
s2 = pd.Series([2, 4, 6, 8, 10])

# Perform operations and put them in a DataFrame
df = pd.DataFrame({
    "Series1": s1,
    "Series2": s2,
    "Addition (s1+s2)": s1 + s2,
    "Subtraction (s1-s2)": s1 - s2,
    "Multiplication (s1*s2)": s1 * s2,
    "Division (s1/s2)": s1 / s2
})

print(df)

# 2
import pandas as pd

# Create a dictionary
data = {'a': 100, 'b': 200, 'c': 300, 'd': 400, 'e': 500}

# Convert dictionary to Pandas Series
s = pd.Series(data)

print("Dictionary:")
print(data)

print("\nConverted Pandas Series:")
print(s)

# 3
import pandas as pd
import numpy as np

# 1. Create a Series from a list
list_data = [10, 20, 30, 40, 50]
s1 = pd.Series(list_data)

# 2. Create a Series from a NumPy array
array_data = np.array([100, 200, 300, 400, 500])
s2 = pd.Series(array_data)

# 3. Create a Series from a dictionary
dict_data = {'a': 1000, 'b': 2000, 'c': 3000}
s3 = pd.Series(dict_data)

# Combine all into a DataFrame for clear view
df = pd.DataFrame({
    "From List": s1,
    "From NumPy Array": s2,
    "From Dictionary": s3
})

print(df)

# 4
import pandas as pd

# Create two Series
s1 = pd.Series([10, 20, 30, 40])
s2 = pd.Series([50, 60, 70, 80])

# Vertical stack (one below another)
vertical = pd.concat([s1, s2], axis=0).reset_index(drop=True)

# Horizontal stack (side by side)
horizontal = pd.concat([s1, s2], axis=1)

# Build DataFrame (only matching rows)
df = pd.DataFrame({
    "Series1": s1,
    "Series2": s2,
    "Vertical Stack": vertical[:len(s1)],  # only first part to keep clean
    "Horizontal_1": horizontal[0],
    "Horizontal_2": horizontal[1]
})

print(df)



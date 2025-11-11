#1
import pandas as pd
print(pd.__version__)
print("\n", "Ek_3_Isha_Dave_12")

#2
import pandas as pd
# Creating a Series
data = [1, 2, 3, 4, 5]
series = pd.Series(data)
print(series)
print("\n", "Ek_3_Isha_Dave_12")

#3
import pandas as pd

data = [1, 2, 3, 4, 5]
series = pd.Series(data)

# Arithmetic Operations
series2 = series + 10
print(series2)
# Filtering
filtered_series = series[series > 2]
print(filtered_series)
# Statistical Calculations
mean_value = series.mean()
print(mean_value)

#4
import pandas as pd
# Creating a DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
df = pd.DataFrame(data)
print(df)

#5
import pandas as pd
# Creating a DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
df = pd.DataFrame(data)

# Accessing Columns (# select one column)
print(df[['Name']])

#6
import pandas as pd
# Creating a DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
df = pd.DataFrame(data)

# Accessing Columns (# select one column)
df['Salary'] = [70000, 80000, 90000]
print(df)

#7
import pandas as pd

# Creating a DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
df = pd.DataFrame(data)

# Accessing Columns (# select one column)
df = df.drop('City', axis=1)
print(df)

#8
import pandas as pd
# Creating a DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
df = pd.DataFrame(data)

# Accessing Columns (# select one column)
print(df.loc[[0]])

#9
import pandas as pd
# Creating a DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
df = pd.DataFrame(data)

# Accessing Columns (# select one column)
print(df.loc[[0, 1]])

#10
import pandas as pd
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}
df = pd.DataFrame(data, index = ["day1", "day2", "day3"])
print(df)

#11
import pandas as pd
dat = pd.read_csv("data.csv")
print(dat)

#12
import pandas as pd
dat = pd.read_csv("data.csv")
print(dat.info())
# shows first and last five rows

Biodata = {'Name': ['John', 'Emily', 'Mike', 'Lisa'],
'Age': [28, 23, 35, 31],
'Gender': ['M', 'F', 'M', 'F']
}

print(dat[['Name']])
print(dat[['Name','Number']])
print(dat.loc[[1]])



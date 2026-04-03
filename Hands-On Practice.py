import pandas as pd
import numpy as np

# Step 1: Create / Download Simple Dataset (Student Marks)
data = {
    'Name': ['Rahul', 'Amit', 'Priya', 'Neha', 'Ravi', 'Kiran', 'Anjali'],
    'Maths': [78, 85, 90, 88, np.nan, 76, 95],
    'Science': [82, 79, 88, np.nan, 91, 73, 89],
    'English': [75, 80, 85, 87, 90, np.nan, 92]
}

df = pd.DataFrame(data)

# Step 2: Display First Few Rows
print("First 5 Rows of Dataset:")
print(df.head())

# Step 3: Check Basic Information
print("\nDataset Information:")
print(df.info())

print("\nNumber of Rows and Columns:")
print(df.shape)

# Step 4: Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 5: Handle Missing Values (Fill with Average)
df.fillna(df.mean(numeric_only=True), inplace=True)

print("\nDataset After Handling Missing Values:")
print(df)

# Step 6: Calculate Average, Maximum, Minimum
print("\nAverage Values:")
print(df.mean(numeric_only=True))

print("\nMaximum Values:")
print(df.max(numeric_only=True))

print("\nMinimum Values:")
print(df.min(numeric_only=True))
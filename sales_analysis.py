import pandas as pd

# Load Dataset
df = pd.read_csv("sales_data.csv")

# ---------------- Explore Data ----------------
print("Shape of Dataset:")
print(df.shape)

print("\nColumns in Dataset:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

# ---------------- Clean Data ----------------
print("\nMissing Values:")
print(df.isnull().sum())

# Handle Missing Values
df.fillna(method='ffill', inplace=True)

# Remove Duplicates
df.drop_duplicates(inplace=True)

print("\nCleaned Data:")
print(df.head())

# ---------------- Analyze Sales ----------------
# Calculate Revenue
df['Revenue'] = df['Price'] * df['Quantity']

# Total Revenue
total_revenue = df['Revenue'].sum()

# Best Product
best_product = df.groupby('Product')['Revenue'].sum().idxmax()

# ---------------- Create Report ----------------
print("\n-------- SALES REPORT --------")
print("Total Revenue:", total_revenue)
print("Best Selling Product:", best_product)
print("Highest Sale:", df['Revenue'].max())
print("Lowest Sale:", df['Revenue'].min())

print("\nInsights:")
print("1. Best product generated highest revenue.")
print("2. Clean data improves analysis.")
print("3. Revenue depends on price and quantity.")
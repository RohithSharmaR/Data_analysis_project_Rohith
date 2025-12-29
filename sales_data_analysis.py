import pandas as pd

df=pd.read_csv("sales_data.csv")
print(df.head())
#df.columns → Column names (features)
print(df.columns)
#df.shape → Number of rows and columns
print(df.shape)
#df.info() → Data types, non-null counts, memory usage
print(df.info())
#df.describe() → Statistical summary for numeric columns
print(df.describe())

# handling missing values
print(df.isnull().sum())
#Handle missing values
#Missing numeric values can be filled with mean
df['Total_Sales'] = pd.to_numeric(df['Total_Sales'], errors='coerce')
df['Total_Sales'] = df['Total_Sales'].fillna(df['Total_Sales'].mean())

# remove Duplicates 
df=df.drop_duplicates()

#Analyze the data 
#Total Revenue
total_revenue = df['Total_Sales'].sum()

#Best-Selling Product
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

#Average Sale Value
average_sale = df['Total_Sales'].mean()

#creating the report 
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Best-Selling Product: {best_product}")
print(f"Average Sale Value: ₹{average_sale:,.2f}")

# Test 1: Dataset loaded
assert df.shape[0] > 0, "Dataset is empty"

# Test 2: No missing values in Total_Sales
assert df['Total_Sales'].isnull().sum() == 0, "Missing values still present in Total_Sales"

# Test 3: No duplicate rows
assert df.duplicated().sum() == 0, "Duplicate rows still exist"

# Test 4: Total revenue is positive
assert total_revenue > 0, "Total revenue should be greater than zero"

# Test 5: Best-selling product exists
assert best_product in df['Product'].values, "Best-selling product not found in dataset"

print("✅ All tests passed successfully!")
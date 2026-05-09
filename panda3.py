# Import libraries
import pandas as pd
import numpy as np

# -----------------------------
# STEP 1: Create Sample Real-Life Datasets
# -----------------------------

# Orders dataset
orders = pd.DataFrame({
    'Order_ID': [101, 102, 103, 104, 105],
    'Customer_ID': [1, 2, 3, 2, 1],
    'Order_Date': ['2024-01-01', '2024-01-03', '2024-01-05', '2024-01-07', '2024-01-10'],
    'Amount': [500, 700, 300, 400, 650]
})

# Customers dataset
customers = pd.DataFrame({
    'Customer_ID': [1, 2, 3],
    'Customer_Name': ['Amit', 'Sneha', 'Rahul'],
    'City': ['Pune', 'Mumbai', 'Delhi']
})

# Convert Order_Date to datetime
orders['Order_Date'] = pd.to_datetime(orders['Order_Date'])

print("Orders Dataset:\n", orders)
print("\nCustomers Dataset:\n", customers)

# -----------------------------
# STEP 2: Combining Data
# -----------------------------

# 1. Merge (Join tables based on key)
merged_data = pd.merge(orders, customers, on='Customer_ID')
print("\nMerged Data:\n", merged_data)

# 2. Concatenation (Stack datasets)
new_orders = pd.DataFrame({
    'Order_ID': [106],
    'Customer_ID': [3],
    'Order_Date': ['2024-01-12'],
    'Amount': [800]
})

new_orders['Order_Date'] = pd.to_datetime(new_orders['Order_Date'])

concat_data = pd.concat([orders, new_orders], ignore_index=True)
print("\nConcatenated Data:\n", concat_data)

# 3. Join (Index-based join)
customers_indexed = customers.set_index('Customer_ID')
orders_indexed = orders.set_index('Customer_ID')

joined_data = orders_indexed.join(customers_indexed)
print("\nJoined Data:\n", joined_data)

# -----------------------------
# STEP 3: Time-Series Handling
# -----------------------------

# Set Order_Date as index
ts_data = merged_data.set_index('Order_Date')

print("\nTime-Series Data:\n", ts_data)

# 1. Resampling (Monthly sales)
monthly_sales = ts_data['Amount'].resample('ME').sum()
print("\nMonthly Sales:\n", monthly_sales)

# 2. Rolling window (Moving average)
rolling_avg = ts_data['Amount'].rolling(window=2).mean()
print("\nRolling Average (window=2):\n", rolling_avg)

# 3. Shift (Previous value comparison)
ts_data['Previous_Amount'] = ts_data['Amount'].shift(1)
print("\nShifted Data:\n", ts_data)

# 4. Time-based filtering
jan_data = ts_data['2024-01-01':'2024-01-07']
print("\nFiltered Data (Jan 1 to Jan 7):\n", jan_data)

# -----------------------------
# STEP 4: Advanced Manipulations
# -----------------------------

# GroupBy with aggregation
city_sales = merged_data.groupby('City')['Amount'].sum()
print("\nSales by City:\n", city_sales)

# Apply custom function
merged_data['Discounted_Amount'] = merged_data['Amount'].apply(lambda x: x * 0.9)
print("\nAfter Discount:\n", merged_data)

# Pivot Table
pivot = pd.pivot_table(merged_data, values='Amount', index='City', columns='Customer_Name', aggfunc='sum')
print("\nPivot Table:\n", pivot)

# Handling missing values
merged_data.loc[2, 'Amount'] = np.nan
print("\nWith Missing Value:\n", merged_data)

filled_data = merged_data.fillna(merged_data['Amount'].mean())
print("\nAfter Filling Missing Values:\n", filled_data)

# Sorting
sorted_data = merged_data.sort_values(by='Amount', ascending=False)
print("\nSorted Data:\n", sorted_data)

print("\n===== ADVANCED DATA MANIPULATION COMPLETED =====")

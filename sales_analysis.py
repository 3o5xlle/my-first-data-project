import pandas as pd
import numpy as np

np.random.seed(42)
n_rows = 1000

cities = ['Riyadh', 'Jeddah', 'Dammam', 'Hafar Al Batin', 'Makkah', 'Khobar']
categories = ['Electronics', 'Perfumes & Fashion', 'Home Appliances', 'Smart Devices']
products = {
    'Electronics': ['Wireless Earbuds', 'Power Bank', 'Smart Screen'],
    'Perfumes & Fashion': ['Oud Perfume', 'Classic Watch', 'Sunglasses'],
    'Home Appliances': ['Coffee Maker', 'Robot Vacuum', 'Air Purifier'],
    'Smart Devices': ['Sports Watch', 'Smart Band', 'Security Camera']
}

data = []
for i in range(1, n_rows + 1):
    cat = np.random.choice(categories)
    prod = np.random.choice(products[cat])
    city = np.random.choice(cities, p=[0.35, 0.25, 0.15, 0.10, 0.10, 0.05])
    qty = np.random.randint(1, 5)
    price = np.random.choice([150, 290, 450, 890, 1200, 2500])
    cost = price * np.random.uniform(0.55, 0.75)
    date = pd.to_datetime('2025-01-01') + pd.to_timedelta(np.random.randint(0, 365), unit='D')
    data.append([f"ORD-{1000+i}", date, city, cat, prod, qty, price, round(cost, 2)])

df = pd.DataFrame(data, columns=['Order_ID', 'Date', 'City', 'Category', 'Product', 'Quantity', 'Unit_Price', 'Unit_Cost'])

df['Total_Sales'] = df['Quantity'] * df['Unit_Price']
df['Total_Cost'] = df['Quantity'] * df['Unit_Cost']
df['Net_Profit'] = df['Total_Sales'] - df['Total_Cost']
df['Profit_Margin_%'] = round((df['Net_Profit'] / df['Total_Sales']) * 100, 1)
df['Month'] = df['Date'].dt.month_name()df['Order_Type'] = np.where(df['Total_Sales'] >= 2000, 'VIP Order', 'Regular Order')

df.to_excel('Saudi_Store_Sales_2025.xlsx', index=False)
print("Done! File created successfully.")
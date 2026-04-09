import pandas as pd

# =========================
# LOAD DATA
# =========================

transactions = pd.read_excel("QVI_transaction_data.xlsx")
customers = pd.read_csv("QVI_purchase_behaviour.csv")

# Show first rows
print(transactions.head())
print(customers.head())

# =========================
# DATA CHECKING
# =========================

print("\n--- TRANSACTIONS INFO ---")
print(transactions.info())

print("\n--- CUSTOMERS INFO ---")
print(customers.info())

print("\n--- MISSING VALUES ---")
print(transactions.isnull().sum())
print(customers.isnull().sum())

print("\n--- STATISTICS ---")
print(transactions.describe())

# =========================
# DATE FIX
# =========================

transactions['DATE'] = pd.to_datetime(transactions['DATE'], origin='1899-12-30', unit='D')

print("\n--- DATE FIXED ---")
print(transactions['DATE'].head())

# =========================
# FEATURE ENGINEERING
# =========================

# Extract pack size
transactions['PACK_SIZE'] = transactions['PROD_NAME'].str.extract(r'(\d+)').astype(float)

# Extract brand
transactions['BRAND'] = transactions['PROD_NAME'].str.split().str[0]

print("\n--- FEATURES CREATED ---")
print(transactions[['PROD_NAME', 'PACK_SIZE', 'BRAND']].head())

# =========================
# MERGE DATA (IMPORTANT 🔥)
# =========================

data = pd.merge(transactions, customers, on='LYLTY_CARD_NBR', how='left')

print("\n--- MERGED DATA ---")
print(data.head())

# =========================
# SALES ANALYSIS
# =========================

# Total sales
print("\nTotal Sales:", data['TOT_SALES'].sum())

# Sales by LIFESTAGE
sales_lifestage = data.groupby('LIFESTAGE')['TOT_SALES'].sum().sort_values(ascending=False)
print("\nSales by Lifestage:\n", sales_lifestage)

# Sales by PREMIUM_CUSTOMER
sales_premium = data.groupby('PREMIUM_CUSTOMER')['TOT_SALES'].sum()
print("\nSales by Premium Type:\n", sales_premium)
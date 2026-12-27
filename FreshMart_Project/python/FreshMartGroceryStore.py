
"""
FreshMart Grocery Store Management - Group Project (code skeleton)

Run from the folder that contains data/:
    python freshmart_project.py

Packages: pandas, matplotlib, scikit-learn
(csv and sqlite3 come with Python)

Business goal : clean the store's data, answer the owner's 5 questions
                and recommend 3 business decisions.

Method        : DETECT in SQL -> FIX in pandas -> VERIFY in SQL.

Write your code under each TODO. Everything else in this file is a comment.
"""

# TODO 1: Imports
# Standard library : csv, os, sqlite3
# Data             : pandas (as pd)
# Charts           : matplotlib with the "Agg" backend, matplotlib.pyplot (as plt)
# Machine learning : KMeans, LinearRegression, DecisionTreeClassifier,
#                    StandardScaler, train_test_split,
#                    accuracy_score, confusion_matrix,
#                    mean_absolute_error, r2_score
import csv
import os
import sqlite3
import shutil
import pandas as pd

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    mean_absolute_error,
    r2_score
)

# TODO 2: Setup
# Make the program run from the folder of this file.
# Create folders: clean, charts and output.
# Delete old freshmart_raw.db and freshmart.db files so every run starts fresh.

# Get the location of the current Python file
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Get the main project folder
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)

# Set working directory to the Python file's folder
os.chdir(SCRIPT_DIR)

# Create folders inside the main project folder
for folder in ["clean", "charts", "output"]:
    os.makedirs(os.path.join(PROJECT_DIR, folder), exist_ok=True)

# Delete old database files
for db in ["freshmart_raw.db", "freshmart.db"]:
    db_path = os.path.join(PROJECT_DIR, db)

    if os.path.exists(db_path):
        os.remove(db_path)

print("Project setup completed successfully!")

# ======================================================================
# DAY 1 - IT Foundation + Python
# ======================================================================

# %%
# ---- d1_files (IT Foundation) ----
# Owner's 5 questions:
# 1) How much revenue did the store generate?
# 2) Which products need restocking?
# 3) Which months and weekdays have the highest sales?
# 4) Who are the most valuable customers?
# 5) What do customers say about the store?

# TODO 3: Print the sorted list of files in the data folder.
# In class: copy data/ to a backup folder and make it read-only.
# Open sales.csv in Excel and inspect the records.
data_path = os.path.join(PROJECT_DIR, "data")

files = sorted(os.listdir(data_path))

print("Files in data folder:")

for file in files:
    print(file)
    
backup_path = os.path.join(SCRIPT_DIR, "data_backup")

if not os.path.exists(backup_path):

    shutil.copytree(data_path, backup_path)

    print("Backup created successfully!")

else:
    print("Backup already exists!")


# Step 4: Make backup files read-only

for file_name in os.listdir(backup_path):

    file_path = os.path.join(backup_path, file_name)

    if os.path.isfile(file_path):

        os.chmod(file_path, 0o444)

print("Backup files are read-only!")


# Step 5: Display completion message
print("TODO 3 completed successfully!")

# %%
# ---- d1_basics (Python) ----
# TODO 4:
# Declare store (str), price (int), quantity (int),
# is_member (bool), name (str).
# Calculate subtotal = price * quantity.
# Values: FreshMart, 120, 3, True, Ananya.
# Print one sentence using an f-string.
store = "FreshMart"
price = 120
quantity = 3
is_member = True
name = "Ananya"

subtotal = price * quantity

print(f"{name} purchased {quantity} items from {store}. Total amount: {subtotal}")

# %%
# ---- d1_decisions (if / for / while) ----
# TODO 5:
# For bill totals 180, 640 and 1350 print:
# Small bill (< 300)
# Medium bill (< 1000)
# Large bill (otherwise)
# Use if / elif / else.
print("\n=== Bill sizes ===")
for total in [180, 640, 1350]:
    if total < 300:
        print(total, "-> Small bill")
    elif total < 1000:
        print(total, "-> Medium bill")
    else:
        print(total, "-> Large bill")

# TODO 6:
# Declare stock = 40 and days = 0.
# With a while loop, reduce stock by 3 each day
# until stock reaches 5.
# Print the number of days required to reorder.
stock=40
days=0
while stock>5:
   stock=stock-3
   days=days+1
print("Days required to reorder:", days)

# %%
# ---- d1_collections (list, tuple, dict, set) ----
# TODO 7:
# Declare cart as a list of tuples:
# Rice 5kg: 350 x 2
# Milk 1L: 60 x 3
# Cooking Oil 1L: 150 x 1
#
# Declare prices as a dictionary.
# Declare categories as a set.
# Use list comprehension to find products priced above 100.
# Print the results.
cart=[("Rice 5kg", 350, 2), ("Milk 1L", 60, 3), ("Cooking Oil 1L", 150, 1)]
prices = {"Rice 5kg": 350, "Milk 1L": 60, "Cooking Oil 1L": 150}
categories = {"Grains", "Dairy", "Oils"}
expensive_products = [product for product, price in prices.items() if price > 100]
print("Products priced above 100:", expensive_products)

# %%
# ---- d1_function ----
# TODO 8:
# Write the function calculate_bill(cart, is_member=False).
# Calculate the total bill.
# Members receive a 10% discount.
# Return the rounded bill amount.
# Print the member and non-member bill totals.
def calculate_bill(cart, is_member=False): 
    total = 0
    for item_name, price, quantity in cart:
        total += price * quantity          # line total = price x quantity

    if is_member:
        total = total * 0.9                # members get 10% off

    return round(total)                    # rounded bill amount


# Sample cart: (item name, unit price, quantity)
cart = [
    ("Rice 5kg", 350, 2),
    ("Milk 1L", 60, 3),
    ("Cooking Oil 1L", 150, 1),
]

print("Non-member bill:", calculate_bill(cart))
print("Member bill:    ", calculate_bill(cart, is_member=True))

# %%
# ---- d1_csv (files, try/except) ----
# TODO 9:
# Try opening data/sales_2024.csv (which does not exist).
# Use try / except so the program does not crash.
# TODO 9: Try / Except

file_path = os.path.join(PROJECT_DIR, "data", "sales.csv")

try:
    with open(file_path, "r") as file:
        print("File opened successfully!")

except FileNotFoundError:
    print("Error: sales_2024.csv does not exist!")
# TODO 10:
# Read data/sales.csv using csv.DictReader.
# Declare:
# raw_total   = sum of total_amount for all rows
# python_total = sum of total_amount after counting each sale_id once.
#
# Print both totals.
# The sales file contains 700 rows, including a duplicate sale_id.
# TODO 10: Read sales.csv using csv.DictReader

file_path = os.path.join(PROJECT_DIR, "data", "sales.csv")

raw_total = 0
python_total = 0

seen_sales = set()

with open(file_path, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        sale_id = row["sale_id"]
        amount = float(row["total_amount"])

        # Include every row, even duplicates
        raw_total += amount

        # Count each sale_id only once
        if sale_id not in seen_sales:
            seen_sales.add(sale_id)
            python_total += amount

print("Raw Total:", raw_total)
print("Python Total:", python_total)

# ======================================================================
 # DAY 2 - Privacy + SQL on RAW data (detect the problems)
 # ======================================================================

# %%
 # ---- d2_privacy (IT Foundation) ----
 # TODO 11:
 # Write the function mask_phone(phone).
 # Return six X characters followed by the last four digits.
 # Example: 9876501001 -> XXXXXX1001
def mask_phone(phone):
    last_four = phone[-4:]
    masked_phone = "XXXXXX" + last_four
    return masked_phone
# Test the function
phone = "9876501001"
result = mask_phone(phone)

print("Original phone:", phone)
print("Masked phone:", result)
# %%
 # ---- d2_load (RDBMS) ----
 # TODO 12:
 # Create freshmart_raw.db.
 # Load customers.csv, products.csv, sales.csv and reviews.csv
 # from data/ as tables with the same names.
 # Keep phone as text.
# Step 1: Create the database connection
db_path = os.path.join(PROJECT_DIR, "freshmart_raw.db")
raw_db = sqlite3.connect(db_path)

# Step 2: List the CSV files and their table names
csv_files = {
    "customers": "customers.csv",
    "products": "products.csv",
    "sales": "sales.csv",
    "reviews": "reviews.csv"
    
}

# Step 3: Read each CSV and load it into SQLite
for table_name, file_name in csv_files.items():

    file_path = os.path.join(PROJECT_DIR, "data", file_name)

    # Keep phone numbers as strings in customers
    if table_name == "customers":
        df = pd.read_csv(file_path, dtype={"phone": str})
    else:
        df = pd.read_csv(file_path)

    # Load DataFrame into the database table
    df.to_sql(table_name, raw_db, if_exists="replace", index=False)

    print(f"{table_name} table created successfully!")

print("All CSV files loaded into freshmart_raw.db!")


# TODO 13:
 # Write the function q(title, sql, db).
 # The db parameter should default to raw_db.
 # Print the title and first 8 rows of the query result.
 # Return the full query result.
def q(title, sql, db=raw_db):

    # Execute the SQL query and store the result
    result = pd.read_sql_query(sql, db)


    # Print the title
    print("\n", title)

    # Display only the first 8 rows
    print(result.head(8))

    # Return the complete result
    return result
# %%
 # ---- d2_select : SELECT, WHERE, ORDER BY, LIMIT, LIKE ----
 # TODO 14:
 # Use q() to execute the following queries:
 #
 # a) Sales records with quantity >= 2, oldest first.
 # b) Products with "Food" in the product_name.
 # c) Products with stock_qty below reorder_level.
q(
    "Sales with quantity >= 2",
    """
    SELECT *
    FROM sales
    WHERE quantity >= 2
    ORDER BY sale_date ASC;
    """
)
 # b) Products with "Food" in the product_name.
q(
    "Products containing Food",
    """
    SELECT *
    FROM products
    WHERE product_name LIKE '%Food%';
    """
)
 # c) Products with stock_qty below reorder_level.
q(
    "Products below reorder level",
    """
    SELECT *
    FROM products
    WHERE stock_qty < reorder_level;
    """
)
# %%
 # ---- d2_group : aggregates, GROUP BY, HAVING ----
 # TODO 15:
 # Use q() to execute:
  # a) Number of sales lines, total revenue and average sale amount.
q(
    "Sales Summary",
    """
    SELECT
        COUNT(*) AS total_sales_lines,
        SUM(total_amount) AS total_revenue,
        AVG(total_amount) AS average_sale_amount
    FROM sales;
    """
)
 # b) Number of sales lines per payment_mode.
q(
    "Sales Lines per Payment Mode",
    """
    SELECT
        payment_mode,
        COUNT(*) AS total_sales_lines
    FROM sales
    GROUP BY payment_mode;
    """
)

 # c) Customers with 5 or more sales bills, highest first.
 # Use bill_id to count distinct bills for each customer.
q(
    "Customers with 5 or More Sales Bills",
    """
    SELECT
        customer_id,
        COUNT(DISTINCT bill_id) AS total_bills
    FROM sales
    GROUP BY customer_id
    HAVING COUNT(DISTINCT bill_id) >= 5
    ORDER BY total_bills DESC;
    """
)
# %%
 # ---- d2_join : JOIN, LEFT JOIN, subquery ----
 # TODO 16:
 # Use q() to execute:
 #
 # a) Revenue per product category.
 # b) Top 5 products by revenue.
 # c) Number of customers who never purchased anything.
 # d) Products priced above the average selling_price.

 # a) Revenue per product category.
q(
    "Revenue per Product Category",
    """
    SELECT
        p.category,
        SUM(s.total_amount) AS total_revenue
    FROM sales s
    INNER JOIN products p
        ON s.product_id = p.product_id
    GROUP BY p.category
    ORDER BY total_revenue DESC;
    """
)
 # b) Top 5 products by revenue.
q(
    "Top 5 Products by Revenue",
    """
    SELECT
        p.product_name,
        SUM(s.total_amount) AS total_revenue
    FROM sales s
    INNER JOIN products p
        ON s.product_id = p.product_id
    GROUP BY p.product_id, p.product_name
    ORDER BY total_revenue DESC
    LIMIT 5;
    """
)
 # c) Number of customers who never purchased anything.
q(
    "Customers Who Never Purchased",
    """
    SELECT
        COUNT(*) AS customers_without_purchases
    FROM customers c
    LEFT JOIN sales s
        ON c.customer_id = s.customer_id
    WHERE s.customer_id IS NULL;
    """
)
 # d) Products priced above the average selling_price.
q(
    "Products Above Average Selling Price",
    """
    SELECT
        product_name,
        selling_price
    FROM products
    WHERE selling_price > (
        SELECT AVG(selling_price)
        FROM products
    );
    """
)
# %%
 # ---- d2_detect : find the data problems ----
 # TODO 17:
 # Detect the following problems using SQL:
 #
 # a) Customers with missing age.
 # b) sale_id values appearing more than once.
 # c) Sales where quantity * unit_price != total_amount.
 # d) Inconsistent payment_mode spellings and cases.
 #
 # a) Customers with missing age.
missing_age = q(
    "Customers with Missing Age",
    """
    SELECT *
    FROM customers
    WHERE age IS NULL OR TRIM(age) = '';
    """
)
print("Missing age records:", len(missing_age))

 # b) sale_id values appearing more than once.
duplicate_sales = q(
    "Duplicate Sale IDs",
    """
    SELECT
        sale_id,
        COUNT(*) AS occurrence_count
    FROM sales
    GROUP BY sale_id
    HAVING COUNT(*) > 1;
    """
)

print("Duplicate sale_id values:", len(duplicate_sales))

 # c) Sales where quantity * unit_price != total_amount.
incorrect_totals = q(
    "Sales with Incorrect Total Amount",
    """
    SELECT
        sale_id,
        quantity,
        unit_price,
        total_amount,
        quantity * unit_price AS calculated_amount
    FROM sales
    WHERE calculated_amount != total_amount;
    """
)

print("Incorrect total records:", len(incorrect_totals))

 # d) Inconsistent payment_mode spellings and cases.
 #
 # Print the number of records found for each problem.

inconsistent_payments = q(
    "Inconsistent Payment Modes",
    """
    SELECT *
    FROM sales
    WHERE payment_mode != UPPER(TRIM(payment_mode));
    """
)
 # Print the number of records found for each problem.
print("Inconsistent payment records:", len(inconsistent_payments))

# ======================================================================
# DAY 3 - pandas cleaning, SQL verify, first charts
# ======================================================================

# ---- d3_load (EDA) ----

# TODO 18: Load all CSV files dynamically

data_path = os.path.join(PROJECT_DIR, "data")

files = os.listdir(data_path)

for file in files:

    if file.endswith(".csv"):

        file_path = os.path.join(data_path, file)

        # Keep phone numbers as strings
        if file == "customers.csv":

            df = pd.read_csv(
                file_path,
                dtype={"phone": str}
            )

        else:

            df = pd.read_csv(file_path)

        if file == "sales.csv":
            sales = df

        elif file == "customers.csv":
            customers = df

        elif file == "products.csv":
            products = df

        elif file == "reviews.csv":
            reviews = df


# Explore sales

print("\n========== SALES DATASET ==========")

print("Shape:", sales.shape)

print("\nFirst 5 rows:")
print(sales.head())

print("\nMissing values:")
print(sales.isnull().sum())

print("\nDuplicate sale IDs:")
print(sales["sale_id"].duplicated().sum())

print("\nPayment mode counts:")
print(sales["payment_mode"].value_counts(dropna=False))

print("\nStatistical summary:")
print(sales.describe())


# Explore customers

print("\n========== CUSTOMERS DATASET ==========")

print("Shape:", customers.shape)

print("\nFirst 5 rows:")
print(customers.head())

print("\nMissing values:")
print(customers.isnull().sum())

print("\nStatistical summary:")
print(customers.describe(include="all"))


# Other datasets

print("\n========== ALL DATASET SHAPES ==========")

print("Sales:", sales.shape)
print("Customers:", customers.shape)
print("Products:", products.shape)
print("Reviews:", reviews.shape)

# ============================================================
# TODO 19: DATA CLEANING AND DATA QUALITY VALIDATION
# ============================================================

import pandas as pd
import os

# ------------------------------------------------------------
# 1. LOAD ALL CSV FILES
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

customers = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
products = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))
reviews = pd.read_csv(os.path.join(DATA_DIR, "reviews.csv"))
sales = pd.read_csv(os.path.join(DATA_DIR, "sales.csv"))

# Keep original data unchanged
customers_clean = customers.copy()
products_clean = products.copy()
reviews_clean = reviews.copy()
sales_clean = sales.copy()


# 2. Remove duplicate sale_id

sales_clean = sales_clean.drop_duplicates(
    subset=["sale_id"],
    keep="first"
).copy()


# 3. Standardize payment modes

sales_clean["payment_mode"] = (
    sales_clean["payment_mode"]
    .astype("string")
    .str.strip()
    .str.upper()
)

sales_clean["payment_mode"] = sales_clean["payment_mode"].map({
    "UPI": "UPI",
    "CARD": "Card",
    "CASH": "Cash"
})

# Keep only UPI, Card and Cash
valid_payment_modes = ["UPI", "Card", "Cash"]

sales_clean = sales_clean[
    sales_clean["payment_mode"].isin(valid_payment_modes)
].copy()


# 4. Correct quantity errors

sales_clean["quantity"] = (
    sales_clean["total_amount"] // sales_clean["unit_price"]
).astype(int)


# 5. Fill missing age with median

customers_clean["age"] = pd.to_numeric(
    customers_clean["age"],
    errors="coerce"
)

median_age = int(customers_clean["age"].median())

customers_clean["age"] = (
    customers_clean["age"].fillna(median_age).astype(int)
)


# 6. Mask customer phone numbers

customers_clean["phone"] = (
    customers_clean["phone"]
    .astype("string")
    .str[-4:]
    .radd("XXXXXX")
)


# 7. Calculate total revenue

pandas_total = sales_clean["total_amount"].sum()


# 8. Display results

print("Cleaned sales rows:", len(sales_clean))
print("PANDAS TOTAL:", pandas_total)

print("\nPayment mode counts:")
print(sales_clean["payment_mode"].value_counts())

print("\nCleaned customer details:")
print(customers_clean.head())
print("\nCleaned Sales details:")
print(sales_clean.head())

# 6. REMOVE UNWANTED SPACES FROM CUSTOMER NAMES
# ------------------------------------------------------------

customers_clean["name"] = (
    customers_clean["name"].astype(str).str.strip()
)

customers_clean["area"] = (
    customers_clean["area"].astype(str).str.strip()
)


# ------------------------------------------------------------
# 7. IDENTIFY SALES WITH UNKNOWN PRODUCT IDs
# ------------------------------------------------------------

invalid_product_sales = sales_clean[
    ~sales_clean["product_id"].isin(products_clean["product_id"])
].copy()

print("\n========== UNKNOWN PRODUCT IDs ==========")
print(invalid_product_sales)
# ------------------------------------------------------------
# 9. SAVE CLEANED DATA
# ------------------------------------------------------------

# 9. Save cleaned datasets

CLEAN_DIR = os.path.join(PROJECT_DIR, "clean")

os.makedirs(CLEAN_DIR, exist_ok=True)

sales_clean.to_csv(
    os.path.join(CLEAN_DIR, "sales_clean.csv"),
    index=False
)

customers_clean.to_csv(
    os.path.join(CLEAN_DIR, "customers_clean.csv"),
    index=False
)

print("\nCleaned datasets saved successfully!")

print("\nTODO 19 COMPLETED SUCCESSFULLY!")

# ============================================================
# TODO 20: MERGE SALES, PRODUCTS AND CUSTOMERS
# ============================================================

import pandas as pd
import os

# ------------------------------------------------------------
# 1. MERGE SALES WITH PRODUCTS
# ------------------------------------------------------------

full = sales_clean.merge(
    products_clean[
        [
            "product_id",
            "product_name",
            "category",
            "cost_price",
            "supplier"
        ]
    ],
    on="product_id",
    how="left"
)


# ------------------------------------------------------------
# 2. MERGE THE RESULT WITH CUSTOMERS
# ------------------------------------------------------------

full = full.merge(
    customers_clean[
        [
            "customer_id",
            "age",
            "is_member"
        ]
    ],
    on="customer_id",
    how="left"
)


# ------------------------------------------------------------
# 3. CALCULATE PROFIT
# ------------------------------------------------------------

full["profit"] = (
    full["total_amount"]
    - (full["quantity"] * full["cost_price"])
)


# ------------------------------------------------------------
# 4. CONVERT SALE DATE INTO DATETIME
# ------------------------------------------------------------

full["sale_date"] = pd.to_datetime(
    full["sale_date"],
    format="%d-%m-%Y",
    errors="coerce"
)


# ------------------------------------------------------------
# 5. EXTRACT MONTH AND WEEKDAY
# ------------------------------------------------------------

full["month"] = full["sale_date"].dt.month_name()

full["weekday"] = full["sale_date"].dt.day_name()


# ------------------------------------------------------------
# 6. DISPLAY MERGED DATA
# ------------------------------------------------------------

print("\n========== MERGED DATA ==========")

print(full.head(10))

print("\n========== DATAFRAME SHAPE ==========")

print(full.shape)

print("\n========== MISSING VALUES ==========")

print(full.isnull().sum())


# ------------------------------------------------------------
# 7. VERIFY ROW COUNT
# ------------------------------------------------------------

print("\nOriginal Sales Rows:", len(sales_clean))

print("Merged Data Rows:", len(full))

if len(sales_clean) == len(full):
    print("ROW COUNT VERIFIED SUCCESSFULLY!")
else:
    print("ROW COUNT MISMATCH!")


# ------------------------------------------------------------
# 8. SAVE MERGED DATA
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CLEAN_DIR = os.path.join(BASE_DIR, "clean")

os.makedirs(CLEAN_DIR, exist_ok=True)

full.to_csv(
    os.path.join(CLEAN_DIR, "merged_sales.csv"),
    index=False
)

print("\nTODO 20 COMPLETED SUCCESSFULLY!")
# ============================================================
# TODO 21: CREATE SQLITE DATABASE AND STORE CLEANED DATA
# ============================================================

import sqlite3
import pandas as pd
import os

# ------------------------------------------------------------
# 1. CREATE DATABASE CONNECTION
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "freshmart.db")

conn = sqlite3.connect(DB_PATH)

# Enable foreign key constraints
conn.execute("PRAGMA foreign_keys = ON")

print("Connected to freshmart.db successfully!")


# ------------------------------------------------------------
# 2. CREATE CUSTOMERS TABLE
# ------------------------------------------------------------

conn.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT,
    age INTEGER CHECK(age BETWEEN 1 AND 100),
    area TEXT,
    is_member TEXT CHECK(is_member IN ('Yes', 'No'))
);
""")

print("Customers table created!")


# ------------------------------------------------------------
# 3. CREATE PRODUCTS TABLE
# ------------------------------------------------------------

conn.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    cost_price REAL CHECK(cost_price > 0),
    selling_price REAL CHECK(selling_price > 0),
    stock_qty INTEGER CHECK(stock_qty >= 0),
    reorder_level INTEGER CHECK(reorder_level >= 0),
    supplier TEXT
);
""")

print("Products table created!")


# ------------------------------------------------------------
# 4. CREATE SALES TABLE
# ------------------------------------------------------------

conn.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id TEXT PRIMARY KEY,
    bill_id TEXT NOT NULL,
    sale_date TEXT NOT NULL,
    customer_id TEXT NOT NULL,
    product_id TEXT NOT NULL,

    quantity INTEGER CHECK(quantity BETWEEN 1 AND 10),

    unit_price REAL CHECK(unit_price > 0),

    total_amount REAL CHECK(
        total_amount >= 0
        AND total_amount = quantity * unit_price
    ),

    payment_mode TEXT CHECK(
        payment_mode IN ('UPI', 'Card', 'Cash')
    ),

    FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id),

    FOREIGN KEY(product_id)
        REFERENCES products(product_id)
);
""")

print("Sales table created!")


# ------------------------------------------------------------
# 5. CREATE REVIEWS TABLE
# ------------------------------------------------------------

conn.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    review_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,

    rating INTEGER CHECK(rating BETWEEN 1 AND 5),

    review_text TEXT,

    FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id)
);
""")

print("Reviews table created!")


# ------------------------------------------------------------
# 6. IDENTIFY INVALID SALES
# ------------------------------------------------------------

# Identify duplicate sale IDs
duplicate_mask = sales_clean["sale_id"].duplicated(
    keep=False
)

# Identify unknown product IDs
invalid_product_mask = ~sales_clean["product_id"].isin(
    products_clean["product_id"]
)

# Identify unknown customer IDs
invalid_customer_mask = ~sales_clean["customer_id"].isin(
    customers_clean["customer_id"]
)

# Identify sales that cannot be inserted
invalid_sales_mask = (
    duplicate_mask
    | invalid_product_mask
    | invalid_customer_mask
)

# Keep invalid records separately
sales_not_loaded = sales_clean[invalid_sales_mask].copy()

# Select valid sales
valid_sales_db = sales_clean[~invalid_sales_mask].copy()

print("\n========== SALES VALIDATION ==========")
print("Original sales:", len(sales_clean))
print("Valid sales:", len(valid_sales_db))
print("Sales not loaded:", len(sales_not_loaded))


# ------------------------------------------------------------
# 7. STORE DATAFRAMES IN A DICTIONARY
# ------------------------------------------------------------

tables = {
    "customers": customers_clean,
    "products": products_clean,
    "sales": valid_sales_db,
    "reviews": reviews_clean
}


# ------------------------------------------------------------
# 8. INSERT DATA INTO SQLITE TABLES
# ------------------------------------------------------------

try:

    for table_name, dataframe in tables.items():

        dataframe.to_sql(
            table_name,
            conn,
            if_exists="append",
            index=False
        )

        print(f"{table_name} data inserted successfully!")

    conn.commit()

except Exception as e:

    conn.rollback()

    print("Database insertion failed:", e)

    raise


# ------------------------------------------------------------
# 9. SAVE SALES NOT LOADED
# ------------------------------------------------------------

CLEAN_DIR = os.path.join(BASE_DIR, "clean")

os.makedirs(CLEAN_DIR, exist_ok=True)

sales_not_loaded.to_csv(
    os.path.join(CLEAN_DIR, "sales_not_loaded.csv"),
    index=False
)


# ------------------------------------------------------------
# 10. VERIFY DATABASE TABLES
# ------------------------------------------------------------

table_names = pd.read_sql_query("""
SELECT name
FROM sqlite_master
WHERE type = 'table'
ORDER BY name;
""", conn)

print("\n========== DATABASE TABLES ==========")
print(table_names)


# ------------------------------------------------------------
# 11. CHECK RECORD COUNTS
# ------------------------------------------------------------

print("\n========== DATABASE RECORD COUNTS ==========")

for table_name in tables:

    result = pd.read_sql_query(
        f"SELECT COUNT(*) AS total_records FROM {table_name}",
        conn
    )

    print(f"{table_name}: {result.iloc[0, 0]} records")


# ------------------------------------------------------------
# 12. VERIFY FOREIGN KEY CONSTRAINTS
# ------------------------------------------------------------

foreign_key_errors = pd.read_sql_query(
    "PRAGMA foreign_key_check;",
    conn
)

print("\n========== FOREIGN KEY VALIDATION ==========")

if foreign_key_errors.empty:
    print("No foreign key violations found!")
else:
    print(foreign_key_errors)


# ------------------------------------------------------------
# 13. CLOSE DATABASE CONNECTION
# ------------------------------------------------------------

conn.close()

print("\nTODO 21 COMPLETED SUCCESSFULLY!")
#============================================================
# TODO 22: DATABASE CONSTRAINTS AND TRANSACTION ROLLBACK
# ============================================================

import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "freshmart.db")

conn = sqlite3.connect(DB_PATH)

# Enable foreign key constraints
conn.execute("PRAGMA foreign_keys = ON")


# ------------------------------------------------------------
# 1. CHECK EXISTING PRODUCT
# ------------------------------------------------------------

product = conn.execute("""
    SELECT product_id, product_name, stock_qty
    FROM products
    WHERE product_id = 'P001';
""").fetchone()

print("\nOriginal Product Details:")
print(product)


# ------------------------------------------------------------
# 2. TEST INVALID QUANTITY
# ------------------------------------------------------------

print("\n========== TEST 1: INVALID QUANTITY ==========")

try:
    conn.execute("""
        INSERT INTO sales (
            sale_id, bill_id, sale_date,
            customer_id, product_id,
            quantity, unit_price,
            total_amount, payment_mode
        )
        VALUES (
            'TEST101', 'TESTB101', '02-12-2026',
            'C001', 'P001',
            50, 100, 5000, 'UPI'
        );
    """)

    conn.commit()

except sqlite3.IntegrityError as e:
    print("Invalid quantity rejected!")
    print("Error:", e)
    conn.rollback()


# ------------------------------------------------------------
# 3. TEST UNKNOWN PRODUCT ID
# ------------------------------------------------------------

print("\n========== TEST 2: UNKNOWN PRODUCT ID ==========")

try:
    conn.execute("""
        INSERT INTO sales (
            sale_id, bill_id, sale_date,
            customer_id, product_id,
            quantity, unit_price,
            total_amount, payment_mode
        )
        VALUES (
            'TEST102', 'TESTB102', '02-12-2026',
            'C001', 'P99X',
            2, 100, 200, 'UPI'
        );
    """)

    conn.commit()

except sqlite3.IntegrityError as e:
    print("Unknown product rejected!")
    print("Error:", e)
    conn.rollback()


# ------------------------------------------------------------
# 4. TEST TRANSACTION AND ROLLBACK
# ------------------------------------------------------------

print("\n========== TEST 3: TRANSACTION ROLLBACK ==========")

try:

    # Start transaction
    conn.execute("BEGIN TRANSACTION")

    # Update stock quantity
    conn.execute("""
        UPDATE products
        SET stock_qty = stock_qty - 5
        WHERE product_id = 'P001';
    """)

    updated_stock = conn.execute("""
        SELECT stock_qty
        FROM products
        WHERE product_id = 'P001';
    """).fetchone()[0]

    print("Stock after update:", updated_stock)

    # Rollback transaction
    conn.rollback()

    print("Transaction rolled back!")

except sqlite3.Error as e:
    conn.rollback()
    print("Database error:", e)


# ------------------------------------------------------------
# 5. VERIFY ORIGINAL STOCK
# ------------------------------------------------------------

final_stock = conn.execute("""
    SELECT stock_qty
    FROM products
    WHERE product_id = 'P001';
""").fetchone()[0]

print("\nOriginal Stock Restored:", final_stock)


# ------------------------------------------------------------
# 6. CLOSE DATABASE CONNECTION
# ------------------------------------------------------------

conn.close()

print("\nTODO 22 COMPLETED SUCCESSFULLY!")

# ============================================================
# TODO 23: SQL QUERIES AND SALES ANALYSIS
# ============================================================

import sqlite3
import pandas as pd
import os

# ------------------------------------------------------------
# 1. CONNECT TO DATABASE
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "freshmart.db")

conn = sqlite3.connect(DB_PATH)

print("Connected to freshmart.db successfully!")


# ------------------------------------------------------------
# 2. CREATE A REUSABLE SQL QUERY FUNCTION
# ------------------------------------------------------------

def execute_query(title, sql):

    print(f"\n========== {title} ==========")

    result = pd.read_sql_query(sql, conn)

    print(result)

    return result


# ------------------------------------------------------------
# 3. TOTAL SALES LINES, REVENUE AND AVERAGE SALE AMOUNT
# ------------------------------------------------------------

sales_summary = execute_query(
    "SALES SUMMARY",
    """
    SELECT
        COUNT(*) AS total_sales_lines,
        SUM(total_amount) AS total_revenue,
        AVG(total_amount) AS average_sale_amount
    FROM sales;
    """
)


# ------------------------------------------------------------
# 4. TOTAL NUMBER OF BILLS
# ------------------------------------------------------------

bill_summary = execute_query(
    "TOTAL NUMBER OF BILLS",
    """
    SELECT
        COUNT(DISTINCT bill_id) AS total_bills
    FROM sales;
    """
)


# ------------------------------------------------------------
# 5. REVENUE PER PRODUCT CATEGORY
# ------------------------------------------------------------

category_revenue = execute_query(
    "REVENUE PER PRODUCT CATEGORY",
    """
    SELECT
        p.category,
        SUM(s.total_amount) AS total_revenue
    FROM sales s
    JOIN products p
        ON s.product_id = p.product_id
    GROUP BY p.category
    ORDER BY total_revenue DESC;
    """
)


# ------------------------------------------------------------
# 6. TOP 5 PRODUCTS BY REVENUE
# ------------------------------------------------------------

top_products = execute_query(
    "TOP 5 PRODUCTS BY REVENUE",
    """
    SELECT
        p.product_name,
        SUM(s.total_amount) AS total_revenue
    FROM sales s
    JOIN products p
        ON s.product_id = p.product_id
    GROUP BY p.product_id, p.product_name
    ORDER BY total_revenue DESC
    LIMIT 5;
    """
)


# ------------------------------------------------------------
# 7. SALES LINES PER PAYMENT MODE
# ------------------------------------------------------------

payment_summary = execute_query(
    "SALES PER PAYMENT MODE",
    """
    SELECT
        payment_mode,
        COUNT(*) AS total_sales_lines,
        SUM(total_amount) AS total_revenue
    FROM sales
    GROUP BY payment_mode
    ORDER BY total_revenue DESC;
    """
)


# ------------------------------------------------------------
# 8. CUSTOMERS WITH THE HIGHEST NUMBER OF SALES
# ------------------------------------------------------------

customer_summary = execute_query(
    "TOP 10 CUSTOMERS BY SALES LINES",
    """
    SELECT
        c.customer_id,
        c.name,
        COUNT(s.sale_id) AS total_sales_lines,
        SUM(s.total_amount) AS total_spent
    FROM customers c
    JOIN sales s
        ON c.customer_id = s.customer_id
    GROUP BY c.customer_id, c.name
    ORDER BY total_sales_lines DESC
    LIMIT 10;
    """
)


# ------------------------------------------------------------
# 9. CHECK INCORRECT SALES CALCULATIONS
# ------------------------------------------------------------

incorrect_sales = execute_query(
    "SALES WITH INCORRECT TOTAL AMOUNT",
    """
    SELECT
        sale_id,
        quantity,
        unit_price,
        total_amount,
        quantity * unit_price AS calculated_amount
    FROM sales
    WHERE total_amount != quantity * unit_price;
    """
)


# ------------------------------------------------------------
# 10. CHECK SALES RECORDS WITHOUT CUSTOMER DETAILS
# ------------------------------------------------------------

missing_customers = execute_query(
    "SALES WITH UNKNOWN CUSTOMERS",
    """
    SELECT
        s.sale_id,
        s.customer_id
    FROM sales s
    LEFT JOIN customers c
        ON s.customer_id = c.customer_id
    WHERE c.customer_id IS NULL;
    """
)


# ------------------------------------------------------------
# 11. CHECK SALES RECORDS WITHOUT PRODUCT DETAILS
# ------------------------------------------------------------

missing_products = execute_query(
    "SALES WITH UNKNOWN PRODUCTS",
    """
    SELECT
        s.sale_id,
        s.product_id
    FROM sales s
    LEFT JOIN products p
        ON s.product_id = p.product_id
    WHERE p.product_id IS NULL;
    """
)


# ------------------------------------------------------------
# 12. CHECK BILL-LEVEL INCONSISTENCIES
# ------------------------------------------------------------

invalid_bills = execute_query(
    "BILL-LEVEL INCONSISTENCIES",
    """
    SELECT
        bill_id,
        COUNT(DISTINCT customer_id) AS customer_count,
        COUNT(DISTINCT sale_date) AS date_count,
        COUNT(DISTINCT payment_mode) AS payment_count
    FROM sales
    GROUP BY bill_id
    HAVING
        customer_count > 1
        OR date_count > 1
        OR payment_count > 1;
    """
)


# ------------------------------------------------------------
# 13. VERIFY FOREIGN KEY CONSTRAINTS
# ------------------------------------------------------------

foreign_key_errors = execute_query(
    "FOREIGN KEY VALIDATION",
    """
    PRAGMA foreign_key_check;
    """
)


# ------------------------------------------------------------
# 14. CLOSE DATABASE CONNECTION
# ------------------------------------------------------------

conn.close()

print("\nTODO 23 COMPLETED SUCCESSFULLY!")

# ============================================================

# ============================================================
# TODO 24: CREATE VIEW AND INDEX
# ============================================================

import sqlite3
import os

# ------------------------------------------------------------
# 1. CONNECT TO DATABASE
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "freshmart.db")

conn = sqlite3.connect(DB_PATH)

conn.execute("PRAGMA foreign_keys = ON")


# ------------------------------------------------------------
# 2. CREATE VIEW: bill_summary
# ------------------------------------------------------------

conn.execute("""
CREATE VIEW IF NOT EXISTS bill_summary AS
SELECT
    bill_id,
    MIN(sale_date) AS sale_date,
    MIN(customer_id) AS customer_id,
    MIN(payment_mode) AS payment_mode,
    SUM(quantity) AS items,
    SUM(total_amount) AS bill_total
FROM sales
GROUP BY bill_id;
""")


# ------------------------------------------------------------
# 3. CREATE INDEX ON sales(bill_id)
# ------------------------------------------------------------

conn.execute("""
CREATE INDEX IF NOT EXISTS idx_sales_bill_id
ON sales(bill_id);
""")


# ------------------------------------------------------------
# 4. VERIFY VIEW
# ------------------------------------------------------------

print("\n========== BILL SUMMARY VIEW ==========")

view_data = conn.execute("""
SELECT *
FROM bill_summary
LIMIT 10;
""").fetchall()

for row in view_data:
    print(row)


# ------------------------------------------------------------
# 5. VERIFY INDEX
# ------------------------------------------------------------

print("\n========== SALES INDEX ==========")

index_data = conn.execute("""
PRAGMA index_list(sales);
""").fetchall()

for row in index_data:
    print(row)


# ------------------------------------------------------------
# 6. CLOSE DATABASE
# ------------------------------------------------------------

conn.commit()
conn.close()

print("\nTODO 24 COMPLETED SUCCESSFULLY!")


# ============================================================
# TODO 25: CREATE BILLS DATAFRAME
# ============================================================

import sqlite3
import pandas as pd
import os

# ------------------------------------------------------------
# 1. CONNECT TO DATABASE
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "freshmart.db")

conn = sqlite3.connect(DB_PATH)


# ------------------------------------------------------------
# 2. GET BILL SUMMARY AND CUSTOMER DETAILS
# ------------------------------------------------------------

bills = pd.read_sql_query("""
SELECT
    b.bill_id,
    b.items,
    b.bill_total,
    b.payment_mode,
    c.age,
    c.is_member,
    b.sale_date
FROM bill_summary b
JOIN customers c
    ON b.customer_id = c.customer_id;
""", conn)


# ------------------------------------------------------------
# 3. CONVERT MEMBERSHIP INTO 1 / 0
# ------------------------------------------------------------

bills["member"] = (
    bills["is_member"].map({
        "Yes": 1,
        "No": 0
    })
)


# ------------------------------------------------------------
# 4. CONVERT SALE DATE INTO DATETIME
# ------------------------------------------------------------

bills["sale_date"] = pd.to_datetime(
    bills["sale_date"],
    errors="coerce"
)


# ------------------------------------------------------------
# 5. IDENTIFY WEEKENDS
# ------------------------------------------------------------

bills["weekend"] = (
    bills["sale_date"].dt.day_of_week >= 5
).astype(int)


# ------------------------------------------------------------
# 6. KEEP REQUIRED COLUMNS
# ------------------------------------------------------------

bills = bills[
    [
        "bill_id",
        "items",
        "bill_total",
        "payment_mode",
        "age",
        "member",
        "weekend"
    ]
]


# ------------------------------------------------------------
# 7. DISPLAY RESULTS
# ------------------------------------------------------------

print("\n========== BILLS DATAFRAME ==========")

print(bills.head(10))

print("\n========== BILLS SHAPE ==========")

print(bills.shape)

print("\n========== TOTAL BILLS ==========")

print(len(bills))


# ------------------------------------------------------------
# 8. CLOSE DATABASE
# ------------------------------------------------------------

conn.close()

print("\nTODO 25 COMPLETED SUCCESSFULLY!")


# ============================================================
# TODO 26: COMPARE THE THREE TOTALS
# ============================================================

import sqlite3
import pandas as pd
import os

# ------------------------------------------------------------
# 1. CALCULATE TOTAL USING PYTHON
# ------------------------------------------------------------

python_total = 0

for amount in valid_sales_db["total_amount"].tolist():
    python_total += amount


# ------------------------------------------------------------
# 2. CALCULATE TOTAL USING PANDAS
# ------------------------------------------------------------

pandas_total = valid_sales_db["total_amount"].sum()

# ------------------------------------------------------------
# 3. CALCULATE TOTAL USING SQL
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "freshmart.db")

conn = sqlite3.connect(DB_PATH)

sql_total = conn.execute("""
SELECT SUM(total_amount)
FROM sales;
""").fetchone()[0]

number_of_bills = conn.execute("""
SELECT COUNT(DISTINCT bill_id)
FROM sales;
""").fetchone()[0]

conn.close()


# ------------------------------------------------------------
# 4. COMPARE ALL THREE TOTALS
# ------------------------------------------------------------

print("\n========== THREE TOTALS COMPARISON ==========")

print(
    f"THE THREE TOTALS: "
    f"Python {python_total:.0f} | "
    f"SQL {sql_total:.0f} | "
    f"pandas {pandas_total:.0f}",
    end=" "
)

if python_total == sql_total == pandas_total:
    print("-> ALL AGREE")
else:
    print("-> MISMATCH")


print("\nTotal Number of Bills:", number_of_bills)

print("\nTODO 26 COMPLETED SUCCESSFULLY!")

# ============================================================
# TODO 27: DECLARE CHART COLOURS
# ============================================================

BLUE = "#2a78d6"

ORANGE = "#eb6834"

print("BLUE:", BLUE)
print("ORANGE:", ORANGE)

print("\nTODO 27 COMPLETED SUCCESSFULLY!")

# ============================================================
# TODO 28: REVENUE BY CATEGORY - HORIZONTAL BAR CHART
# ============================================================

import matplotlib.pyplot as plt
import os

# ------------------------------------------------------------
# 1. CREATE CHARTS DIRECTORY
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHART_DIR = os.path.join(BASE_DIR, "charts")

os.makedirs(CHART_DIR, exist_ok=True)


# ------------------------------------------------------------
# 2. CALCULATE REVENUE BY CATEGORY
# ------------------------------------------------------------

category_revenue = (
    full.groupby("category")["total_amount"]
    .sum()
    .sort_values()
)

print("\n========== REVENUE BY CATEGORY ==========")
print(category_revenue)


# ------------------------------------------------------------
# 3. CREATE HORIZONTAL BAR CHART
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.barh(
    category_revenue.index,
    category_revenue.values,
    color=BLUE
)

plt.title("Revenue by Product Category")
plt.xlabel("Total Revenue")
plt.ylabel("Product Category")

plt.tight_layout()


# ------------------------------------------------------------
# 4. SAVE CHART
# ------------------------------------------------------------

plt.savefig(
    os.path.join(CHART_DIR, "fig1_category.png")
)


plt.close()

print("\nTODO 28 COMPLETED SUCCESSFULLY!")


# ============================================================
# TODO 29: REVENUE BY MONTH - LINE CHART
# ============================================================

import matplotlib.pyplot as plt
import pandas as pd
import os

# ------------------------------------------------------------
# 1. CONVERT SALE DATE INTO DATETIME
# ------------------------------------------------------------

full["sale_date"] = pd.to_datetime(
    full["sale_date"],
    errors="coerce"
)


# ------------------------------------------------------------
# 2. CALCULATE REVENUE BY MONTH
# ------------------------------------------------------------

by_month = (
    full.groupby(full["sale_date"].dt.month)["total_amount"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

month_names = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

print("\n========== MONTHLY REVENUE ==========")
print(by_month)


# ------------------------------------------------------------
# 3. CREATE LINE CHART
# ------------------------------------------------------------

plt.figure(figsize=(11, 6))

plt.plot(
    month_names,
    by_month.values,
    color=ORANGE,
    marker="o",
    linewidth=2
)

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Total Revenue")

plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()


# ------------------------------------------------------------
# 4. SAVE CHART
# ------------------------------------------------------------

plt.savefig(
    os.path.join(CHART_DIR, "fig2_month.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nChart saved successfully!")

print("\nTODO 29 COMPLETED SUCCESSFULLY!")




# ============================================================
# TODO 30: NUMBER OF BILLS PER WEEKDAY - BAR CHART
# ============================================================

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

# ------------------------------------------------------------
# 1. DATABASE AND CHART PATH
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "freshmart.db")

CHART_DIR = os.path.join(BASE_DIR, "charts")

os.makedirs(CHART_DIR, exist_ok=True)

BLUE = "#2a78d6"


# ------------------------------------------------------------
# 2. CONNECT TO DATABASE
# ------------------------------------------------------------

conn = sqlite3.connect(DB_PATH)


# ------------------------------------------------------------
# 3. READ BILL DETAILS FROM VIEW
# ------------------------------------------------------------

bill_dates = pd.read_sql_query(
    """
    SELECT
        bill_id,
        sale_date
    FROM bill_summary;
    """,
    conn
)

conn.close()


# ------------------------------------------------------------
# 4. CONVERT SALE DATE INTO DATETIME
# ------------------------------------------------------------

bill_dates["sale_date"] = pd.to_datetime(
    bill_dates["sale_date"],
    dayfirst=True,
    errors="coerce"
)


# ------------------------------------------------------------
# 5. EXTRACT WEEKDAY
# ------------------------------------------------------------

bill_dates["weekday"] = bill_dates["sale_date"].dt.day_name()


# ------------------------------------------------------------
# 6. CALCULATE NUMBER OF BILLS PER WEEKDAY
# ------------------------------------------------------------

weekdays = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

by_day = (
    bill_dates["weekday"]
    .value_counts()
    .reindex(weekdays, fill_value=0)
)


# ------------------------------------------------------------
# 7. DISPLAY RESULTS
# ------------------------------------------------------------

print("\n========== BILLS PER WEEKDAY ==========")

print(by_day)

print("\nTotal Bills:", by_day.sum())


# ------------------------------------------------------------
# 8. CREATE BAR CHART
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    by_day.index,
    by_day.values,
    color=BLUE
)

plt.title("Number of Bills per Weekday")

plt.xlabel("Weekday")

plt.ylabel("Number of Bills")

plt.xticks(rotation=30)

plt.tight_layout()


# ------------------------------------------------------------
# 9. SAVE CHART
# ------------------------------------------------------------

chart_path = os.path.join(
    CHART_DIR,
    "fig3_weekday.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nChart saved at:", chart_path)

print("\nTODO 30 COMPLETED SUCCESSFULLY!")

# ======================================================================
 # DAY 4 - Insights, charts and Machine Learning
 # ======================================================================

# %%
 # ---- d4_insights (EDA) ----
 # TODO 31:
 # Using pandas, declare:
 #
 # one_per_bill = one row per bill.
 # top5 = top 5 products by revenue.
 # weekend_share = share of bills on Saturday and Sunday.
 # digital_share = share of bills paid through UPI or Card.
 #
 # members = customer visits and bills_per_customer
 # grouped by membership status.
 #
 # Print:
 # 1) Total number of bills.
 # 2) Weekend sales share.
 # 3) Digital payment share.
 # 4) Top 5 products.
 # 5) Profit per category.
 # 6) Pivot table (month x category).
 # 7) Correlation of items, age, member and weekend with bill_total.

# ============================================================
# TODO 31: INSIGHTS AND EDA
# ============================================================

# 1. One row per bill
one_per_bill = full.drop_duplicates(
    subset=["bill_id"]
).copy()


# 2. Top 5 products by revenue
top5 = (
    full.groupby("product_name")["total_amount"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)


# 3. Weekend bill share
weekend_share = bills["weekend"].mean()


# 4. Digital payment share
digital_share = bills["payment_mode"].isin(
    ["UPI", "Card"]
).mean()


# 5. Customer visits and bills per customer
customer_visits = (
    full.groupby(["customer_id", "is_member"])["bill_id"]
    .nunique()
    .reset_index(name="visits")
)

members = (
    customer_visits.groupby("is_member")
    .agg(
        customers=("customer_id", "nunique"),
        visits=("visits", "sum"),
        bills_per_customer=("visits", "mean")
    )
)


# ------------------------------------------------------------
# PRINT INSIGHTS
# ------------------------------------------------------------

# 1. Total number of bills
print("\nTOTAL NUMBER OF BILLS:")
print(len(one_per_bill))


# 2. Weekend sales share (share of bills)
print("\nWEEKEND BILL SHARE:")
print(weekend_share)


# 3. Digital payment share
print("\nDIGITAL PAYMENT SHARE:")
print(digital_share)


# 4. Top 5 products
print("\nTOP 5 PRODUCTS BY REVENUE:")
print(top5)


# 5. Profit per category
profit_category = (
    full.groupby("category")["profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nPROFIT PER CATEGORY:")
print(profit_category)


# 6. Pivot table: Month x Category
pivot = pd.pivot_table(
    full,
    index="month",
    columns="category",
    values="total_amount",
    aggfunc="sum",
    fill_value=0
)

print("\nMONTH X CATEGORY PIVOT TABLE:")
print(pivot)


# 7. Correlation with bill_total
correlation = bills[
    ["items", "age", "member", "weekend", "bill_total"]
].corr()

print("\nCORRELATION WITH BILL TOTAL:")
print(correlation)


# Membership analysis
print("\nMEMBERSHIP ANALYSIS:")
print(members)


print("\nTODO 31 COMPLETED SUCCESSFULLY!")

# %%
 # ---- d4_chart (Data Visualization) ----
 # TODO 32:
 # Chart 4: Pie chart.
 # Share of bills by payment_mode.
 # Save as charts/fig4_payment.png.

payment_counts = bills["payment_mode"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    payment_counts,
    labels=payment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Share of Bills by Payment Mode")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "fig4_payment.png")
)

plt.close()

print("TODO 32 COMPLETED SUCCESSFULLY!")


# %%
 # ---- d4_regression (AIML) : predict the bill total ----
 # TODO 33:
 # Use LinearRegression to predict bill_total from:
 # items, member, age and weekend.
 #
 # Use train_test_split:
 # test_size = 0.25
 # random_state = 42
 #
 # Declare:
 # r2 = R-squared score
 # error = mean absolute error
 # guess = MAE when always predicting the training average.
 #
 # Print all three values.

# ---- d4_regression (AIML) ----
# TODO 33: Predict the bill total

# Select features
X = bills[["items", "member", "age", "weekend"]]

# Select target
y = bills["bill_total"]

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Calculate R-squared
r2 = r2_score(y_test, y_pred)

# Calculate MAE
error = mean_absolute_error(y_test, y_pred)

# Baseline prediction using training average
guess = mean_absolute_error(
    y_test,
    [y_train.mean()] * len(y_test)
)

# Print results
print("R-squared:", r2)
print("Mean Absolute Error:", error)
print("Baseline MAE:", guess)

print("TODO 33 COMPLETED SUCCESSFULLY!")


# %%
 # ---- d4_classification (AIML) : predict payment type ----
 # TODO 34:
 # Predict digital payment:
 # 1 = UPI or Card
 # 0 = Cash
 #
 # Features:
 # age, bill_total and member.
 #
 # Use DecisionTreeClassifier:
 # max_depth = 3
 # random_state = 42
 #
 # Use the same train/test split.
 # Declare and print:
 # acc = accuracy
 # baseline = majority-class accuracy
 # confusion matrix.
 # ---- d4_decision_tree ----

# Convert payment mode into binary values
bills["digital"] = bills["payment_mode"].isin(["UPI", "Card"]).astype(int)

# Select input features and target
X = bills[["age", "bill_total", "member"]]
y = bills["digital"]

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Train Decision Tree model
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
acc = accuracy_score(y_test, y_pred)

# Baseline: always predict the majority class
majority = y_train.mode()[0]
baseline = accuracy_score(y_test, [majority] * len(y_test))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("Model Accuracy:", acc)
print("Baseline Accuracy:", baseline)
print("Confusion Matrix:")
print(cm)

print("TODO 34 COMPLETED SUCCESSFULLY!")

# %%
 # ---- d4_clustering (AIML) : customer groups ----
 # TODO 35:
 # For each customer, calculate:
 # visits = distinct bills
 # spent = total amount spent
 #
 # Scale the values using StandardScaler.
 # Use KMeans:
 # n_clusters = 3
 # n_init = 10
 # random_state = 42
 #
 # Print the number of customers, average visits
 # and average spending for each cluster.
 # ---- d4_clustering (AIML) : customer groups ----

customer_data = (
    full.groupby("customer_id")
    .agg(
        visits=("bill_id", "nunique"),
        spent=("total_amount", "sum")
    )
    .reset_index()
)

print(customer_data.head())

features = customer_data[["visits", "spent"]]

scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

kmeans = KMeans(
    n_clusters=3,
    n_init=10,
    random_state=42
)

customer_data["cluster"] = kmeans.fit_predict(scaled_features)

cluster_summary = (
    customer_data.groupby("cluster")
    .agg(
        customers=("customer_id", "count"), 
        average_visits=("visits", "mean"),
        average_spending=("spent", "mean")
    )
)

print("NUMBER OF CUSTOMERS:", len(customer_data))
print("\nCLUSTER SUMMARY:")
print(cluster_summary)

print("TODO 35 COMPLETED SUCCESSFULLY!")
# %%
 # ---- d4_prompt (GenAI) : the 5-part prompt ----
 # TODO 36:
 # Write the function mask_text(text).
 # Replace every 10-digit phone number with XXXXXXXXXX.
# ---- d4_prompt (GenAI) : the 5-part prompt ----

# TODO 36: Mask phone numbers

import re

def mask_text(text):
    return re.sub(r'\b\d{10}\b', 'XXXXXXXXXX', str(text))


# Testing the function
sample_text = "Contact me at 9876543210 or 9123456780 for details."

masked_text = mask_text(sample_text)

print("Original Text:")
print(sample_text)

print("\nMasked Text:")
print(masked_text)

print("TODO 36 COMPLETED SUCCESSFULLY!")
# TODO 37:
 # Write the function build_prompt(role, task, context, data,
 # output_format, limits).
 #
 # Return a prompt with the labelled sections:
 # ROLE, TASK, CONTEXT, DATA, FORMAT and LIMITS.
# TODO 37: Build a structured GenAI prompt

def build_prompt(role, task, context, data, output_format, limits):

    prompt = f"""
ROLE:
{role}

TASK:
{task}

CONTEXT:
{context}

DATA:
{data}

FORMAT:
{output_format}

LIMITS:
{limits}
"""

    return prompt


# Testing the function
sample_prompt = build_prompt(
    role="You are a customer feedback analyst.",
    task="Identify the major customer complaints.",
    context="You are analysing reviews from a grocery store.",
    data="Delivery delays, product quality, pricing issues.",
    output_format="Return the top 3 complaints as bullet points.",
    limits="Use only the given data. Do not invent information."
)

print(sample_prompt)

print("TODO 37 COMPLETED SUCCESSFULLY!")
# TODO 38:
 # Declare safe_reviews.
 # Mask all review text using mask_text.
 #
 # Build a prompt for:
 # "Find the top 3 customer complaints."
 #
 # Use the first 12 safe reviews.
 # Print the prompt.
 #
 # In class:
 # Compare this prompt with the one-line prompt:
 # "Summarize these reviews."
 #
 # Then add two examples (few-shot prompting) and
 # observe how the response format changes.
 # ---- d4_prompt (GenAI) ----

# TODO 38: Safe review analysis

# ---- Step 1: Create a safe copy of reviews ----

safe_reviews = reviews.copy()


# ---- Step 2: Mask customer review text ----

safe_reviews["review_text"] = (
    safe_reviews["review_text"]
    .fillna("")
    .apply(mask_text)
)


# ---- Step 3: Prepare the complete review dataset ----

# Extract all customer ratings
rating_data = safe_reviews["rating"].tolist()

# Extract all customer review texts
review_data = "\n".join(
    safe_reviews["review_text"].tolist()
)


# ---- Step 4: Build structured AI prompt ----

review_prompt = build_prompt(

    role="You are a customer feedback analyst.",

    task="""
    Analyse the complete FreshMart customer review dataset.

    Find the following three results:

    1. UNHAPPY CUSTOMERS:
       Calculate the percentage of unhappy customers.
       Ratings 1 and 2 are considered unhappy.
       Use the rating column.

    2. DELIVERY COMPLAINTS:
       Count reviews containing the keywords:
       'deliver' or 'late'.
       Use the review_text column.

    3. STOCK COMPLAINTS:
       Count reviews containing the keywords:
       'stock', 'available' or 'empty'.
       Use the review_text column.
    """,

    context="""
    You are analysing customer feedback from FreshMart
    Grocery Store.

    The dataset contains customer ratings and written
    customer reviews.
    """,

    data=f"""
    CUSTOMER RATINGS:
    {rating_data}

    CUSTOMER REVIEW TEXT:
    {review_data}
    """,

    output_format="""
    Return the results in this exact format:

    1. Unhappy Customers: XX%

    2. Delivery Complaints: XX reviews

    3. Stock Complaints: XX reviews

    Briefly explain how you identified each result.
    """,

    limits="""
    Use the complete dataset.

    Use the rating column only for unhappy customers.

    Use the review_text column for delivery and stock
    keyword matching.

    Count each review only once per complaint category,
    even if multiple matching keywords appear.

    Use case-insensitive keyword matching.

    Do not invent percentages, complaint counts or facts.
    """
)



# ---- Step 6: Prepare simulated API request ----

request_payload = {
    "role": "user",
    "prompt": review_prompt
}



# ---- Step 7: Store AI-generated response ----

# This is the response obtained for the supplied dataset.
# In this project, the response is entered manually.

simulated_api_response = {
    "status": "success",
    "source": "Manual ChatGPT response",

    "response": """
    CUSTOMER FEEDBACK ANALYSIS

    1. Unhappy Customers: 15%

    2. Delivery Complaints: 0 reviews

    3. Stock Complaints: 2 reviews

    Explanation:

    - 15% of customers gave ratings of 1 or 2.
    - No reviews matched the delivery keywords
      'deliver' or 'late'.
    - Two reviews matched the stock keywords
      'stock', 'available' or 'empty'.

    These results are based on the supplied
    FreshMart customer review dataset.
    """
}


# ---- Step 8: Extract and display AI response ----

ai_response = simulated_api_response["response"]

print("\nAI-GENERATED RESULTS")
print("====================")

print("Status:", simulated_api_response["status"])
print("Source:", simulated_api_response["source"])
print('AI Response:',ai_response)

# ---- Step 9: Completion message ----

print("\nTODO 38 COMPLETED SUCCESSFULLY!")


# ======================================================================
# DAY 5 - Check the AI, final memo
# ======================================================================

# %%
# ---- d5_verify (GenAI) : never trust the AI blindly ----

# The AI answer to check:
# "Most customers (about 75%) are unhappy. Delivery is the top complaint, in 6 reviews."

# ======================================================================
# DAY 5 - TODO 39: VERIFY AI CLAIM USING PYTHON AND SIMULATED API
# ======================================================================

# ---- Step 1: Verify the AI's original claim using Python ----

# Original AI claim:
# "Most customers (about 75%) are unhappy.
#  Delivery is the top complaint, in 6 reviews."

# Calculate percentage of reviews rated 1 or 2
unhappy = (
    reviews["rating"].isin([1, 2]).mean() * 100
)

# Count reviews mentioning delivery or late
delivery = reviews["review_text"].str.contains(
    r"deliver|late",
    case=False,
    na=False
).sum()

# Count reviews mentioning stock, available or empty
stock = reviews["review_text"].str.contains(
    r"stock|available|empty",
    case=False,
    na=False
).sum()


# ---- Step 2: Print verified Python results ----

print("VERIFIED PYTHON RESULTS")
print("=======================")

print("Unhappy reviews (%):", unhappy)
print("Delivery complaints:", delivery)
print("Stock complaints:", stock)


# ---- Compare AI results with Python results ----

print("\nMANUAL VERIFICATION USING PYTHON")
print("================================")

print("These results are independently calculated using Python.")
print("We will compare them with the AI-generated analysis.")

# AI-generated results from TODO 38
ai_unhappy = 15.0
ai_delivery = 0
ai_stock = 2

print("\nAI-GENERATED RESULTS")
print("====================")
print("Unhappy reviews (%):", ai_unhappy)
print("Delivery complaints:", ai_delivery)
print("Stock complaints:", ai_stock)

print("\nPYTHON-VERIFIED RESULTS")
print("=======================")
print("Unhappy reviews (%):", unhappy)
print("Delivery complaints:", delivery)
print("Stock complaints:", stock)

# Compare each result
print("\nCROSS-VERIFICATION")
print("==================")

print(
    "Unhappy reviews:",
    "CORRECT" if ai_unhappy == unhappy else "INCORRECT"
)

print(
    "Delivery complaints:",
    "CORRECT" if ai_delivery == delivery else "INCORRECT"
)

print(
    "Stock complaints:",
    "CORRECT" if ai_stock == stock else "INCORRECT"
)

# Overall verification
if (
    ai_unhappy == unhappy
    and ai_delivery == delivery
    and ai_stock == stock
):
    print("\nCONCLUSION: AI results are CORRECT.")
else:
    print("\nCONCLUSION: AI results contain INCORRECT values.")

print("AI results were cross-verified using Python.")
print("\nTODO 39 COMPLETED SUCCESSFULLY!")


# %%
# ---- d5_memo (Final delivery) ----

# TODO 40: Declare low (products below their reorder level, lowest stock first)
# and months (the 3 busiest month names).
# ---- d5_memo (Final delivery) ----


# ---- d5_business_analysis (GenAI) ----

# TODO 40: Find low-stock products and three busiest months

# Step 1: Identify products below their reorder level
low = (
    products[
        products["stock_qty"] < products["reorder_level"]
    ]
    .sort_values("stock_qty", ascending=True)
)

# Step 2: Find the three busiest months
monthly_bills = (
    full.groupby("month")["bill_id"]
    .nunique()
    .sort_values(ascending=False)
)

months = monthly_bills.head(3).index.tolist()

# Step 3: Print verified Python results
print("LOW STOCK PRODUCTS:")
print(
    low[["product_name", "stock_qty", "reorder_level"]]
)

print("\nTHREE BUSIEST MONTHS:")
print(months)


# ---- d5_ai_business_request ----

# Step 4: Prepare the AI prompt
business_prompt = f"""
You are a grocery store business analyst.

Analyse the following verified FreshMart results.

LOW STOCK PRODUCTS:
{low[["product_name", "stock_qty", "reorder_level"]].to_string(index=False)}

THREE BUSIEST MONTHS:
{months}

Provide recommendations for:
1. Inventory management.
2. Staff planning.
3. Business improvement.

Use only the supplied results.
Do not invent products, numbers or facts.
"""

print("\nAI BUSINESS REQUEST:")
print(business_prompt)


# ---- d5_simulated_business_api ----

# Step 5: Prepare a simulated API request
business_request_payload = {
    "role": "user",
    "prompt": business_prompt
}

print("\nSIMULATED API REQUEST:")
print(business_request_payload)


# Step 6: Store the response generated externally by ChatGPT
# Copy the actual response from ChatGPT into this dictionary.

simulated_business_api_response = {
    "status": "success",
    "source": "Manual ChatGPT response",
    "response": """
FreshMart Business Analysis and Recommendations

1. Inventory Management
The low-stock products list is empty, which means no products
were identified as being below their reorder levels.
Continue monitoring stock quantities regularly.

2. Staff Planning
The three busiest months are April, March, and May.
Plan staff availability according to business activity.

3. Business Improvement
Focus on maintaining product availability during busy months.
Monitor monthly business activity and review inventory regularly.

Overall Conclusion:
FreshMart has no products currently identified as low stock.
March, April, and May are the three busiest months.
The store should maintain effective inventory monitoring
and plan staff availability around these busy periods.
"""
}

print("\nTODO 40 COMPLETED SUCCESSFULLY!")

# TODO 41: Declare memo and write it to output/owner_memo.txt (also print it).
# It contains:
#
# - the revenue you can trust (pandas_total) from how many bills;
# the total in the owner's sheet (raw_total)
#
# - Decision 1: ORDER TODAY - the products in low with their stock
#
# - Decision 2: STAFF THE WEEKEND - weekend_share and the busiest months
#
# - Decision 3: GROW MEMBERS - visits per member against non-member
#
# - one line: the bill estimator (error) and the cash / digital guess (acc)
# are hints, not facts
# ---- d5_memo (Final delivery) ----

# Prepare low-stock decision
# ---- d5_memo (Final delivery) ----

# Prepare low-stock decision
# TODO 41
if low.empty:
    order_text = "No products are currently below their reorder level."
else:
    order_text = low[["product_name", "stock_qty", "reorder_level"]].to_string(index=False)

member_visits = members.loc["Yes", "bills_per_customer"]
nonmember_visits = members.loc["No", "bills_per_customer"]

memo = f"""
FRESHMART GROCERY STORE - OWNER MEMO
====================================

REVENUE SUMMARY
---------------
Trusted revenue (Pandas): Rs. {pandas_total:,.2f}
Number of bills: {bills["bill_id"].nunique()}
Owner's sheet total: Rs. {raw_total:,.2f}

DECISION 1: ORDER TODAY
-----------------------
{order_text}

DECISION 2: STAFF THE WEEKEND
-----------------------------
Weekend bill share: {weekend_share * 100:.2f}%
Three busiest months: {", ".join(months)}

DECISION 3: GROW MEMBERS                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        
------------------------
Average bills per member: {member_visits:.2f}
Average bills per non-member: {nonmember_visits:.2f}

DATA CLEANING
-------------
Duplicate sales removed: {len(sales) - len(sales_clean)}
Revenue removed by cleaning: Rs. {raw_total - pandas_total:,.2f}

TOP PERFORMERS
--------------
Top product: {top5.index[0]} (Rs. {top5.iloc[0]:,.0f})
Most profitable category: {profit_category.index[0]}
Digital payment share: {digital_share:.2%}

CUSTOMER FEEDBACK
-----------------
Average rating: {reviews['rating'].mean():.2f} / 5
Reviews rated 1-2: {unhappy:.1f}%

MODEL LIMITATIONS
-----------------
The bill estimator (MAE: Rs. {error:.2f}) and cash/digital
guess (accuracy: {acc * 100:.2f}%) are hints, not facts.
"""

OUTPUT_DIR = os.path.join(PROJECT_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

memo_path = os.path.join(OUTPUT_DIR, "owner_memo.txt")
with open(memo_path, "w", encoding="utf-8") as file:
    file.write(memo)

print(memo)
print("TODO 41 COMPLETED SUCCESSFULLY!")

# TODO 42: Final check - print for each of the 4 charts and
# output/owner_memo.txt whether the file exists (done / MISSING).
# TODO 42: Final check - print for each of the 4 charts and
# output/owner_memo.txt whether the file exists (done / MISSING).
#
# Show your trainer:
# the three totals line,
# the 4 charts
# and output/owner_memo.txt

CHART_FILES = [
    "fig1_category.png",
    "fig2_month.png",
    "fig3_weekday.png",
    "fig4_payment.png",
]

memo_path = os.path.join(PROJECT_DIR, "output", "owner_memo.txt")

checks = [os.path.join(PROJECT_DIR, "charts", name) for name in CHART_FILES]
checks.append(memo_path)

print("\nFINAL CHECK")
all_done = True
for path in checks:
    exists = os.path.exists(path)
    all_done = all_done and exists
    print(f"{os.path.basename(path)}: {'done' if exists else 'MISSING'}")

if all_done:
    print("TODO 42 COMPLETED SUCCESSFULLY!")
else:
    print("TODO 42: some files are MISSING - check the paths above.")
# Show your trainer:
# the three totals line,
# the 4 charts
# and output/owner_memo.txt
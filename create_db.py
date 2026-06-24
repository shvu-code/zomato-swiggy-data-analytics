import sqlite3
import random
import pandas as pd

# ==========================================
# 1. DATABASE CONNECTION SETUP
# ==========================================
conn = sqlite3.connect('zomato_data.db')
cursor = conn.cursor()

# ==========================================
# 2. DATABASE SCHEMA CREATION
# ==========================================
cursor.execute('''
CREATE TABLE IF NOT EXISTS ZomatoData (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    restaurant_name TEXT,
    online_order TEXT,
    book_table TEXT,
    rating REAL,
    votes INTEGER,
    location TEXT,
    rest_type TEXT,
    cuisines TEXT,
    approx_cost_two INTEGER
)
''')

# ==========================================
# 3. DATA REPOSITORY SEEDING
# ==========================================
restaurants = ["KFC", "McDonald's", "Barbeque Nation", "Truffles", "Dominos", "Pizza Hut", "Chai Point", "Social", "Paradise Biryani", "Empire Restaurant"]
locations = ["Indiranagar", "Koramangala", "Jayanagar", "MG Road", "Whitefield", "HSR Layout", "BTM Layout"]
cuisines_list = ["Fast Food", "North Indian", "South Indian", "Burgers", "Continental", "Biryani", "Desserts"]
rest_types = ["Quick Bites", "Casual Dining", "Café", "Pub, Bar", "Delivery Only"]

print("Initializing data generation process...")

# ==========================================
# 4. DATA GENERATION LOOP (500 RECORDS)
# ==========================================
for _ in range(500):
    name = random.choice(restaurants)
    online = random.choice(["Yes", "No"])
    book = random.choice(["Yes", "No"])
    rate = round(random.uniform(3.2, 4.9), 1)
    votes = random.randint(20, 1500)
    loc = random.choice(locations)
    rtype = random.choice(rest_types)
    cuisine = random.choice(cuisines_list)
    cost = random.randint(150, 1800)
    
    cursor.execute('''
    INSERT INTO ZomatoData (restaurant_name, online_order, book_table, rating, votes, location, rest_type, cuisines, approx_cost_two)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (name, online, book, rate, votes, loc, rtype, cuisine, cost))

conn.commit()
conn.close()

# ==========================================
# 5. DATA EXTRACTION FOR POWER BI
# ==========================================
conn = sqlite3.connect('zomato_data.db')
df = pd.read_sql_query("SELECT * FROM ZomatoData", conn)
df.to_csv('zomato_powerbi_ready.csv', index=False)
conn.close()

# ==========================================
# 6. SYSTEM STATUS LOGS
# ==========================================
print("\n" + "="*50)
print("🚀 PROJECT SETUP COMPLETED SUCCESSFULLY!")
print("="*50)
print("📊 SQL Database: 'zomato_data.db' generated successfully.")
print("📈 Power BI Data: 'zomato_powerbi_ready.csv' exported successfully.")
print("="*50 + "\n")
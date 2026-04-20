import pandas as pd
import random
from datetime import datetime, timedelta

# Create sample data
dates = pd.date_range(start="2022-01-01", end="2023-12-31")
data = []

for i in range(500):
    date = random.choice(dates)
    sales = random.randint(500, 5000)
    profit = sales * random.uniform(0.1, 0.3)
    category = random.choice(["Electronics","Clothing","Furniture"])
    
    data.append([date, sales, profit, category])

df = pd.DataFrame(data, columns=["Date","Sales","Profit","Category"])

df.to_excel("Ecommerce_Dashboard_Data.xlsx", index=False)
print("Dataset created!")
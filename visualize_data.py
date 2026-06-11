import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Sample Business Data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [20000, 25000, 30000, 28000, 35000, 40000]
customers = [120, 150, 180, 170, 200, 220]

# 1. Line Chart - Sales Trend
plt.figure(figsize=(6,4))
plt.plot(months, sales, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# 2. Bar Chart - Customer Growth
plt.figure(figsize=(6,4))
plt.bar(months, customers)
plt.title("Customer Growth")
plt.xlabel("Month")
plt.ylabel("Customers")
plt.show()

# 3. Pie Chart - Sales Distribution
categories = ['Electronics', 'Fashion', 'Grocery']
revenue = [45, 30, 25]

plt.figure(figsize=(5,5))
plt.pie(revenue, labels=categories, autopct='%1.1f%%')
plt.title("Revenue Distribution")
plt.show()

# 4. Scatter Plot
marketing = [5, 8, 10, 12, 15, 18]

plt.figure(figsize=(6,4))
plt.scatter(marketing, sales)
plt.title("Marketing Spend vs Sales")
plt.xlabel("Marketing Spend")
plt.ylabel("Sales")
plt.show()
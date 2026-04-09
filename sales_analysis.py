# sales_analysis.py

import pandas as pd

# Sample data: sales of products
data = {
    "Product": ["Laptop", "Phone", "Tablet", "Monitor"],
    "Sales": [120, 300, 150, 90],
    "Price": [1000, 500, 300, 200]
}

df = pd.DataFrame(data)

# Calculate total revenue
df["Revenue"] = df["Sales"] * df["Price"]

# Print basic analysis
print("Sales Data:")
print(df)
print("\nTotal Revenue:", df["Revenue"].sum())
print("Average Revenue per Product:", df["Revenue"].mean())

import streamlit as st
import pandas as pd
import mysql.connector

# Database Connection
db = mysql.connector.connect(
   host="127.0.0.1",
    user="root",
    password="shreya",
    database="ecommerce"
)

query = """
SELECT Product_Category,
SUM(Price * Quantity) AS Sales
FROM customers
GROUP BY Product_Category
"""

df = pd.read_sql(query, db)

st.title("Ecommerce Sales Dashboard")

st.subheader("Sales by Product Category")

st.bar_chart(df.set_index("Product_Category"))
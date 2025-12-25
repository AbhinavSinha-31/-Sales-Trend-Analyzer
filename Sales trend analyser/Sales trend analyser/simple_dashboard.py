import streamlit as st
st.write("HELLO FROM STREAMLIT")
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Trend Analyzer", layout="wide")
st.title("📊 Sales Trend Analyzer (Simple Version)")

data = [
    {"product": "Product A", "day_type": "Weekday", "quantity": 10},
    {"product": "Product A", "day_type": "Weekend", "quantity": 55},
    {"product": "Product B", "day_type": "Weekday", "quantity": 8},
    {"product": "Product B", "day_type": "Weekend", "quantity": 42},
    {"product": "Product C", "day_type": "Weekday", "quantity": 5},
    {"product": "Product C", "day_type": "Weekend", "quantity": 30},
]

df = pd.DataFrame(data)

fig = px.bar(
    df,
    x="product",
    y="quantity",
    color="day_type",
    barmode="group",
    title="Weekend vs Weekday Sales"
)

st.plotly_chart(fig, use_container_width=True)
st.dataframe(df)

from fastapi import FastAPI
import pandas as pd
from sqlalchemy import create_engine

app = FastAPI(title="Sales Trend Analyzer API")

# SQLite database
engine = create_engine("sqlite:///sales.db")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/analysis")
def analysis():
    df = pd.read_sql(
        "SELECT * FROM sales",
        engine,
        parse_dates=["date"]
    )

    if df.empty:
        return []

    df["is_weekend"] = df["date"].dt.weekday >= 5
    df["revenue"] = df["quantity"] * df["price"]

    result = (
        df.groupby(["product", "is_weekend"], as_index=False)
        .agg(
            quantity=("quantity", "sum"),
            revenue=("revenue", "sum")
        )
    )

    return result.to_dict(orient="records")


import pandas as pd
import streamlit as st


def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df.drop_duplicates()
    df = df.dropna(subset=["date", "units", "sku"])
    # Unidades negativas no son ventas válidas. Hoy no hay ninguna en el CSV,
    # pero la regla protege cargas futuras.
    df = df[df["units"] >= 0]
    return df


@st.cache_data
def load_sales(path):
    df = pd.read_csv(path, parse_dates=["date"])
    return clean_sales(df)

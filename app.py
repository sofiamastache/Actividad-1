"""Sales Explorer (Actividad 2): app.py solo conecta las piezas.

La carga y limpieza de datos vive en data/loaders.py y las gráficas en components/charts.py.
Correr con:   streamlit run app.py
"""
from pathlib import Path

import streamlit as st

from components.charts import daily_units_chart, top_skus_chart
from data.loaders import load_sales

DATA = Path(__file__).parent / "sales_daily.csv"

st.set_page_config(page_title="Sales Explorer", layout="wide")
st.title("Sales Explorer")

df = load_sales(DATA)

# Filtros en la barra lateral (cada widget con su propia key)
regions = sorted(df["region"].unique())
categories = sorted(df["category"].unique())
select_regions = st.sidebar.multiselect("Region", regions, default=regions, key="region_filter")
select_category = st.sidebar.multiselect("Category", categories, default=categories, key="category_filter")
df = df[df["region"].isin(select_regions) & df["category"].isin(select_category)]

# Selección vacía: avisar y detener la app
if df.empty:
    st.warning("Advertencia: no se encontraron datos para los filtros seleccionados.")
    st.stop()

# KPIs
total_units = df["units"].sum()
revenue_total = df["revenue"].sum()
num_sku = df["sku"].nunique()
c1, c2, c3 = st.columns(3)
c1.metric("Total units", f"{total_units:,}")
c2.metric("Revenue", f"${revenue_total:,.0f}")
c3.metric("# SKUs", f"{num_sku:,}")

# Gráficas
st.plotly_chart(daily_units_chart(df), width="stretch")
st.plotly_chart(top_skus_chart(df), width="stretch")

with st.expander("Ver datos filtrados"):
    st.dataframe(df)

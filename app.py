import pandas as pd
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl", layout="wide")
st.title("Zippto Night Owl: since 28 Sep 2026")

df = pd.read_csv("dashboard.csv", parse_dates=["date"])
cities = st.multiselect("City", sorted(df.city.unique()), default=sorted(df.city.unique()))
df = df[df.city.isin(cities)]
if df.empty:
    st.stop()

g = df.groupby("period")[["orders","gmv","refund","cm","on_time"]].sum()
k = pd.DataFrame({
    "Orders": g.orders,
    "AOV (INR)": g.gmv / g.orders,
    "On-time %": g.on_time / g.orders * 100,
    "Refund %": g.refund / g.gmv * 100,
    "Margin per order (INR)": g.cm / g.orders,
})
st.dataframe(k.round(2), use_container_width=True)

st.subheader("Contribution margin per night order by city (INR)")
c = df[df.period == "night"].groupby("city")[["cm","orders"]].sum()
st.bar_chart(c.cm / c.orders)

st.subheader("Weekly orders")
st.line_chart(df.pivot_table(index=pd.Grouper(key="date", freq="W"),
                             columns="period", values="orders", aggfunc="sum"))

import pandas as pd, plotly.express as px, streamlit as st
from utils.data_loader import setup, daily, pick_district, download

setup("Rainfall Analytics")
s = pick_district(daily()).sort_values("Date")
lo, hi = s.Date.min().date(), s.Date.max().date()
period = st.date_input("Period", (pd.Timestamp("2023-01-01").date(), hi), lo, hi)
if len(period) != 2: st.stop()
s = s[s.Date.between(*map(pd.Timestamp, period))]
if s.empty: st.warning("No data in this period."); st.stop()
full = s.set_index("Date").Area_Weighted_Rainfall_mm.reindex(pd.date_range(*period))
st.metric("Missing days in period", int(full.isna().sum()))
t1, t2, t3, t4 = st.tabs(["Daily + trend","Monthly","Annual","Antecedent"])
t1.plotly_chart(px.line(pd.DataFrame({"Daily mm": full, "30-day mean": full.rolling(30, min_periods=20).mean()})))
for tab, freq in ((t2, "MS"), (t3, "YS")):
    x = full.resample(freq).agg(["sum","count","size"])
    x["mm"] = x["sum"].where(x["count"] > 0); x["coverage_%"] = 100 * x["count"] / x["size"]
    tab.plotly_chart(px.bar(x, y="mm", hover_data=["coverage_%"])); tab.caption("Totals for partly covered periods are incomplete; hover for coverage.")
cols = [f"Rainfall_Antecedent_{n}D_mm" for n in (1,3,7,14,30)]
t4.plotly_chart(px.line(s, x="Date", y=cols))
download(s.drop(columns="PU_Label"), "district_rainfall.csv")

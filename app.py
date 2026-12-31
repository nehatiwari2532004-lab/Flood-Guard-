import plotly.express as px, streamlit as st
from utils.data_loader import setup, daily, ranked, find

setup("🌊 FloodGuard India")
st.subheader("Intelligent Rainfall Monitoring and District-Level Flood Risk Assessment")
d = daily(); latest = d.Date.max(); r = ranked(latest)
inv = find("India_Flood_Inventory*.csv", "flood_inventory")
a, b, c = st.columns(3)
a.metric("Districts", d.LGD_District_Code.nunique())
b.metric("Rainfall period", f"{d.Date.min():%Y}–{latest:%Y}")
if inv:
    import pandas as pd
    c.metric("Recorded flood events", f"{pd.read_csv(inv).UEI.nunique():,}")
else:
    c.metric("Known-positive district-days", f"{int(d.PU_Label.sum()):,}")
e, f, g = st.columns(3)
e.metric(f"High / Very High on {latest:%d %b %Y}", int(r.Band.isin(["High","Very High"]).sum()))
f.metric("ML model", "Loaded ✅")
g.metric("Last data date", f"{latest:%d %b %Y}")
m = d.groupby(d.Date.dt.to_period("M")).Area_Weighted_Rainfall_mm.mean().rename("mm/day")
m = m.reindex(__import__("pandas").period_range(m.index.min(), m.index.max(), freq="M"))
st.plotly_chart(px.line(x=m.index.astype(str), y=m.values, title="Mean district rainfall by month (mm/day); breaks = missing data"))
st.info("Use the sidebar to open the map, rainfall analytics, ML ranking, flood history, reports and project notes.")

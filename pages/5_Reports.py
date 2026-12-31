import pandas as pd, streamlit as st
from config import ROOT
from utils.data_loader import setup, daily, ranked, pick_date, download

setup("Reports and Downloads")
d = daily()
rep = d.assign(Year=d.Date.dt.year).groupby(["LGD_State","LGD_District","Year"]).agg(Total_mm=("Area_Weighted_Rainfall_mm","sum"), Days_with_data=("Date","size")).reset_index()
st.write("District-wise annual rainfall"); download(rep, "rainfall_report.csv")
st.write("Known-positive flood district-days"); download(d[d.PU_Label == 1], "flood_positive_days.csv")
st.write("Risk ranking"); download(ranked(pick_date()), "risk_ranking.csv")
for f in sorted((ROOT / "reports").glob("*.txt")):
    st.download_button(f"Download {f.name}", f.read_bytes(), f.name)
st.caption("Batch prediction results are downloaded from the ML Flood Prediction page.")

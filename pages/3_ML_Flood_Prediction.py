import pandas as pd, plotly.express as px, streamlit as st
from utils.data_loader import setup, ranked, pick_date, pick_district, download
from utils.model_utils import rank, importance
from utils.validation import validate, NEEDED

setup("ML Flood Risk Ranking")
st.info("Ranks district-days by similarity to days followed by a recorded flood within 7 days. It is NOT a probability.")
date = pick_date(); row = pick_district(ranked(date)).iloc[0]
a, b, c = st.columns(3)
a.metric("Relative score", f"{row.Risk_Score:.3f}"); b.metric("Band", row.Band); c.metric("Percentile vs 2023", f"{row.Percentile_vs_2023:.1%}")
st.caption("Bands: Low ≤50th, Moderate ≤80th, High ≤95th, Very High above, against all 2023 scores. Data up to 2021 was used in training, so those scores are in-sample.")
st.dataframe(pd.DataFrame(row[NEEDED]).T.astype(str), hide_index=True)
st.plotly_chart(px.bar(importance().head(15).iloc[::-1], x="importance", y="feature", orientation="h", title="Feature importance (descriptive, not causal)"))
st.subheader("Batch scoring")
st.download_button("Template CSV", pd.DataFrame([row[NEEDED]]).to_csv(index=False), "template.csv")
up = st.file_uploader("Upload district-day features", "csv")
if up:
    try:
        df = pd.read_csv(up); errs = validate(df)
        if errs:
            for e in errs: st.error(e)
        else:
            out = rank(df); st.dataframe(out, hide_index=True); download(out, "predictions.csv")
    except Exception as ex:
        st.error(f"Could not read the file: {ex}")

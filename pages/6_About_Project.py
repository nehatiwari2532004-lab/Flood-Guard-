from utils.data_loader import setup, st
setup("About Project")
st.markdown("""**FloodGuard India** ranks districts by rainfall-based flood risk using a five-bag Positive-Unlabelled Random Forest (trained 2015–2021, validated 2022, tested 2023).

**Limitations:** relative ranking only; unlabelled days are not confirmed flood-free; February–December 2019 rainfall is missing; no live data feed; many boundary polygons have no model district and show grey; importance is not causation.

**Measured on 2023:** the model captures 43.3% of known positives in its top 10%; 7-day rainfall gets 42.4%, and a state-and-month average gets 49.7%. The model does not beat simple seasonality.""")

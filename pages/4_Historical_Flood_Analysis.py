import pandas as pd, plotly.express as px, streamlit as st
from utils.data_loader import setup, daily, find, download

setup("Historical Flood Analysis")
p = daily(); p = p[p.PU_Label == 1]
st.subheader("Known flood-positive district-days (from the ML dataset)")
st.caption("Each row is a district-day with a recorded flood within the following 7 days. These are not event counts.")
st.plotly_chart(px.bar(p.groupby(p.Date.dt.year).size(), title="By year (2019 rainfall is mostly missing)"))
st.plotly_chart(px.bar(p.LGD_State.value_counts().head(20), title="By state"))
st.plotly_chart(px.bar((p.LGD_District + ", " + p.LGD_State).value_counts().head(20), title="By district"))
st.subheader("Flood inventory and impact files")
files = {n: find(pat, "flood_inventory") for n, pat in [("Inventory","India_Flood_Inventory*.csv"),("Flooded area","District_FloodedArea*.csv"),("Impact","District_FloodImpact*.csv"),("DFSI","DFSI*.csv")]}
for name, f in files.items():
    up = st.file_uploader(f"{name} CSV", "csv", key=name); src = up or f
    if not src: st.warning(f"{name}: not supplied, so this analysis is skipped."); continue
    df = pd.read_csv(src, encoding_errors="replace")
    st.write(f"**{name}**: {len(df):,} rows"); st.dataframe(df.head(500)); download(df, f"{name}.csv", f"Download {name}")
    if name == "Inventory" and {"UEI","Start Date","State"} <= set(df.columns):
        e = df.drop_duplicates("UEI")
        st.metric("Unique events", len(e))
        y = pd.to_datetime(e["Start Date"], errors="coerce", dayfirst=True, format="mixed").dt.year
        st.plotly_chart(px.bar(y.value_counts().sort_index(), title="Events per year"))
        st.plotly_chart(px.bar(e.State.dropna().str.split(",").explode().str.strip().value_counts().head(20), title="Events by state"))

st.subheader("District impact and flooded area (as recorded in your files)")
for pat, cols in [("District_FloodImpact*.csv", ["Human_fatality","Human_injured","Population"]), ("District_FloodedArea*.csv", ["Corrected_Percent_Flooded_Area"])]:
    f = find(pat, "flood_inventory")
    if f:
        t = pd.read_csv(f)
        for c in cols:
            x = t.assign(v=pd.to_numeric(t[c], errors="coerce")).nlargest(15, "v")
            st.plotly_chart(px.bar(x, x="Dist_Name", y="v", title=f"Top 15 districts: {c}", labels={"v": c}))

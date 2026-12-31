import tempfile
from pathlib import Path
import streamlit as st
from utils.data_loader import setup, ranked, pick_date, find, download
from utils.mapping import read_boundaries, risk_map

setup("India Flood Map")
r = ranked(pick_date())
states = st.multiselect("Filter states", sorted(r.LGD_State.unique()))
if states: r = r[r.LGD_State.isin(states)]
path = find("*.gpkg", "boundaries") or find("*.kmz", "boundaries") or find("*.geojson", "boundaries")
up = st.file_uploader("Or upload district boundaries (GPKG, KMZ, GeoJSON)", ["gpkg","kmz","geojson"])
if up:
    path = Path(tempfile.mkdtemp()) / ("boundary" + Path(up.name).suffix.lower()); path.write_bytes(up.getvalue())
if not path:
    st.warning("No boundary file found. Add yours to data/boundaries/ or upload it above. The ranking table below still works.")
else:
    try:
        g = read_boundaries(path)
        cols = [c for c in g.columns if c != "geometry"]
        guess = cols.index("dtcode") if "dtcode" in cols else next((i for i,c in enumerate(cols) if "lgd" in c.lower() and ("dist" in c.lower() or "code" in c.lower())), 0)
        col = st.selectbox("Column holding the LGD district code", cols, guess)
        if states:
            codes = set(r.LGD_District_Code.astype(int).astype(str))
            g = g[g[col].astype(str).str.replace(r"\.0$","",regex=True).isin(codes)]
        fig, n = risk_map(g, col, r)
        st.caption(f"{n} of {len(g)} polygons matched by district code. Grey = no match.")
        st.plotly_chart(fig)
    except Exception as ex:
        st.error(f"Could not draw the map: {ex}")
cols = ["LGD_District","LGD_State","Area_Weighted_Rainfall_mm","Risk_Score","Band"]
st.subheader("District ranking"); st.dataframe(r[cols], hide_index=True); download(r[cols], "district_ranking.csv")

import json, tempfile, zipfile
from pathlib import Path
import geopandas as gpd, plotly.express as px

COLORS = {"Low":"#2e7d32","Moderate":"#fbc02d","High":"#ef6c00","Very High":"#c62828","No data":"#607d8b"}

def read_boundaries(path):
    path = Path(path)
    if path.suffix.lower() == ".kmz":
        tmp = Path(tempfile.mkdtemp())
        with zipfile.ZipFile(path) as z:
            name = next(n for n in z.namelist() if n.lower().endswith(".kml"))
            (tmp / "doc.kml").write_bytes(z.read(name))
        path = tmp / "doc.kml"
    g = gpd.read_file(path)
    if g.crs is None: raise ValueError("Boundary file has no coordinate reference system.")
    g = g.to_crs(4326); g = g[g.geometry.notna()].copy()
    g["geometry"] = g.geometry.make_valid().simplify(0.01)
    return g

def risk_map(g, code_col, ranks):
    g = g.copy()
    g["code"] = g[code_col].astype(str).str.replace(r"\.0$", "", regex=True).str.strip()
    r = ranks.assign(code=ranks.LGD_District_Code.astype(int).astype(str))
    m = g[["code","geometry"] + [c for c in ("district",) if c in g]].merge(r.drop_duplicates("code"), on="code", how="left").reset_index(drop=True)
    m["Band"] = m.Band.fillna("No data")
    if "district" in m: m["LGD_District"] = m.LGD_District.fillna(m.district)
    fig = px.choropleth(m, geojson=json.loads(m.geometry.to_json()), locations=m.index, color="Band",
        color_discrete_map=COLORS, hover_name="LGD_District",
        hover_data=["LGD_State","Area_Weighted_Rainfall_mm","Risk_Score"])
    fig.update_geos(fitbounds="locations", visible=False); fig.update_layout(height=700, margin=dict(l=0,r=0,t=0,b=0))
    return fig, int((m.Band != "No data").sum())

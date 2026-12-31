import numpy as np, pandas as pd
from utils.model_utils import load_bundle
NEEDED = ["Date","LGD_State","Area_Weighted_Rainfall_mm","Valid_Rainfall_Area_Percent","Date_Gap_Days"] + [f"Rainfall_Antecedent_{n}D_mm" for n in (1,3,7,14,30)]

def validate(df):
    """Return a list of problems; empty means the file can be scored."""
    miss = [c for c in NEEDED if c not in df.columns]
    if miss: return ["Missing columns: " + ", ".join(miss)]
    if df.empty: return ["The file has no rows."]
    errs = []
    if pd.to_datetime(df.Date, errors="coerce").isna().any(): errs.append("Some dates are invalid or blank.")
    for c in NEEDED[2:]:
        v = pd.to_numeric(df[c], errors="coerce")
        if v.isna().any() or not np.isfinite(v).all() or (v < 0).any(): errs.append(f"{c}: values must be finite, non-negative numbers.")
    known = set(load_bundle()["models"][0].named_steps["prep"].named_transformers_["cat"].named_steps["onehot"].categories_[0])
    bad = sorted(set(df.LGD_State.astype(str)) - known)
    if bad: errs.append("Unknown states: " + ", ".join(bad[:5]))
    return errs

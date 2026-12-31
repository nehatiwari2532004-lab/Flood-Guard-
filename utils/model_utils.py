from functools import lru_cache
import joblib, numpy as np, pandas as pd
from config import MODEL, REF

@lru_cache(maxsize=1)
def load_bundle():
    return joblib.load(MODEL)

def prepare(df):
    f = df.copy(); d = pd.to_datetime(f["Date"])
    for name, v, p in (("Month", d.dt.month, 12), ("DOY", d.dt.dayofyear, 365.25)):
        f[f"{name}_sin"] = np.sin(2*np.pi*v/p); f[f"{name}_cos"] = np.cos(2*np.pi*v/p)
    return f

def score(df):
    b = load_bundle(); x = prepare(df)[b["feature_columns"]]
    return np.mean([m.predict_proba(x)[:, 1] for m in b["models"]], axis=0)

def rank(df):
    """Bands are relative to the fixed 2023 score distribution, so one row is not automatically 'Very High'."""
    out = df.copy(); out["Risk_Score"] = score(df); ref = np.load(REF)
    out["Percentile_vs_2023"] = np.searchsorted(ref, out.Risk_Score.astype("float32"), side="right") / len(ref)
    out["Band"] = pd.cut(out.Percentile_vs_2023, [-1, .5, .8, .95, 2], labels=["Low","Moderate","High","Very High"]).astype(str)
    return out.sort_values("Risk_Score", ascending=False)

def importance():
    b = load_bundle()
    names = b["models"][0].named_steps["prep"].get_feature_names_out()
    imp = np.mean([m.named_steps["rf"].feature_importances_ for m in b["models"]], axis=0)
    return pd.DataFrame({"feature": names, "importance": imp}).sort_values("importance", ascending=False)

"""Independent re-check of the saved model. Usage: python verify_model.py development_dataset.csv [holdout.csv]"""
import sys, numpy as np, pandas as pd
from utils.model_utils import load_bundle, score
d = pd.read_csv(sys.argv[1], low_memory=False); d["Date"] = pd.to_datetime(d.Date)
out = ["FLOODGUARD INDIA - INDEPENDENT ML EVALUATION", "Label: PU_Label (known flood event within next 7 days). Unlabelled is NOT non-flood.",
 f"PU_Label equals Flood_Event_Within_Next_7D on every row: {d.PU_Label.fillna(0).eq(d.Flood_Event_Within_Next_7D.fillna(0)).all()}"]
for s, g in d.groupby("Split"): out.append(f"{s}: {len(g):,} rows, {int(g.PU_Label.sum()):,} known positives, {g.Date.min().date()} to {g.Date.max().date()}")
tr = d[d.Split == "Training"].assign(m=lambda x: x.Date.dt.month, y=lambda x: x.PU_Label.fillna(0))
clim = tr.groupby(["LGD_State", "m"]).y.mean()
for split in ["Validation", "Testing"]:
    g = d[d.Split == split].copy(); y = g.PU_Label.eq(1).to_numpy()
    rankers = {"Model": score(g), "7-day rainfall": g.Rainfall_Antecedent_7D_mm.to_numpy(),
      "State-month climatology": clim.reindex(pd.MultiIndex.from_arrays([g.LGD_State, g.Date.dt.month])).fillna(0).to_numpy()}
    out.append(f"\n{split}: known-positive recall (enrichment vs random)")
    for name, sc in rankers.items():
        order = np.argsort(-sc, kind="stable"); cells = []
        for f in (.01, .05, .10, .20):
            k = int(np.ceil(f * len(g))); r = y[order[:k]].sum() / y.sum(); cells.append(f"top {f:.0%}: {r:.1%} ({r/(k/len(g)):.2f}x)")
        out.append(f"  {name}: " + " | ".join(cells))
        pct = pd.Series(sc, index=g.index).groupby(g.Date).rank(ascending=False, pct=True)
        out.append(f"    same-day top 10% of districts: recall {y[pct.to_numpy() <= .10].sum()/y.sum():.1%}")
    if split == "Testing" and len(sys.argv) > 2:
        h = pd.read_csv(sys.argv[2], parse_dates=["Date"])
        m = g.assign(s=rankers["Model"]).merge(h, on=["LGD_District_Code", "Date"], suffixes=("", "_h"))
        out.append(f"\nReproduction of supplied holdout scores: {len(m):,}/{len(h):,} rows matched, max abs diff {np.abs(m.s - m.PU_Risk_Score).max():.2e}")
    if split == "Testing": again = score(g.head(5000)); load_bundle.cache_clear(); out.append(f"Reload parity (5,000 rows) max diff {np.abs(again - score(g.head(5000))).max():.2e}")
out += ["\nLIMITATIONS: scores are relative ranks, not probabilities; recall depends on inventory completeness; same-day rainfall is a model input; Feb-Dec 2019 rainfall is missing."]
print("\n".join(out)); open("reports/ML_Evaluation_Report.txt", "w").write("\n".join(out))
# compact app data
keep = ["LGD_District_Code","LGD_District","LGD_State","Date","Area_Weighted_Rainfall_mm","Valid_Rainfall_Area_Percent","Date_Gap_Days"] + [f"Rainfall_Antecedent_{n}D_mm" for n in (1,3,7,14,30)] + ["PU_Label"]
d[keep].to_parquet("data/reference/district_daily.parquet", compression="zstd", index=False)
t = d[d.Split == "Testing"]; np.save("models/reference_scores.npy", np.sort(score(t)).astype("float32"))

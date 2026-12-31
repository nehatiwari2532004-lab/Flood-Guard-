from pathlib import Path
ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "models" / "FloodGuard_PU_RandomForest_Model.joblib"
REF = ROOT / "models" / "reference_scores.npy"
DAILY = ROOT / "data" / "reference" / "district_daily.parquet"
TITLE = "FloodGuard India | Smart Flood Risk Monitoring System"

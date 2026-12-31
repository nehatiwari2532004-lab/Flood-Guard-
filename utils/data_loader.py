import pandas as pd, streamlit as st
from config import DAILY, ROOT, TITLE
from utils.model_utils import rank

def setup(header):
    st.set_page_config(page_title=TITLE, page_icon="🌊", layout="wide")
    st.title(header)
    st.caption("Historical relative risk ranking (data ends 2023). Not a live flood warning.")

@st.cache_data(show_spinner="Loading rainfall data…")
def daily():
    if not DAILY.exists():
        st.error(f"Missing {DAILY}. Run verify_model.py (see README)."); st.stop()
    return pd.read_parquet(DAILY)

@st.cache_data(show_spinner="Ranking districts…")
def ranked(date):
    d = daily(); return rank(d[d.Date == pd.Timestamp(date)])

def pick_date(key="date"):
    d = daily(); dates = d.Date.drop_duplicates().sort_values()
    default = pd.Timestamp("2023-08-23")
    v = st.date_input("Date", default, dates.iloc[0], dates.iloc[-1], key=key)
    if not (dates == pd.Timestamp(v)).any():
        st.warning("No data for this date (rainfall gap or warm-up window)."); st.stop()
    return v

def pick_district(d):
    a, b = st.columns(2)
    state = a.selectbox("State", sorted(d.LGD_State.unique()))
    sub = d[d.LGD_State == state]
    return sub[sub.LGD_District == b.selectbox("District", sorted(sub.LGD_District.unique()))]

def find(pattern, folder):
    hits = sorted((ROOT / "data" / folder).glob(pattern)); return hits[0] if hits else None

def download(df, name, label="Download CSV"):
    st.download_button(label, df.to_csv(index=False).encode(), name, "text/csv")

import pandas as pd
import streamlit as st
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "exam_data.csv"

@st.cache_data
def load_projects_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["StartDate"] = pd.to_datetime(df["StartDate"])
    return df

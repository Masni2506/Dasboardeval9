import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# =========================================================
# DASHBOARD ANALISIS BERLIAN - DATASET DIAMONDS (NIM GENAP)
# =========================================================

st.set_page_config(
    page_title="Gemstone Insights | Diamonds",
    page_icon="💎",
    layout="wide"
)

# Palet warna pink pastel
PINK = "#E85D9E"
DARK_PINK = "#A8326E"
LIGHT_PINK = "#FCE4EF"
PALE_PINK = "#FFF7FA"
MID_PINK = "#F4A7C5"
TEXT = "#63334B"
WHITE = "#FFFFFF"

st.markdown(
    f"""
    <style>
    .stApp {{ background: {PALE_PINK}; color: {TEXT}; }}
    [data-testid="stSidebar"] {{ background: {LIGHT_PINK}; }}
    h1, h2, h3 {{ color: {DARK_PINK} !important; }}
    p, label, span, div {{ }}
    [data-testid="stMetric"] {{
        background: {WHITE};
        border: 1px solid #F2B8D0;
        border-radius: 14px;
        padding: 15px 16px;
    }}
    [data-testid="stMetricLabel"] {{ color: {DARK_PINK} !important; }}
    [data-testid="stMetricValue"] {{ color: {TEXT} !important; }}
    div[data-testid="stDataFrame"] {{ border: 1px solid #F2B8D0; }}
    div.stButton > button {{
        background: {PINK}; color: white; border: 0; border-radius: 9px;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

sns.set_theme(style="whitegrid")

# Memuat dataset langsung dari sumber CSV
DATA_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/diamonds.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_URL)
    return data

try:
    df = load_data()
except Exception as error:
    st.error("Dataset tidak berhasil dimuat. Periksa koneksi internet lalu jalankan kembali aplikasi.")
    st.exception(error)
    st.stop()

# Judul dan pengantar
st.title("💎 GEMSTONE INSIGHTS")
st.markdown(
    "### Dashboard Eksplorasi Dataset Diamonds"
)
st.caption(
    "Evaluasi Praktikum 9 • Pengantar Sains Data • Dataset NIM Genap"
)
st.markdown(
    "Dashboard ini menyajikan ringkasan karakteristik berlian, distribusi harga, "
    "kualitas potongan, kejernihan, serta hubungan antarvariabel numerik."
)

# ---------------- FILTER SIDEBAR ----------------
st.sidebar.title("🎀 Pengaturan Tampilan")
st.sidebar.write("Gunakan filter berikut untuk memilih data berlian.")

cut_options = sorted(df["cut"].dropna().unique().tolist())
color_options = sorted(df["color"].dropna().unique().tolist())
clarity_options = sorted(df["clarity"].dropna().unique().tolist())

selected_cut = st.sidebar.multiselect(
    "Kualitas potongan (cut)", cut_options, default=cut_options
)
selected_color = st.sidebar.multiselect(
    "Warna berlian (color)", color_options, default=color_options
)
selected_clarity = st.sidebar.multiselect(
    "Kejernihan (clarity)", clarity_options, default=clarity_options
)





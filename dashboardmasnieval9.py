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
        background: {PINK}; 
        color: white; 
        border: 0; 
        border-radius: 9px;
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

price_min = int(df["price"].min())
price_max = int(df["price"].max())
selected_price = st.sidebar.slider(
    "Rentang harga (USD)",
    min_value=price_min,
    max_value=price_max,
    value=(price_min, price_max),
    step=100
)

carat_min = float(df["carat"].min())
carat_max = float(df["carat"].max())
selected_carat = st.sidebar.slider(
    "Rentang carat",
    min_value=carat_min,
    max_value=carat_max,
    value=(carat_min, carat_max),
    step=0.1
)

# Terapkan seluruh filter
filtered_df = df[
    df["cut"].isin(selected_cut)
    & df["color"].isin(selected_color)
    & df["clarity"].isin(selected_clarity)
    & df["price"].between(selected_price[0], selected_price[1])
    & df["carat"].between(selected_carat[0], selected_carat[1])
].copy()

# ---------------- RINGKASAN / KPI CARD ----------------
st.markdown("---")
st.subheader("📌 Ringkasan Data Berlian")

if filtered_df.empty:
    st.warning("Tidak ada data yang sesuai dengan pilihan filter. Silakan ubah filter.")
    st.stop()

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric("Jumlah Berlian", f"{len(filtered_df):,}")
kpi2.metric("Rata-rata Harga", f"${filtered_df['price'].mean():,.2f}")
kpi3.metric("Median Carat", f"{filtered_df['carat'].median():.2f}")
kpi4.metric("Rata-rata Depth", f"{filtered_df['depth'].mean():.2f}%")

st.caption(
    f"Menampilkan {len(filtered_df):,} dari {len(df):,} baris data "
    "berdasarkan filter yang dipilih."
)

# ---------------- VISUALISASI ----------------
st.markdown("---")
st.subheader("📊 Visualisasi Data")

# Boxplot
st.markdown("#### 1. Boxplot Harga Berlian Berdasarkan Warna")
fig1, ax1 = plt.subplots(figsize=(10, 5))
sns.boxplot(
    data=filtered_df, x="color", y="price",
    color=MID_PINK, ax=ax1
)
ax1.set_title("Sebaran Harga Berlian pada Setiap Kategori Warna")
ax1.set_xlabel("Warna Berlian")
ax1.set_ylabel("Harga (USD)")
ax1.set_facecolor(WHITE)
fig1.patch.set_facecolor(PALE_PINK)
st.pyplot(fig1)
plt.close(fig1)

# Barplot
st.markdown("#### 2. Barplot Median Harga Berdasarkan Kualitas Potongan")
median_price = (
    filtered_df.groupby("cut", observed=False)["price"]
    .median()
    .reindex(cut_options)
    .dropna()
)
fig2, ax2 = plt.subplots(figsize=(10, 5))
ax2.bar(
    median_price.index.astype(str),
    median_price.values,
    color=[PINK, MID_PINK, "#F7C6D9", DARK_PINK, "#EFAAC8"]
)
ax2.set_title("Median Harga Berlian Menurut Kualitas Potongan")
ax2.set_xlabel("Kualitas Potongan (Cut)")
ax2.set_ylabel("Median Harga (USD)")
ax2.set_facecolor(WHITE)
fig2.patch.set_facecolor(PALE_PINK)
st.pyplot(fig2)
plt.close(fig2)

# Pie chart
st.markdown("#### 3. Pie Chart Distribusi Kejernihan Berlian")
clarity_counts = filtered_df["clarity"].value_counts()
fig3, ax3 = plt.subplots(figsize=(8, 6))
pie_colors = sns.color_palette(
    [PINK, MID_PINK, "#F7C6D9", DARK_PINK, "#EFAAC8", "#F9DCE8", "#C85B91", "#F3B4CE"],
    n_colors=len(clarity_counts)
)
ax3.pie(
    clarity_counts.values,
    labels=clarity_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=pie_colors,
    wedgeprops={"edgecolor": WHITE, "linewidth": 1}
)
ax3.set_title("Persentase Berlian Berdasarkan Kejernihan")
fig3.patch.set_facecolor(PALE_PINK)
st.pyplot(fig3)
plt.close(fig3)

# Histogram
st.markdown("#### 4. Histogram Distribusi Berat Berlian (Carat)")
fig4, ax4 = plt.subplots(figsize=(10, 5))
ax4.hist(
    filtered_df["carat"],
    bins=30,
    color=MID_PINK,
    edgecolor=DARK_PINK,
    alpha=0.9
)
ax4.set_title("Distribusi Berat Berlian")
ax4.set_xlabel("Berat (Carat)")
ax4.set_ylabel("Frekuensi")
ax4.set_facecolor(WHITE)
fig4.patch.set_facecolor(PALE_PINK)
st.pyplot(fig4)
plt.close(fig4)

# Heatmap
st.markdown("#### 5. Heatmap Korelasi Antarvariabel Numerik")
numeric_columns = ["carat", "depth", "table", "price", "x", "y", "z"]
correlation = filtered_df[numeric_columns].corr()

fig5, ax5 = plt.subplots(figsize=(10, 7))
sns.heatmap(
    correlation,
    annot=True,
    cmap=sns.light_palette(DARK_PINK, as_cmap=True),
    fmt=".2f",
    linewidths=0.5,
    ax=ax5
)
ax5.set_title("Korelasi Antarvariabel Numerik pada Dataset Diamonds")
fig5.patch.set_facecolor(PALE_PINK)
st.pyplot(fig5)
plt.close(fig5)

# ---------------- TABEL DATASET ----------------
st.markdown("---")
st.subheader("🗂️ Tampilan Dataset")
st.write("Berikut data berlian setelah diterapkan filter.")

show_all_rows = st.checkbox("Tampilkan seluruh baris hasil filter", value=False)
if show_all_rows:
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
else:
    st.dataframe(
        filtered_df.head(20),
        use_container_width=True,
        hide_index=True
    )
    st.caption("Ditampilkan 20 baris pertama. Centang pilihan di atas untuk melihat seluruh baris.")

# ---------------- STATISTIK DESKRIPTIF ----------------
st.markdown("---")
st.subheader("📈 Statistik Deskriptif")
st.dataframe(
    filtered_df.describe().round(2),
    use_container_width=True
)

# ---------------- INFORMASI DATASET ----------------
with st.expander("ℹ️ Informasi Dataset"):
    st.write(f"Jumlah baris dataset awal: **{len(df):,}**")
    st.write(f"Jumlah kolom dataset: **{df.shape[1]}**")
    st.write("Nama kolom:", ", ".join(df.columns))
    st.write("Sumber dataset: Seaborn Data Repository – Diamonds")
    st.write(f"Jumlah data kosong pada dataset awal: **{int(df.isna().sum().sum())}**")

st.markdown("---")
st.caption("Gemstone Insights | Dashboard Evaluasi Praktikum 9")


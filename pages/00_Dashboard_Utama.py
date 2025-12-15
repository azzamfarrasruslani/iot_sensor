import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import time
from connection import get_data

# NOTE: st.set_page_config moved to main Dashboard.py router or kept here if independent
# st.set_page_config(page_title="Dashboard Monitoring", page_icon="🍃", layout="wide")

# --- FUNGSI KLASIFIKASI KUALITAS UDARA ---
def classify_air_quality(row):
    # Logika sederhana berdasarkan nilai sensor (Hanya estimasi contoh)
    # CO (PPM), CO2 (PPM), NH3 (PPM)
    co = row.get('CO', 0)
    co2 = row.get('CO2', 0)
    
    if co < 5 and co2 < 1000:
        return "Baik"
    elif co < 15 and co2 < 2000:
        return "Sedang"
    else:
        return "Buruk"

# --- FUNGSI LOAD DATA ---
def load_data(limit):
    raw_data = get_data(limit)
    if not raw_data: return pd.DataFrame()
    df = pd.DataFrame(raw_data)
    if '_id' in df.columns: df = df.drop(columns=['_id'])
    
    # Konversi kolom numerik
    cols = ['temperature', 'humidity', 'CO', 'NH3', 'NO2', 'CO2']
    for c in cols:
        if c in df.columns: df[c] = pd.to_numeric(df[c], errors='coerce')

    # Isi Kategori yang kosong dengan Logika Python
    # karena data di CSV 'kategori' kosong/tidak ada
    if 'kategori' not in df.columns or df['kategori'].isnull().all():
        # Terapkan fungsi classify ke setiap baris
        df['kategori'] = df.apply(classify_air_quality, axis=1)

    # Pastikan kategori_who ada
    df['kategori_who'] = df['kategori']

    df = df.iloc[::-1].reset_index(drop=True)
    df['Urutan'] = df.index
    return df

# --- SIDEBAR ---
with st.sidebar:
    st.header("Pengaturan Data")
    # Default ke "Semua Data" agar statistik valid untuk keseluruhan
    limit = st.selectbox("Rentang Data:", ["Semua Data", 1000, 500, 100], index=0)
    limit_val = 0 if limit == "Semua Data" else limit

# --- HEADER UTAMA ---
st.title("📊 Ringkasan Statistik Keseluruhan")
st.markdown("Dashboard ini menampilkan statistik rata-rata dan distribusi dari seluruh data historis yang terekam.")

# Load Data Sekali Saja
df = load_data(limit_val)

if not df.empty:
    # ==========================
    # 1. INFO DATASET
    # ==========================
    # Hitung Rentang Waktu
    if 'timestamp' in df.columns:
        # Asumsi kolom timestamp ada di csv, tapi load_data mengambil via get_data -> connection. 
        # Cek struktur load_data, di Dashboard.py lama tidak ada eksplisit parsing timestamp di load_data, 
        # tapi data dari Mongo/CSV biasanya ada. Kita ambil aman pakai Urutan jika timestamp belum diparsing sempurna di load_data.
        # Namun idealnya kita tampilkan jumlah data.
        total_data = len(df)
        st.info(f"📂 **Total Dataset**: {total_data} Baris Data Sensor")

    # ==========================
    # 2. STATISTIK UTAMA (RATA-RATA GLOBAL)
    # ==========================
    st.subheader("Rata-Rata Keseluruhan (Global Average)")
    
    # Hitung Rata-rata seluruh kolom
    mean_co = df['CO'].mean() if 'CO' in df.columns else 0
    mean_temp = df['temperature'].mean() if 'temperature' in df.columns else 0
    mean_hum = df['humidity'].mean() if 'humidity' in df.columns else 0
    mean_nh3 = df['NH3'].mean() if 'NH3' in df.columns else 0
    mean_no2 = df['NO2'].mean() if 'NO2' in df.columns else 0
    
    # Tampilkan dalam Metric Cards
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("CO (Rata-rata)", f"{mean_co:.2f} PPM")
    m2.metric("Suhu", f"{mean_temp:.1f} °C")
    m3.metric("Kelembaban", f"{mean_hum:.1f} %")
    m4.metric("NH3", f"{mean_nh3:.2f} PPM")
    m5.metric("NO2", f"{mean_no2:.2f} PPM")
    
    st.caption("ℹ️ **Penjelasan**: Angka di atas adalah nilai rata-rata dari seluruh data yang dipilih. Bukan nilai real-time saat ini.")
    st.markdown("---")
    
    # ==========================
    # 3. STATISTIK EKSTREM (MAXIMUM)
    # ==========================
    st.subheader("Nilai Tertinggi (Maximum Recorded)")
    
    max_co = df['CO'].max() if 'CO' in df.columns else 0
    max_co2 = df['CO2'].max() if 'CO2' in df.columns else 0
    
    e1, e2 = st.columns(2)
    e1.error(f"⚠️ Polusi CO Tertinggi: **{max_co} PPM**")
    e2.warning(f"⚠️ CO2 Tertinggi: **{max_co2} PPM**")
    
    st.markdown("---")

    # ==========================
    # 4. KOMPOSISI KUALITAS UDARA
    # ==========================
    st.subheader("Proporsi Kualitas Udara")
    
    col_chart, col_desc = st.columns([2, 1])
    
    with col_chart:
        if 'kategori' in df.columns:
            cat_counts = df['kategori'].value_counts().reset_index()
            cat_counts.columns = ['Status Udara', 'Jumlah']
            fig_pie = px.pie(cat_counts, names='Status Udara', values='Jumlah', hole=0.5, 
                                color='Status Udara',
                                color_discrete_map={'Baik':'green', 'Sedang':'orange', 'Buruk':'red'})
            fig_pie.update_layout(margin=dict(t=0, b=0, l=0, r=0))
            st.plotly_chart(fig_pie, use_container_width=True)
            st.caption("ℹ️ **Penjelasan**: Grafik ini menunjukkan persentase hari/jam dengan kondisi udara Baik, Sedang, atau Buruk dari total sejarah data.")

    with col_desc:
        # Tampilkan tabel ringkasannya
        st.write("#### Detail Jumlah:")
        if 'kategori' in df.columns:
             st.dataframe(df['kategori'].value_counts(), use_container_width=True)
        st.info("Kategori 'Buruk' menandakan adanya potensi risiko kesehatan yang terekam dalam sejarah data.")

else:
    st.warning("Data belum tersedia. Mohon periksa koneksi atau file data.")

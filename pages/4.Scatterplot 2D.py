import streamlit as st
import pandas as pd
import plotly.express as px
import time
import sys
import os

# Menambahkan path agar bisa import dari folder parent (connection.py)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from connection import get_data

st.set_page_config(page_title="Scatter Plot 2D", page_icon="📍", layout="wide")

# --- SIDEBAR KHUSUS HALAMAN INI (Sesuai Request) ---
with st.sidebar:
    st.header("Isi Jumlah Data")
    limit = st.selectbox("Jumlah Data:", [50, 100, 500, "Semua Data"], index=0)
    limit_val = 0 if limit == "Semua Data" else limit
    auto_refresh = st.toggle("🔴 Live Auto-Refresh", value=False) # Default mati untuk analisis

# --- KONTEN UTAMA ---
st.title("📍 Scatter Plot (Korelasi Sensor)")

# Pilihan Sumbu X dan Y (Ditaruh diluar loop agar tidak ter-reset saat refresh)
col_set1, col_set2 = st.columns(2)
sensor_cols = ['temperature', 'humidity', 'CO', 'NH3', 'NO2', 'CO2']
with col_set1:
    x_axis = st.selectbox("Pilih Sumbu X", sensor_cols, index=0)
with col_set2:
    y_axis = st.selectbox("Pilih Sumbu Y", sensor_cols, index=5)

# Container untuk visualisasi
placeholder = st.empty()

def render_chart():
    # Load Data
    raw_data = get_data(limit_val)
    if not raw_data: 
        st.warning("Data Kosong")
        return

    df = pd.DataFrame(raw_data)
    if '_id' in df.columns: df = df.drop(columns=['_id'])
    
    # Konversi ke numerik
    for c in sensor_cols:
        if c in df.columns: df[c] = pd.to_numeric(df[c], errors='coerce')

    # Buat Chart
    fig = px.scatter(
        df, 
        x=x_axis, 
        y=y_axis, 
        color="kategori_cluster", # Sesuai screenshot data Anda
        title=f"Hubungan {x_axis} vs {y_axis}",
        template="plotly_dark",
        hover_data=sensor_cols
    )
    st.plotly_chart(fig, use_container_width=True)
    st.caption(f"ℹ️ **Penjelasan**: Plot titik ini memetakan hubungan antara **{x_axis}** dan **{y_axis}**. Pola yang membentuk garis lurus menandakan hubungan linear yang kuat.")

    # --- TAMBAHAN INTERPRETASI (Request User) ---
    with st.expander("📚 Interpretasi Detail Cluster (Analisis Snapshot)", expanded=True):
        
        # 1. VISUALISASI MANUAL DARI DATA INTERPRETASI
        # Data hardcoded sesuai teks user untuk visualisasi yang mendukung narasi
        data_manual = {
            'Cluster': ['Cluster 0', 'Cluster 0', 'Cluster 2', 'Cluster 2', 'Cluster 3'],
            'Kategori': ['Relatif Baik', 'Risiko (CO Tinggi)', 'Relatif Baik', 'Risiko (CO Tinggi)', 'Risiko (CO Tinggi)'],
            'Jumlah': [730, 156, 7208, 1932, 1]
        }
        df_manual = pd.DataFrame(data_manual)
        
        fig_manual = px.bar(
            df_manual, 
            x="Cluster", 
            y="Jumlah", 
            color="Kategori", 
            title="Distribusi Risiko per Cluster (Snapshot Analisis)",
            text_auto=True,
            color_discrete_map={'Relatif Baik': 'green', 'Risiko (CO Tinggi)': 'red'},
            template="plotly_dark"
        )
        st.plotly_chart(fig_manual, use_container_width=True)

        st.markdown("""
        **1. Cluster 0**
        *   **730 data** berada di Cluster 0 dan masuk kategori **Kualitas Udara Relatif Baik** → artinya sensor ini termasuk cluster dengan kualitas udara relatif baik menurut clustering dan juga memenuhi standar WHO-like.
        *   **156 data** berada di Cluster 0 tetapi masuk kategori **CO Tinggi (Risiko)** → meskipun cluster ini dianggap cluster "Relatif Rendah" menurut K-Means, ada sebagian titik yang menunjukkan CO melebihi threshold WHO.

        **2. Cluster 2**
        *   **7208 data** di Cluster 2 dan **Kualitas Udara Relatif Baik** → sebagian besar data Cluster 2 masih aman menurut threshold WHO.
        *   **1932 data** di Cluster 2 tetapi **CO Tinggi (Risiko)** → ada subset Cluster 2 yang melebihi ambang batas CO.

        **3. Cluster 3**
        *   **1 data** di Cluster 3 masuk kategori **CO Tinggi (Risiko)** → Cluster 3 sangat kecil, dan data ini menunjukkan kualitas udara buruk.
        """)

# Logika Refresh
if auto_refresh:
    while True:
        with placeholder.container():
            render_chart()
        time.sleep(3)
else:
    with placeholder.container():
        render_chart()
import streamlit as st
import pandas as pd
import numpy as np

# Konfigurasi Halaman
st.set_page_config(
    page_title="Tentang Data - Monitoring Kualitas Udara",
    page_icon="📊",
    layout="wide"
)

# Judul Halaman
st.title("Tentang Data: Monitoring Kualitas Udara IoT")
st.markdown("---")

# 1. Pendahuluan
st.header("1. Pendahuluan")
st.markdown("""
Halaman ini menjelaskan secara rinci tentang dataset yang digunakan dalam sistem **Monitoring Kualitas Udara Berbasis IoT**.
Dataset ini berisi rekaman data sensor lingkungan yang dikumpulkan secara *real-time* dari perangkat IoT (ESP8266) yang diteruskan ke server untuk dianalisis.

Tujuan dari data ini adalah untuk memantau parameter kualitas udara seperti suhu, kelembaban, dan konsentrasi gas berbahaya guna mendeteksi tingkat polusi dan potensi bahaya kesehatan.
""")

# 2. Dictionary Data (Kamus Data)
st.header("2. Kamus Data (Data Dictionary)")
st.info("Berikut adalah penjelasan mendalam mengenai setiap kolom (variabel) yang ada dalam dataset.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Metadata & Identitas")
    st.markdown("""
    - **_id** (`String`): ID unik dokumen dari database MongoDB. Tidak digunakan dalam analisis statistik.
    - **device** (`String`): Nama perangkat IoT pengirim data (contoh: `ESP8266-Sensors`). Berguna untuk membedakan sumber data jika ada banyak sensor.
    - **timestamp** (`DateTime`): Waktu pengambilan data. 
        - *Format asli*: `YYYY-MM-DD|HH:mm:ss` (menggunakan pemisah `|`).
        - *Pembersihan*: Simbol `|` diganti spasi agar dapat dikenali sebagai format waktu standar.
    """)

    st.subheader("Hasil Analisis ML dan Kategori")
    st.markdown("""
    - **cluster** (`Float`): Grup atau kelompok data hasil algoritma *C-Means Clustering* atau *K-Means*. 
        - Digunakan untuk mengelompokkan kondisi udara yang mirip.
    - **kategori** (`String`): Label deskriptif hasil interpretasi manusia atau aturan *Fuzzy Logic*. 
        - Contoh: `Kualitas Udara Baik`, `Sedang`, `Tidak Sehat`.
    """)

with col2:
    st.subheader("🌡️ Sensor Lingkungan (Numerik)")
    st.markdown("""
    Variabel utama yang diukur oleh sensor:

    1. **temperature** (`Float`): Suhu udara lingkungan dalam derajat Celcius (°C).
    2. **humidity** (`Float`): Kelembaban relatif udara dalam persen (%).
    3. **NH3** (`Float`): Konsentrasi gas Amonia dalam *Parts Per Million* (PPM). Indikator bau busuk atau pembusukan.
    4. **CO** (`Float`): Konsentrasi gas Karbon Monoksida (PPM). Gas beracun dari pembakaran tidak sempurna.
    5. **NO2** (`Float`): Konsentrasi gas Nitrogen Dioksida (PPM). Polutan dari asap kendaraan.
    6. **CO2** (`Float`): Konsentrasi gas Karbon Dioksida (PPM). Indikator ventilasi ruangan.
    """)

st.markdown("---")

# 3. Load & Preview Data
st.header("3. Tinjauan Data (Data Preview)")

# Fungsi Load Data dengan Cache agar cepat
@st.cache_data
def load_data():
    try:
        # Load CSV
        df = pd.read_csv("DataFix_IOT_BigData.datasensor.csv")
        
        # Cleaning Timestamp: Ganti '|' dengan ' '
        if 'timestamp' in df.columns:
            df['timestamp'] = df['timestamp'].astype(str).str.replace('|', ' ')
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        return df
    except Exception as e:
        st.error(f"Gagal memuat data: {e}")
        return pd.DataFrame()

df = load_data()

if not df.empty:
    st.write(f"**Dimensi Data:** `{df.shape[0]}` baris dan `{df.shape[1]}` kolom.")
    
    st.subheader("5 Baris Pertama Data")
    st.dataframe(df.head(), use_container_width=True)
    
    st.markdown("---")
    
    # 4. Statistik Deskriptif
    st.header("4. Statistik Deskriptif")
    st.markdown("Ringkasan statistik untuk kolom numerik (Sensor Lingkungan). Ini membantu kita memahami rentang data (Min/Max) dan rata-rata.")
    
    # Pilih hanya kolom numerik yang relevan untuk statistik sensor
    sensor_cols = ['temperature', 'humidity', 'NH3', 'CO', 'NO2', 'CO2']
    if all(col in df.columns for col in sensor_cols):
        desc = df[sensor_cols].describe()
        st.dataframe(desc.style.background_gradient(cmap="Blues"), use_container_width=True)
    else:
        st.warning("Beberapa kolom sensor tidak ditemukan di dataset.")

    # 5. Informasi Struktur Data
    st.header("5. Struktur Tipe Data")
    
    cols_info = pd.DataFrame({
        'Tipe Data': df.dtypes.astype(str),
    })
    st.table(cols_info)

else:
    st.warning("Data tidak ditemukan atau kosong. Pastikan file 'DataFix_IOT_BigData.datasensor.csv' ada di folder yang sama.")

st.sidebar.info("Halaman ini dibuat untuk keperluan presentasi pengenalan data.")
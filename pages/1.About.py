import streamlit as st

st.set_page_config(page_title="Laporan Proyek - IoT Big Data", page_icon="📑", layout="wide")

# ==============================================================================
# HEADER: JUDUL & TIM
# ==============================================================================
st.title("📑 LAPORAN PROYEK")
st.markdown("""
### “Analisis Clustering Kualitas Udara dan Evaluasi Risiko Kesehatan Berbasis Standar WHO pada Data Sensor IoT”
""")

col1, col2 = st.columns(2)

with col1:
    st.info("**Disusun Oleh:**")
    st.markdown("""
    * **Aurelio Autama** (2355301026)
    * **Azzam Farras Ruslani** (2355301028)
    * **Nur Muhammad Maulanal H.** (2355301166)
    * **Steven Chandra** (2355301192)
    """)

with col2:
    st.success("**Dosen Pengampu:**")
    st.markdown("""
    * Dr. Juni Nurmasari, S.Kom., M.MT.
    * Prengky Ardiansyah, S.Tr. Kom
    """)

st.markdown("**PROGRAM STUDI TEKNIK INFORMATIKA - POLITEKNIK CALTEX RIAU (TA 2025/2026)**")
st.markdown("---")

# ==============================================================================
# BAB I: PENDAHULUAN
# ==============================================================================
with st.expander("BAB I & II: Pendahuluan & Tinjauan Pustaka", expanded=False):
    st.header("1.1 Latar Belakang")
    st.write("""
    Perkembangan **Internet of Things (IoT)** menghasilkan volume dan kecepatan data sensor yang masif, memenuhi karakteristik **Big Data**. 
    Dalam pemantauan kualitas udara indoor, data sensor (Suhu, Kelembapan, NH₃, NO₂, CO, CO₂) bersifat:
    *   **Volume Tinggi**
    *   **Velocity Tinggi** (Real-time)
    
    Metode konvensional (spreadsheet) tidak cukup. Diperlukan **Big Data Pipeline** (Ingestion -> Storage -> Analytics) yang terintegrasi untuk clustering dan evaluasi risiko berbasis standar WHO.
    """)

    st.header("1.2 Tujuan")
    st.write("""
    1.  Merancang arsitektur **Big Data Pipeline** (Ingestion, Preprocessing, Storage, Visualization).
    2.  Mengolah data sensor multivariat.
    3.  Melakukan analisis deskriptif dan visualisasi tren/anomali.
    4.  Menerapkan **K-Means Clustering** untuk pengelompokan kondisi udara.
    5.  Evaluasi risiko kesehatan berdasarkan **standar WHO**.
    """)

st.markdown("---")

# ==============================================================================
# BAB III: PERANCANGAN PIPELINE (MAIN FOCUS)
# ==============================================================================
st.header("BAB III: Perancangan Pipeline Big Data")

st.info("""
**Gambar 3.1. Ilustrasi Pipeline Big Data yang Diusulkan**

Alur ini dibagi menjadi lima tahapan utama:
1.  **Tahap 1 (Data Source)**: Perangkat IoT sebagai sensor suhu, kelembaban, dan kualitas udara.
2.  **Tahap 2 (Data Ingestion)**: Data diterima Apache Kafka (streaming). Data mentah format JSON.
3.  **Tahap 3 (Big Data Storage)**: Disimpan ke MongoDB Atlas (NoSQL, Scalable).
4.  **Tahap 4 (Machine Learning)**: Ekstraksi ke CSV, diproses di Google Colab (Clustering).
5.  **Tahap 5 (Visualization)**: Ditampilkan di Dashboard Streamlit secara interaktif.
""")

# Tabs untuk setiap tahapan pipeline
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "3.1 Ingestion", 
    "3.2 Pre-Processing (ETL)", 
    "3.3 Storage", 
    "3.4 Visualization (Storytelling)",
    "Output Visualisasi"
])

with tab1:
    st.subheader("3.1 Big Data Ingestion")
    
    st.markdown("#### 3.1.1 Sumber, Jenis, dan Bentuk Data")
    st.write("""
    Data bersumber dari **sensor IoT** yang memantau kualitas udara indoor (Suhu, Kelembaban, NH₃, CO, NO₂, CO₂).
    *   **Kategori**: Data Primer (langsung dari sensor).
    *   **Atribut Tambahan**: Cluster, Kategori Cluster, Kategori WHO.
    *   **Bentuk Awal**: CSV / JSON streaming via MQTT -> Apache Kafka.
    """)
    
    st.markdown("#### 3.1.2 Deskripsi Umum Data")
    st.write("""
    Dataset memiliki atribut utama: `temperature`, `humidity`, `NH3`, `CO`, `NO2`, `CO2`.
    *   **Sifat**: Time-series (berkala).
    *   **Kolom Cluster**: Hasil K-Means untuk mengelompokkan kondisi.
    *   **Kolom Kategori WHO**: Indikator risiko kesehatan berdasarkan standar internasional.
    """)

with tab2:
    st.subheader("3.2 Big Data Pre-Processing (ETL Design)")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("#### 3.2.1 Extract")
        st.write("""
        *   Ekstraksi dari file CSV/Log Sensor.
        *   Pemetaan kolom dan pemeriksaan struktur.
        *   Platform awal: Google Colab.
        """)
    
    with c2:
        st.markdown("#### 3.2.2 Transform")
        st.write("""
        *   **Parsing Timestamp** ke format datetime.
        *   **Handling Null**: Menangani nilai kosong.
        *   **Validasi Fisik**: Memastikan nilai gas ≥ 0.
        *   **Standarisasi Tipe Ops**: Float untuk numerik.
        *   **Validasi Kategori**: Cek label cluster & WHO.
        """)
    
    with c3:
        st.markdown("#### 3.2.3 Load")
        st.write("""
        *   Muat ke **MongoDB Atlas** (Cloud).
        *   Format: Dokumen JSON.
        *   Indexing: Pada kolom `timestamp` atau `cluster` untuk performa query cepat.
        """)

with tab3:
    st.subheader("3.3 Big Data Storage")
    st.image("https://webimages.mongodb.com/_com_assets/cms/kuyjf3vea2hg34taa-horizontal_default_slate_blue.svg?auto=format%252Ccompress", caption="MongoDB Atlas", width=150)
    st.write("""
    Sistem menggunakan **MongoDB Atlas** sebagai media penyimpanan utama (Core Storage).
    *   **Jenis**: NoSQL berbasis dokumen JSON.
    *   **Keunggulan**: Sangat sesuai untuk data sensor IoT semi-terstruktur yang terus bertambah.
    *   **Fungsi**: Menampung atribut lengkap (`temp`, `hum`, `gas`, `cluster`, `kategori`) untuk memudahkan query analisis dan evaluasi risiko.
    """)

with tab4:
    st.subheader("3.4 Big Data Visualization")
    
    st.markdown("#### 3.4.1 Subjek & Tujuan Analisis")
    st.write("""
    **Subjek**: Kualitas udara indoor (Time-series).
    **Tujuan**:
    1.  **Monitoring**: Memantau perubahan fisik & kimia udara.
    2.  **Analisis Tren**: Identifikasi pola harian/periodik.
    3.  **Evaluasi Risiko**: Menilai tingkat bahaya berdasarkan Cluster & Standar WHO.
    """)

    st.markdown("---")
    st.markdown("#### 3.4.3 Konsep Data Storytelling")
    st.info("""
    Visualisasi dikembangkan dengan pendekatan **Data Storytelling**: Mengkomunikasikan informasi secara naratif, bukan sekadar angka.
    """)
    
    st.markdown("**Alur Narasi Visual:**")
    story1, story2, story3 = st.columns(3)
    
    with story1:
        st.success("1. Overview (Snapshot)")
        st.caption("Apa yang terjadi sekarang?")
        st.write("Ringkasan kondisi melalui **KPI Cards** dengan indikator warna (Aman/Waspada/Bahaya).")
        
    with story2:
        st.warning("2. Tren (Perubahan)")
        st.caption("Bagaimana polanya?")
        st.write("Grafik **Line Chart** untuk melihat fluktuasi harian dan deteksi lonjakan anomali.")
        
    with story3:
        st.error("3. Insight (Evaluasi)")
        st.caption("Apa risikonya?")
        st.write("Visualisasi **Clustering & Kategori WHO** untuk membedakan area normal vs berisiko.")

    st.markdown("---")
    st.markdown("#### 3.4.4 Jenis Visualisasi")
    st.markdown("""
    *   **KPI Cards**: Ringkasan kondisi terkini (Hijau/Kuning/Merah).
    *   **Line Chart**: Tren sensor harian.
    *   **Bar Chart**: Distribusi jumlah data per Cluster.
    *   **Pie Chart**: Proporsi dominasi Kategori WHO.
    *   **Heatmap**: Korelasi antar parameter (misal: Suhu vs Gas).
    """)

with tab5:
    st.subheader("3.4.5 Output Visualisasi")
    st.write("""
    Hasil akhir berupa **Dashboard Streamlit** dengan arsitektur data warehouse (Fact & Dimension):
    """)
    
    st.markdown("""
    1.  **Snapshot Kondisi Terkini**: KPI Cards nilai terbaru.
    2.  **Analisis Tren**: Line Chart fluktuasi polutan.
    3.  **Distribusi Cluster**: Bar Chart frekuensi kondisi.
    4.  **Proporsi WHO**: Pie Chart dominasi kualitas udara.
    5.  **Korelasi**: Heatmap hubungan parameter.
    """)

st.markdown("---")
st.caption("© 2025 Kelompok Big Data IoT - Politeknik Caltex Riau")

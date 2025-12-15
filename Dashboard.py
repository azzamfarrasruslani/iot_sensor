import streamlit as st

# Setup Page Config Global
st.set_page_config(page_title="IoT Environmental Dashboard", page_icon="🌍", layout="wide")

# ==============================================================================
# DEFINISI HALAMAN & PENGELOMPOKAN
# ==============================================================================

# 1. KELOMPOK UTAMA (General)
p_dashboard = st.Page("pages/00_Dashboard_Utama.py", title="Dashboard Utama", icon="🏠", default=True)
p_about = st.Page("pages/1.About.py", title="Tentang Proyek (Laporan)", icon="📑")
p_data = st.Page("pages/1.Tentang Data.py", title="Tentang Data", icon="📊")

# 2. KELOMPOK ANALISIS WAKTU (Time Series)
p_waktu_data = st.Page("pages/2. Analisis Waktu dan Data.py", title="Analisis Waktu & Data", icon="⏳")
p_waktu_gas = st.Page("pages/3. Analisis Waktu Gas.py", title="Analisis Waktu Gas", icon="💨")

# 3. KELOMPOK POLA & HUBUNGAN (Patterns)
p_heatmap = st.Page("pages/4.Heatmap.py", title="Heatmap Korelasi", icon="🔥")
p_scatter = st.Page("pages/4.Scatterplot 2D.py", title="Scatterplot 2D", icon="📉")

# 4. KELOMPOK STATISTIK & DISTRIBUSI
p_distribusi = st.Page("pages/5.Plot Distribusi.py", title="Plot Distribusi", icon="📈")
p_pie = st.Page("pages/6.Pie Komposisi.py", title="Pie Komposisi", icon="🍰")
p_db = st.Page("pages/7.Database.py", title="Database View", icon="💾")

# ==============================================================================
# SETUP NAVIGASI
# ==============================================================================
if hasattr(st, "navigation"):
    pg = st.navigation({
        "Menu Utama": [p_dashboard, p_about, p_data],
        "Analisis Waktu": [p_waktu_data, p_waktu_gas],
        "Pola & Hubungan": [p_heatmap, p_scatter],
        "Statistik & Distribusi": [p_distribusi, p_pie, p_db]
    })
    pg.run()
else:
    st.error("Versi Streamlit Anda terlalu lama untuk mendukung Navigasi Baru.")
    st.info("Harap update dengan: pip install --upgrade streamlit")
    # Fallback manual text
    st.write("Silakan gunakan sidebar kiri standar.")
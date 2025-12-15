import os

# Define dictionary of old_name -> new_name
# Paths are relative to the script execution (project root)
pages_dir = "pages"

renames = {
    "1.About.py": "01_Tentang_Proyek.py",
    "1.Tentang Data.py": "02_Tentang_Data.py",
    "2. Analisis Waktu dan Data.py": "03_Analisis_Waktu_Data.py",
    "3. Analisis Waktu Gas.py": "04_Analisis_Waktu_Gas.py",
    "4.Heatmap.py": "05_Heatmap_Korelasi.py",
    "4.Scatterplot 2D.py": "06_Scatterplot_Clustering.py",
    "5.Plot Distribusi.py": "07_Plot_Distribusi.py",
    "6.Pie Komposisi.py": "08_Pie_Komposisi.py",
    "7.Database.py": "09_Database.py"
}

print("Starting renaming process...")

for old, new in renames.items():
    old_path = os.path.join(pages_dir, old)
    new_path = os.path.join(pages_dir, new)
    
    if os.path.exists(old_path):
        try:
            os.rename(old_path, new_path)
            print(f"[OK] Renamed: {old} -> {new}")
        except Exception as e:
            print(f"[ERR] Failed to rename {old}: {e}")
    else:
        print(f"[SKIP] File not found: {old}")

print("Renaming completed.")

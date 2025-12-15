import os

pages_dir = "pages"
log_file = "rename_log.txt"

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

with open(log_file, "w") as log:
    log.write(f"Starting rename in {os.path.abspath(pages_dir)}\n")
    
    if not os.path.exists(pages_dir):
        log.write("Pages directory not found.\n")
    else:
        for old, new in renames.items():
            old_path = os.path.join(pages_dir, old)
            new_path = os.path.join(pages_dir, new)
            
            if os.path.exists(old_path):
                try:
                    os.rename(old_path, new_path)
                    log.write(f"[OK] {old} -> {new}\n")
                except Exception as e:
                    log.write(f"[ERR] {old}: {e}\n")
            elif os.path.exists(new_path):
                 log.write(f"[SKIP] Target {new} already exists.\n")
            else:
                log.write(f"[MISS] {old} not found.\n")

print("Done.")

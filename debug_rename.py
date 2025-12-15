import os

print(f"CWD: {os.getcwd()}")
pages_dir = "pages"
abs_pages = os.path.abspath(pages_dir)
print(f"Target Pages Dir: {abs_pages}")

if os.path.exists(abs_pages):
    print("Files in pages:")
    for f in os.listdir(abs_pages):
        print(f" - {f}")
        
    # Try renaming one file
    src = os.path.join(abs_pages, "1.About.py")
    dst = os.path.join(abs_pages, "01_Tentang_Proyek.py")
    
    if os.path.exists(src):
        try:
            os.rename(src, dst)
            print(f"SUCCESS: Renamed {src} to {dst}")
        except Exception as e:
            print(f"ERROR renaming: {e}")
    else:
        print(f"Source file not found: {src}")
else:
    print("Pages directory not found!")

import os

diag_dir = "gate_cbt_portal/public/assets/diagrams"
if os.path.exists(diag_dir):
    files = os.listdir(diag_dir)
    print(f"Number of files in {diag_dir}: {len(files)}")
    print("Sample files:", files[:10])
else:
    print(f"{diag_dir} does not exist")

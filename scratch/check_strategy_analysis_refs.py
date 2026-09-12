import os, re

target_dirs = ["01_PREPARATION_STRATEGY", "03_ANALYSIS"]
total_files = 0
img_refs = []
broken_refs = []

for d in target_dirs:
    for root, dirs, files in os.walk(d):
        for f in files:
            if f.endswith((".md", ".csv", ".json", ".py")):
                total_files += 1
                filepath = os.path.join(root, f)
                try:
                    with open(filepath, "r", encoding="utf-8", errors="ignore") as file_in:
                        content = file_in.read()
                except Exception:
                    continue
                
                md_imgs = re.findall(r'!\[.*?\]\((.*?)\)', content)
                html_imgs = re.findall(r'<img[^>]+src=["\'](.*?)["\']', content)
                matches = re.findall(r'08_VISUAL_ASSETS[\\/][^\s\'"\)\];,]+\.png', content, re.IGNORECASE)
                
                for img in md_imgs + html_imgs + matches:
                    clean_img = img.split("#")[0].split("?")[0].strip()
                    if not clean_img or clean_img.startswith("http://") or clean_img.startswith("https://") or clean_img.startswith("data:"):
                        continue
                    path_from_file = os.path.normpath(os.path.join(root, clean_img))
                    path_from_root = os.path.normpath(clean_img)
                    exists = os.path.exists(path_from_file) or os.path.exists(path_from_root)
                    img_refs.append((filepath, clean_img, exists))
                    if not exists:
                        broken_refs.append((filepath, clean_img))

print(f"Total files checked in 01 & 03: {total_files}")
print(f"Total image references found: {len(img_refs)}")
print(f"Broken image references found: {len(broken_refs)}")
if broken_refs:
    print("Sample broken:", broken_refs[:10])


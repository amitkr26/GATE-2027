import os, re

# Find all markdown files in 04_QUESTION_BANK and 05_SOLUTIONS
target_dirs = ["04_QUESTION_BANK", "05_SOLUTIONS"]
img_refs = []
broken_refs = []
total_md_files = 0

for d in target_dirs:
    for root, dirs, files in os.walk(d):
        for f in files:
            if f.endswith(".md"):
                total_md_files += 1
                filepath = os.path.join(root, f)
                with open(filepath, "r", encoding="utf-8", errors="ignore") as file_in:
                    content = file_in.read()
                
                # regex for markdown images ![...](...) and html <img src="...">
                md_imgs = re.findall(r'!\[.*?\]\((.*?)\)', content)
                html_imgs = re.findall(r'<img[^>]+src=["\'](.*?)["\']', content)
                all_imgs = md_imgs + html_imgs
                
                for img in all_imgs:
                    # strip query params or anchors
                    clean_img = img.split("#")[0].split("?")[0].strip()
                    if not clean_img or clean_img.startswith("http://") or clean_img.startswith("https://") or clean_img.startswith("data:"):
                        continue
                    
                    # resolve path relative to file or relative to project root
                    path_from_file = os.path.normpath(os.path.join(root, clean_img))
                    path_from_root = os.path.normpath(clean_img)
                    
                    exists = os.path.exists(path_from_file) or os.path.exists(path_from_root)
                    img_refs.append((filepath, clean_img, exists))
                    if not exists:
                        broken_refs.append((filepath, clean_img))

print(f"Total markdown files checked: {total_md_files}")
print(f"Total image references found: {len(img_refs)}")
print(f"Broken image references found: {len(broken_refs)}")
if broken_refs:
    print("Sample broken references:", broken_refs[:10])


import os, re

target_dir = "11_BOOK_GENERATION"
img_refs = []
broken_refs = []
total_files = 0

for root, dirs, files in os.walk(target_dir):
    for f in files:
        if f.endswith((".md", ".csv", ".json", ".py")):
            total_files += 1
            filepath = os.path.join(root, f)
            try:
                with open(filepath, "r", encoding="utf-8", errors="ignore") as file_in:
                    content = file_in.read()
            except Exception:
                continue
            
            # find strings ending in .png, .jpg, .jpeg
            # matching 08_VISUAL_ASSETS/...
            matches = re.findall(r'08_VISUAL_ASSETS[\\/][^\s\'"\)\];,]+\.png', content, re.IGNORECASE)
            for m in matches:
                clean_m = os.path.normpath(m)
                exists = os.path.exists(clean_m)
                img_refs.append((filepath, clean_m, exists))
                if not exists:
                    broken_refs.append((filepath, clean_m))

print(f"Total files checked in 11_BOOK_GENERATION: {total_files}")
print(f"Image paths matching 08_VISUAL_ASSETS: {len(img_refs)}")
print(f"Broken paths found: {len(broken_refs)}")
if broken_refs:
    print("Sample broken:", broken_refs[:10])


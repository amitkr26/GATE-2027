import csv

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

vis_req = [r for r in master if r.get("visual_required") in ["True", "true", "1", True]]
print(f"Total visual_required == True in Master: {len(vis_req)}")

vis_req_no_img = [r for r in vis_req if not r.get("image_path") or not r.get("image_path").strip()]
print(f"visual_required but no image_path: {len(vis_req_no_img)}")
if vis_req_no_img:
    print("Sample visual_required without image_path:", [(r["question_id"], r["year"], r["image_status"]) for r in vis_req_no_img[:10]])

vis_req_by_year = {}
for r in vis_req_no_img:
    yr = r.get("year", "Unknown")
    vis_req_by_year[yr] = vis_req_by_year.get(yr, 0) + 1
print("Missing images for visual_required by year:", sorted(vis_req_by_year.items()))


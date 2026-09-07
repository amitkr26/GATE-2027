import os
import glob
import numpy as np
from PIL import Image

def sanitize_diagram_image(img_path):
    if not os.path.exists(img_path):
        return False, "File does not exist"

    im = Image.open(img_path).convert('RGB')
    arr = np.array(im)
    h, w, _ = arr.shape

    # 1. Cut off bottom footer (Gate Academy banner, Ans, Sol)
    cut_bottom = h
    # Scan from bottom up to find top of teal/cyan banner or separator line
    for y in range(h - 1, int(h * 0.4), -1):
        row = arr[y, :, :]
        # Teal banner
        teal_cnt = np.sum((row[:, 0] < 120) & (row[:, 1] > 130) & (row[:, 2] > 130))
        if teal_cnt > w * 0.15:
            cut_bottom = y
            break
        # Horizontal dark separator line at bottom
        dark_cnt = np.sum((row[:, 0] < 60) & (row[:, 1] < 60) & (row[:, 2] < 60))
        if dark_cnt > w * 0.7:
            cut_bottom = y
            break

    # Scan upwards from cut_bottom to trim any "Ans." or "Sol." text in bottom region
    for y in range(cut_bottom - 1, int(h * 0.4), -1):
        row = arr[y, :, :]
        # Red "Ans." or red text
        red_cnt = np.sum((row[:, 0] > 160) & (row[:, 1] < 60) & (row[:, 2] < 60))
        if red_cnt > 10 and y > int(h * 0.5):
            cut_bottom = y

    # 2. Cut off top header
    # Top header contains red "Question X" or "Hence..." text
    cut_top = 0
    # Search for red text in top 40%
    last_red_y = -1
    for y in range(min(int(h * 0.4), cut_bottom)):
        row = arr[y, :, :]
        red_cnt = np.sum((row[:, 0] > 160) & (row[:, 1] < 60) & (row[:, 2] < 60))
        if red_cnt > 15:
            last_red_y = y

    if last_red_y >= 0:
        cut_top = last_red_y + 1

    # Check for question statement text rows above diagram:
    # If the image still has text lines right above the diagram, advance cut_top past empty whitespace
    # Scan down from cut_top: find whitespace band, then diagram
    # Ensure cut_top doesn't cut into diagram if no red header
    if cut_top > 0:
        # Give buffer below the header line
        cut_top = min(cut_top + 5, int(h * 0.45))

    # 3. Left and Right boundary trim (strip vertical teal border or black borders)
    cut_left = 0
    cut_right = w
    for x in range(min(40, int(w * 0.15))):
        col = arr[cut_top:cut_bottom, x, :]
        teal_cnt = np.sum((col[:, 0] < 120) & (col[:, 1] > 130) & (col[:, 2] > 130))
        dark_cnt = np.sum((col[:, 0] < 60) & (col[:, 1] < 60) & (col[:, 2] < 60))
        if teal_cnt > (cut_bottom - cut_top) * 0.3 or dark_cnt > (cut_bottom - cut_top) * 0.5:
            cut_left = x + 1

    for x in range(w - 1, max(w - 40, int(w * 0.85)), -1):
        col = arr[cut_top:cut_bottom, x, :]
        teal_cnt = np.sum((col[:, 0] < 120) & (col[:, 1] > 130) & (col[:, 2] > 130))
        dark_cnt = np.sum((col[:, 0] < 60) & (col[:, 1] < 60) & (col[:, 2] < 60))
        if teal_cnt > (cut_bottom - cut_top) * 0.3 or dark_cnt > (cut_bottom - cut_top) * 0.5:
            cut_right = x

    # Crop to inner region
    if cut_bottom <= cut_top + 20 or cut_right <= cut_left + 20:
        return False, f"Invalid crop bounds: top={cut_top}, bot={cut_bottom}, left={cut_left}, right={cut_right}"

    cropped = arr[cut_top:cut_bottom, cut_left:cut_right, :]

    # 4. Trim white space around diagram
    gray = np.mean(cropped, axis=2)
    # Consider pixels darker than 248 as non-white
    non_white_rows = np.where(gray < 248)[0]
    non_white_cols = np.where(gray < 248)[1]

    if len(non_white_rows) > 0 and len(non_white_cols) > 0:
        r_min, r_max = int(np.min(non_white_rows)), int(np.max(non_white_rows))
        c_min, c_max = int(np.min(non_white_cols)), int(np.max(non_white_cols))
        pad = 8
        r_min = max(0, r_min - pad)
        r_max = min(cropped.shape[0], r_max + pad)
        c_min = max(0, c_min - pad)
        c_max = min(cropped.shape[1], c_max + pad)
        final_arr = cropped[r_min:r_max, c_min:c_max, :]
    else:
        final_arr = cropped

    # Check that final array is not empty
    fh, fw, _ = final_arr.shape
    if fh < 15 or fw < 15:
        return False, f"Cropped image too small ({fw}x{fh})"

    # Save back
    out_im = Image.fromarray(final_arr)
    out_im.save(img_path)
    return True, f"Cleaned: {w}x{h} -> {fw}x{fh}"

if __name__ == "__main__":
    years = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
    cleaned_count = 0
    errors = []

    for yr in years:
        pattern = f"08_VISUAL_ASSETS/{yr}/**/*.png"
        files = glob.glob(pattern, recursive=True)
        print(f"Year {yr}: {len(files)} files found")
        for f in files:
            ok, msg = sanitize_diagram_image(f)
            if ok:
                cleaned_count += 1
            else:
                errors.append((f, msg))

    print(f"\nSuccessfully cleaned {cleaned_count} diagram images.")
    if errors:
        print(f"Errors/Warnings ({len(errors)}):")
        for f, msg in errors[:10]:
            print(f"  {f}: {msg}")

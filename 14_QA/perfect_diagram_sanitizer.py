import os
import glob
import numpy as np
from PIL import Image

def perfect_diagram_sanitize(img_path):
    if not os.path.exists(img_path):
        return False, "File does not exist"

    im = Image.open(img_path).convert('RGB')
    arr = np.array(im)
    h, w, _ = arr.shape

    # 1. Detect bottom boundary (strip teal footer, copyright, Ans, Sol, and separator lines)
    cut_bottom = h
    # Find any row with teal pixels or dark separator border
    for y in range(h - 1, int(h * 0.3), -1):
        row = arr[y, :, :]
        teal_cnt = np.sum((row[:, 0] < 120) & (row[:, 1] > 130) & (row[:, 2] > 130))
        dark_cnt = np.sum((row[:, 0] < 60) & (row[:, 1] < 60) & (row[:, 2] < 60))
        red_cnt = np.sum((row[:, 0] > 160) & (row[:, 1] < 60) & (row[:, 2] < 60))
        
        # If any teal pixels, dark horizontal line (>50% width), or red text
        if teal_cnt > 10 or dark_cnt > w * 0.5 or (red_cnt > 10 and y > int(h * 0.5)):
            cut_bottom = y

    # Now back up cut_bottom past any white space or residual text above the banner
    # In case there was "Ans." or "Sol." right above the footer
    while cut_bottom > int(h * 0.3):
        row = arr[cut_bottom - 1, :, :]
        teal_cnt = np.sum((row[:, 0] < 120) & (row[:, 1] > 130) & (row[:, 2] > 130))
        if teal_cnt > 0:
            cut_bottom -= 1
        else:
            break

    # 2. Detect top boundary
    # Scan from top down to find any red text or header
    cut_top = 0
    last_red_y = -1
    for y in range(min(int(h * 0.45), cut_bottom)):
        row = arr[y, :, :]
        red_cnt = np.sum((row[:, 0] > 160) & (row[:, 1] < 60) & (row[:, 2] < 60))
        if red_cnt > 10:
            last_red_y = y
            
    if last_red_y >= 0:
        cut_top = last_red_y + 1

    # 3. Detect left and right boundaries (strip vertical borders)
    cut_left = 0
    cut_right = w
    for x in range(min(50, int(w * 0.15))):
        col = arr[cut_top:cut_bottom, x, :]
        teal_cnt = np.sum((col[:, 0] < 120) & (col[:, 1] > 130) & (col[:, 2] > 130))
        dark_cnt = np.sum((col[:, 0] < 60) & (col[:, 1] < 60) & (col[:, 2] < 60))
        if teal_cnt > 5 or dark_cnt > (cut_bottom - cut_top) * 0.4:
            cut_left = x + 1

    for x in range(w - 1, max(w - 50, int(w * 0.85)), -1):
        col = arr[cut_top:cut_bottom, x, :]
        teal_cnt = np.sum((col[:, 0] < 120) & (col[:, 1] > 130) & (col[:, 2] > 130))
        dark_cnt = np.sum((col[:, 0] < 60) & (col[:, 1] < 60) & (col[:, 2] < 60))
        if teal_cnt > 5 or dark_cnt > (cut_bottom - cut_top) * 0.4:
            cut_right = x

    if cut_bottom <= cut_top + 15 or cut_right <= cut_left + 15:
        return False, f"Invalid bounds ({cut_top}, {cut_bottom}, {cut_left}, {cut_right})"

    cropped = arr[cut_top:cut_bottom, cut_left:cut_right, :]

    # 4. Trim white space around diagram
    gray = np.mean(cropped, axis=2)
    non_white_rows = np.where(gray < 245)[0]
    non_white_cols = np.where(gray < 245)[1]

    if len(non_white_rows) > 0 and len(non_white_cols) > 0:
        r_min, r_max = int(np.min(non_white_rows)), int(np.max(non_white_rows))
        c_min, c_max = int(np.min(non_white_cols)), int(np.max(non_white_cols))
        pad = 12
        r_min = max(0, r_min - pad)
        r_max = min(cropped.shape[0], r_max + pad)
        c_min = max(0, c_min - pad)
        c_max = min(cropped.shape[1], c_max + pad)
        final_arr = cropped[r_min:r_max, c_min:c_max, :]
    else:
        final_arr = cropped

    fh, fw, _ = final_arr.shape
    if fh < 15 or fw < 15:
        return False, f"Too small ({fw}x{fh})"

    # Save
    out_im = Image.fromarray(final_arr)
    out_im.save(img_path)
    return True, f"Cleaned to {fw}x{fh}"

if __name__ == "__main__":
    years = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
    cleaned = 0
    errors = []

    for yr in years:
        pattern = f"08_VISUAL_ASSETS/{yr}/**/*.png"
        for f in glob.glob(pattern, recursive=True):
            ok, msg = perfect_diagram_sanitize(f)
            if ok:
                cleaned += 1
            else:
                errors.append((f, msg))

    # Also clean GATE_2017_S2_Q44.png if exists
    q44_p = "08_VISUAL_ASSETS/2017/Analog_Circuits/S2_Q044.png"
    if os.path.exists(q44_p):
        ok, msg = perfect_diagram_sanitize(q44_p)
        if ok: cleaned += 1

    print(f"\nSuccessfully refined and sanitized {cleaned} diagram images.")
    if errors:
        print(f"Errors ({len(errors)}):")
        for f, m in errors:
            print(f"  {f}: {m}")

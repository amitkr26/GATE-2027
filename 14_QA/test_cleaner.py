import os
import numpy as np
from PIL import Image

def clean_diagram(img_path, out_path):
    im = Image.open(img_path).convert('RGB')
    arr = np.array(im)
    h, w, _ = arr.shape

    # 1. Detect and crop out bottom footer
    # Gate Academy banner has cyan/teal pixels or copyright text
    # Search from bottom upwards to find the top of the footer banner
    cut_bottom = h
    for y in range(h - 1, int(h * 0.5), -1):
        row = arr[y, :, :]
        # Check for teal banner (R < 120, G > 140, B > 140) or horizontal separator line
        teal_pixels = np.sum((row[:, 0] < 120) & (row[:, 1] > 130) & (row[:, 2] > 130))
        dark_pixels = np.sum((row[:, 0] < 80) & (row[:, 1] < 80) & (row[:, 2] < 80))
        # If significant teal row or black separator border
        if teal_pixels > w * 0.2:
            cut_bottom = y
            break
        # Also check for "Sol." or "Ans." rows: red text in bottom half
        red_pixels = np.sum((row[:, 0] > 160) & (row[:, 1] < 60) & (row[:, 2] < 60))
        if red_pixels > 20 and y > int(h * 0.6):
            cut_bottom = y

    # Check for extra buffer above cut_bottom to remove "Ans." or "Sol." if not caught
    # Scan upwards from cut_bottom for red text or "Sol." lines
    for y in range(cut_bottom - 1, int(h * 0.4), -1):
        row = arr[y, :, :]
        red_pixels = np.sum((row[:, 0] > 160) & (row[:, 1] < 60) & (row[:, 2] < 60))
        if red_pixels > 15:
            cut_bottom = y

    # 2. Detect and crop out top header
    # Top header contains red "Question X" or black "Question X" or previous question residual
    cut_top = 0
    # Find the last red pixel row in the top 35% of the image
    for y in range(min(int(h * 0.35), cut_bottom)):
        row = arr[y, :, :]
        red_pixels = np.sum((row[:, 0] > 160) & (row[:, 1] < 60) & (row[:, 2] < 60))
        if red_pixels > 20:
            cut_top = max(cut_top, y + 1)

    # In addition to red pixels, check for "Question X" or "Which one..." text
    # If cut_top is small (e.g. black header), look for black header line or first empty space
    # Advance past the text row
    if cut_top > 0:
        # Give a 5 pixel buffer
        cut_top = min(cut_top + 5, int(h * 0.4))

    # 3. Also check for left/right borders (e.g. teal side borders or box borders)
    cut_left = 0
    cut_right = w
    for x in range(int(w * 0.1)):
        col = arr[cut_top:cut_bottom, x, :]
        if np.sum((col[:, 0] < 120) & (col[:, 1] > 130) & (col[:, 2] > 130)) > (cut_bottom - cut_top) * 0.5:
            cut_left = x + 1
        elif np.sum((col[:, 0] < 50) & (col[:, 1] < 50) & (col[:, 2] < 50)) > (cut_bottom - cut_top) * 0.5:
            cut_left = x + 1

    for x in range(w - 1, int(w * 0.9), -1):
        col = arr[cut_top:cut_bottom, x, :]
        if np.sum((col[:, 0] < 120) & (col[:, 1] > 130) & (col[:, 2] > 130)) > (cut_bottom - cut_top) * 0.5:
            cut_right = x
        elif np.sum((col[:, 0] < 50) & (col[:, 1] < 50) & (col[:, 2] < 50)) > (cut_bottom - cut_top) * 0.5:
            cut_right = x

    # Crop the central region
    cropped = arr[cut_top:cut_bottom, cut_left:cut_right, :]

    # 4. Trim pure white or near-white margins
    gray = np.mean(cropped, axis=2)
    non_white_rows = np.where(gray < 250)[0]
    non_white_cols = np.where(gray < 250)[1]

    if len(non_white_rows) > 0 and len(non_white_cols) > 0:
        r_min, r_max = non_white_rows[0], non_white_rows[-1]
        c_min, c_max = non_white_cols[0], non_white_cols[-1]
        # add small padding (10 px)
        pad = 10
        r_min = max(0, r_min - pad)
        r_max = min(cropped.shape[0], r_max + pad)
        c_min = max(0, c_min - pad)
        c_max = min(cropped.shape[1], c_max + pad)
        final_img = cropped[r_min:r_max, c_min:c_max, :]
    else:
        final_img = cropped

    res_im = Image.fromarray(final_img)
    res_im.save(out_path)
    return res_im.size

# Test on 4 samples
samples = [
    ("08_VISUAL_ASSETS/2023/MAIN/GATE_2023_MAIN_Q07_CLASS_V5_COMPLEX_GRAPH.png", "scratch_test_clean_2023_q7.png"),
    ("08_VISUAL_ASSETS/2020/MAIN/GATE_2020_MAIN_Q31_CLASS_V4_CIRCUIT_SCHEMATIC.png", "scratch_test_clean_2020_q31.png"),
    ("08_VISUAL_ASSETS/2023/MAIN/GATE_2023_MAIN_Q40_CLASS_V4_CIRCUIT_SCHEMATIC.png", "scratch_test_clean_2023_q40.png"),
    ("08_VISUAL_ASSETS/2024/MAIN/GATE_2024_MAIN_Q49_CLASS_V4_CIRCUIT_SCHEMATIC.png", "scratch_test_clean_2024_q49.png"),
]

for src, out in samples:
    if os.path.exists(src):
        sz = clean_diagram(src, out)
        print(f"Cleaned {src} -> {out}, new size: {sz}")
    else:
        print(f"File not found: {src}")

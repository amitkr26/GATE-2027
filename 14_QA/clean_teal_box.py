import numpy as np
from PIL import Image

def clean_teal_boxed_image(path):
    im = Image.open(path).convert('RGB')
    arr = np.array(im)
    h, w, _ = arr.shape
    
    # Replace all teal pixels with pure white
    teal_mask = (arr[:, :, 0] < 120) & (arr[:, :, 1] > 130) & (arr[:, :, 2] > 130)
    arr[teal_mask] = [255, 255, 255]
    
    # Also strip any top rows that have text before the diagram
    # Let's find horizontal whitespace gaps between text and diagram
    gray = np.mean(arr, axis=2)
    row_density = [np.sum(gray[y, :] < 240) for y in range(h)]
    
    # Scan from bottom up to find the diagram region
    # Diagram usually occupies the lower half or center
    # Find any dense rows
    diagram_rows = [y for y in range(h) if row_density[y] > 50]
    if not diagram_rows:
        return
        
    # In GATE_2020_Q57, text is at top, circuit is at bottom
    # Look for a gap of zero/low density (>10 consecutive rows with density < 10) in the upper half
    cut_top = 0
    in_gap = False
    gap_len = 0
    best_gap_end = 0
    for y in range(int(h * 0.6)):
        if row_density[y] < 10:
            gap_len += 1
            if gap_len >= 8:
                best_gap_end = y
        else:
            gap_len = 0
            
    if best_gap_end > 0:
        cut_top = best_gap_end
        
    cropped = arr[cut_top:, :, :]
    
    # Auto crop whitespace
    gray_c = np.mean(cropped, axis=2)
    non_white_rows = np.where(gray_c < 245)[0]
    non_white_cols = np.where(gray_c < 245)[1]
    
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
        
    res_im = Image.fromarray(final_arr)
    res_im.save(path)
    print(f"Cleaned {path}: {w}x{h} -> {res_im.size}")

for f in ['08_VISUAL_ASSETS/2020/Engineering_Mathematics/Q057.png', '08_VISUAL_ASSETS/2020/Electronic_Devices/Q062.png', '08_VISUAL_ASSETS/2020/Digital_Circuits/Q063.png', '08_VISUAL_ASSETS/2020/Network_Theory/Q065.png']:
    clean_teal_boxed_image(f)

import pymupdf, os
from PIL import Image
import numpy as np

doc = pymupdf.open('EC_SOURCE/EC2009.pdf')
os.makedirs('scratch/legacy_2009', exist_ok=True)

# Let's define the precise crops (y_top_ratio, y_bot_ratio) for each question on each page:
# (page_idx_0_based, q_num, y0_pct, y1_pct, extra_header_crop)

# We will render each page at dpi=200
pages_pix = {}
for p in range(10, 16):
    pix = doc[p].get_pixmap(dpi=200)
    pages_pix[p] = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)

crops_2009 = [
    # Page 11 (p=10): Q43
    (10, 43, 0.640, 0.930, None),
    # Page 12 (p=11): Q44, Q45, Q46, Q47
    (11, 44, 0.060, 0.280, None),
    (11, 45, 0.275, 0.435, None),
    (11, 46, 0.430, 0.690, None),
    (11, 47, 0.685, 0.935, None),
    # Page 13 (p=12): Q48, Q49, Q50
    (12, 48, 0.050, 0.200, None),
    (12, 49, 0.195, 0.560, None),
    (12, 50, 0.555, 0.880, None),
    # Page 14 (p=13): Q51, Q52, Q53
    # Q51: Common data statement + Q51
    (13, 51, 0.065, 0.380, None),
    # Q52: Common data statement + Q52
    (13, 52, 0.065, 0.530, None),
    # Q53: Common data 53-54 + Q53
    (13, 53, 0.540, 0.920, None),
    # Page 15 (p=14): Q54, Q55, Q56, Q57
    # Q54: Q54 alone (common data was on page 14) or with top
    (14, 54, 0.050, 0.145, None),
    # Q55: Common data 55-56 + Q55
    (14, 55, 0.140, 0.305, None),
    # Q56: Common data 55-56 + Q56
    (14, 56, 0.140, 0.450, None),
    # Q57: Linked answer 57-58 + Q57
    (14, 57, 0.470, 0.930, None),
    # Page 16 (p=15): Q58, Q59, Q60
    # Q58: Q58 alone
    (15, 58, 0.050, 0.160, None),
    # Q59: Linked answer 59-60 + Q59
    (15, 59, 0.160, 0.680, None),
    # Q60: Linked answer 59-60 + Q60
    (15, 60, 0.160, 0.840, None),
]

for p_idx, q_num, y0_pct, y1_pct, _ in crops_2009:
    img = pages_pix[p_idx]
    w, h = img.size
    x0 = int(w * 0.04)
    x1 = int(w * 0.96)
    y0 = int(h * y0_pct)
    y1 = int(h * y1_pct)
    crop = img.crop((x0, y0, x1, y1))
    out_path = f'scratch/legacy_2009/Q{q_num:03d}.png'
    crop.save(out_path)
    # Check stats
    arr = np.array(crop.convert('L'))
    var = float(np.var(arr))
    print(f'Q{q_num:02d}: size={crop.size}, var={var:.1f}')

print('Done extracting 2009 Q43-Q60.')

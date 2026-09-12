import pymupdf, os
from PIL import Image
import numpy as np

doc = pymupdf.open('EC_SOURCE/EC2010.pdf')
os.makedirs('scratch/legacy_2010', exist_ok=True)

# Render pages 11 to 16 at dpi=200
pages_pix = {}
for p in range(10, 16):
    pix = doc[p].get_pixmap(dpi=200)
    pages_pix[p] = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)

crops_2010 = [
    # Page 11 (p=10): Q41, Q42, Q43, Q44
    (10, 41, 0.240, 0.375),
    (10, 42, 0.370, 0.650),
    (10, 43, 0.650, 0.720),
    (10, 44, 0.715, 0.880),
    # Page 12 (p=11): Q45, Q46, Q47
    (11, 45, 0.060, 0.435),
    (11, 46, 0.430, 0.585),
    (11, 47, 0.580, 0.880),
    # Page 13 (p=12): Common 48-49, Common 50-51
    (12, 48, 0.060, 0.435),
    (12, 49, 0.060, 0.485),
    (12, 50, 0.470, 0.805),
    (12, 51, 0.470, 0.880),
    # Page 14 (p=13): Linked 52-53, Linked 54-55
    (13, 52, 0.065, 0.365),
    (13, 53, 0.065, 0.410),
    (13, 54, 0.405, 0.825),
    (13, 55, 0.405, 0.880),
    # Page 15 (p=14): Q56, Q57, Q58, Q59, Q60, Q61
    (14, 56, 0.125, 0.240),
    (14, 57, 0.240, 0.360),
    (14, 58, 0.360, 0.495),
    (14, 59, 0.495, 0.615),
    (14, 60, 0.615, 0.690),
    (14, 61, 0.690, 0.880),
    # Page 16 (p=15): Q62, Q63, Q64, Q65
    (15, 62, 0.060, 0.120),
    (15, 63, 0.120, 0.200),
    (15, 64, 0.200, 0.270),
    (15, 65, 0.270, 0.440),
]

for p_idx, q_num, y0_pct, y1_pct in crops_2010:
    img = pages_pix[p_idx]
    w, h = img.size
    x0 = int(w * 0.07)
    x1 = int(w * 0.95)
    y0 = int(h * y0_pct)
    y1 = int(h * y1_pct)
    crop = img.crop((x0, y0, x1, y1))
    out_path = f'scratch/legacy_2010/Q{q_num:03d}.png'
    crop.save(out_path)
    arr = np.array(crop.convert('L'))
    var = float(np.var(arr))
    print(f'2010 Q{q_num:02d}: size={crop.size}, var={var:.1f}')

print('Done extracting 2010 Q41-Q65.')

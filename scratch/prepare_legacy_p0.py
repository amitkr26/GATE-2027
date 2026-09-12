# Slicing P0 Legacy questions
import pymupdf, os
from PIL import Image
import numpy as np

# Let's inspect page coordinates for EC2009
doc09 = pymupdf.open('EC_SOURCE/EC2009.pdf')

# Page 11: Q40, Q41, Q42, Q43
# Page 12: Q44, Q45, Q46, Q47
# Page 13: Q48, Q49, Q50
# Page 14: Common 51-52, Q51, Q52, Common 53-54, Q53
# Page 15: Q54, Common 55-56, Q55, Q56, Linked 57-58, Q57
# Page 16: Q58, Linked 59-60, Q59, Q60

# Let's find horizontal dividers or text lines on each of these pages
print('Prepared analysis script.')

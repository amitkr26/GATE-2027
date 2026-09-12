import sys
import os
import importlib.util

spec = importlib.util.spec_from_file_location("sanitizer", "14_QA/perfect_diagram_sanitizer.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

for f in ['08_VISUAL_ASSETS/2020/Engineering_Mathematics/Q057.png', '08_VISUAL_ASSETS/2020/Electronic_Devices/Q062.png', '08_VISUAL_ASSETS/2020/Digital_Circuits/Q063.png', '08_VISUAL_ASSETS/2020/Network_Theory/Q065.png']:
    ok, msg = module.perfect_diagram_sanitize(f)
    print(f, ok, msg)

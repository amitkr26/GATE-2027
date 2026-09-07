import sys
import os
import importlib.util

spec = importlib.util.spec_from_file_location("sanitizer", "14_QA/perfect_diagram_sanitizer.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

for f in ['08_VISUAL_ASSETS/GATE_2020_Q57.png', '08_VISUAL_ASSETS/GATE_2020_Q62.png', '08_VISUAL_ASSETS/GATE_2020_Q63.png', '08_VISUAL_ASSETS/GATE_2020_Q65.png']:
    ok, msg = module.perfect_diagram_sanitize(f)
    print(f, ok, msg)

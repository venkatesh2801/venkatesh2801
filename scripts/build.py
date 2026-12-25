"""Draws every picture in the README. Needs: pip install pillow numpy
    python scripts/build.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import roof, exchange, lab, library, street

OUT = pathlib.Path(__file__).parent.parent / "assets"
OUT.mkdir(exist_ok=True)
# the second each still picture (for people who turn motion off) is taken at
STILL = {"roof": 9.0, "exchange": 1.75, "lab": 1.9, "library": 8.3, "street": 2.0}
total = 0
for name, at in STILL.items():
    m = sys.modules[name]
    for suffix, scene in (("", m.build()), ("-still", m.build(still=True, at=at))):
        text = scene.svg(m.ALT)
        (OUT / f"{name}{suffix}.svg").write_text(text, encoding="utf-8")
        total += len(text)
        print(f"{name}{suffix}.svg", len(text) // 1024, "KB")
print("total", total // 1024, "KB")

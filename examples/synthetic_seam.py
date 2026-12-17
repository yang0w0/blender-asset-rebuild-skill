"""Generate a non-project two-material seam example and run the review CLI."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from PIL import Image, ImageDraw

SIZE = (360, 240)


def write_pair(root, name, profile):
    a, b = (Image.new("L", SIZE) for _ in range(2))
    ImageDraw.Draw(a).polygon([(60, 35), (300, 35), *reversed(profile)], fill=255)
    ImageDraw.Draw(b).polygon([*( (x,y+1) for x,y in profile), (300,205), (60,205)], fill=255)
    im=Image.new("RGB", SIZE, "#912d43")
    im.paste("#eee6cc",mask=a)
    im.paste("#313c44",mask=b)
    for suffix,x in (("",im),("-a",a),("-b",b)):
        x.save(root/f"{name}{suffix}.png")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path, default=Path("demo-output"))
    d=p.parse_args().out
    d.mkdir(parents=True,exist_ok=True)
    profile=[(60,105),(120,115),(180,130),(240,115),(300,105)]
    write_pair(d,"reference",profile)
    write_pair(d,"render",[(60,105),(120,112),(180,116),(240,112),(300,105)])
    tool=Path(__file__).resolve().parents[1]/"skills/blender-asset-rebuild/scripts/review_boundary.py"
    subprocess.run([sys.executable,str(tool),str(d/"reference.png"),str(d/"render.png"),
                    *(str(d/f"{name}-{label}.png") for name in ("reference","render") for label in ("a","b")),
                    str(d/"comparison"),"--budget-px","2"],check=True)
    report=json.loads((d/"comparison/boundary.json").read_text())
    assert 0 < report["reference_seam_within_budget"] < 1, "demo must expose a real mismatch"
    print(d/"comparison/boundary.png")

if __name__=="__main__":
    main()

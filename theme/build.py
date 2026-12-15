#!/usr/bin/env python3
"""Builds assets/*.svg and README.md from theme/src and theme/README.template.md.

Run:  python3 theme/build.py
File names carry a short hash of their content, so GitHub never shows a stale cached image.
"""
import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "theme" / "src"
ASSETS = ROOT / "assets"
NAMES = ["hero", "tape", "about", "motto", "stack", "connect", "footer"]

svgs = {n: (SRC / f"{n}.svg").read_text(encoding="utf-8") for n in NAMES}
tag = hashlib.sha1("".join(svgs[n] for n in NAMES).encode()).hexdigest()[:6]

ASSETS.mkdir(exist_ok=True)
keep = set()
for n, text in svgs.items():
    name = f"{n}-{tag}.svg"
    keep.add(name)
    (ASSETS / name).write_text(text, encoding="utf-8")
for p in ASSETS.glob("*.svg"):
    if p.name not in keep:
        p.unlink()

tpl = (ROOT / "theme" / "README.template.md").read_text(encoding="utf-8")
(ROOT / "README.md").write_text(tpl.replace("{{tag}}", tag), encoding="utf-8")
print("built, tag", tag)

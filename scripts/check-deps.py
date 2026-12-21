"""Check external tools, LaTeX packages and the fonts selected by the templates."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
from build import TOOLS, build


ASSETS = Path(__file__).resolve().parents[1] / "assets"
TEMPLATES = {"resume-template.tex": "Education", "resume-zh.tex": "教育背景"}


def required_packages():
    packages = {"article.cls"}
    for name in TEMPLATES:
        source = (ASSETS / name).read_text(encoding="utf-8")
        for group in re.findall(r"\\usepackage(?:\[[^\]]*\])?\{([^}]+)\}", source):
            packages.update(package.strip() + ".sty" for package in group.split(","))
    return sorted(packages)


def check():
    missing = []
    for tool in TOOLS:
        path = shutil.which(tool)
        print(f"{tool}: {path or 'MISSING'}")
        if not path:
            missing.append(tool)
    if sys.version_info < (3, 9):
        missing.append("Python 3.9+")
    if "kpsewhich" not in missing:
        for package in required_packages():
            result = subprocess.run(["kpsewhich", package], stdout=subprocess.PIPE)
            if result.returncode or not result.stdout.strip():
                missing.append(package)
    if missing:
        raise RuntimeError("Missing dependencies: " + ", ".join(missing))
    print("LaTeX packages OK. Testing fonts, text extraction and rendering...")
    with tempfile.TemporaryDirectory(prefix="resume-check-") as tmp:
        for name, heading in TEMPLATES.items():
            output = Path(tmp) / Path(name).with_suffix(".pdf")
            build(ASSETS / name, output, required_text=[heading])
            print(f"PASS {name}: 1 page, fonts and PDF tools OK")


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    try:
        check()
    except (OSError, RuntimeError, ValueError) as exc:
        sys.exit(f"{exc}\nSee README.md for installation and font fallback instructions.")

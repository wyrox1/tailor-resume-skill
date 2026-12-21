"""Compile a trusted XeLaTeX resume and check the resulting PDF."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


TOOLS = ("latexmk", "xelatex", "kpsewhich", "pdfinfo", "pdftotext", "pdftoppm")


def run(command, directory, env=None):
    result = subprocess.run(
        command, cwd=directory, env=env, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
    )
    if result.returncode:
        raise RuntimeError(f"{command[0]} failed:\n{result.stdout[-2400:]}")
    return result.stdout


def compile_tex(source, work):
    # Stable job name keeps spaces, Unicode and leading dashes out of latexmk options.
    shutil.copyfile(source, work / "main.tex")
    env = os.environ.copy()
    # Search the source directory for photos and relative includes.
    env["TEXINPUTS"] = os.pathsep.join((".", str(source.parent), env.get("TEXINPUTS", "")))
    run(["latexmk", "-norc", "-xelatex", "-interaction=nonstopmode",
         "-halt-on-error", "-file-line-error", "-no-shell-escape", "main.tex"], work, env)
    log = (work / "main.log").read_text(encoding="utf-8", errors="replace")
    issues = [line for line in log.splitlines()
              if line.startswith(("Missing character:", "Overfull \\hbox", "Overfull \\vbox"))]
    if issues:
        raise RuntimeError("Fix missing glyphs or overflow:\n" + "\n".join(issues[:8]))


def check_pdf(work, expected_pages, required_text):
    info = run(["pdfinfo", "main.pdf"], work)
    count = re.search(r"^Pages:\s+(\d+)", info, re.MULTILINE)
    if not count or int(count[1]) != expected_pages:
        actual = count[1] if count else "unknown"
        raise RuntimeError(f"Expected {expected_pages} page(s), found {actual}.")
    text = run(["pdftotext", "-enc", "UTF-8", "-layout", "main.pdf", "-"], work)
    extracted = "".join(text.split())
    if not extracted or "\ufffd" in text:
        raise RuntimeError("PDF text extraction failed or contains replacement characters.")
    for phrase in required_text:
        if "".join(phrase.split()) not in extracted:
            raise RuntimeError(f"Missing expected PDF text: {phrase}")
    run(["pdftoppm", "-png", "-scale-to", "1200", "main.pdf", "page"], work)
    pages = sorted(work.glob("page-*.png"))
    if len(pages) != expected_pages or any(page.stat().st_size == 0 for page in pages):
        raise RuntimeError("PDF page rendering failed.")
    return pages


def publish(source, target):
    # Copy next to the destination so replacement is atomic across filesystems.
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as staging:
        candidate = Path(staging) / target.name
        shutil.copyfile(source, candidate)
        os.replace(candidate, target)


def build(source, output, pages=1, required_text=(), preview=False):
    source = source.resolve()
    if source.suffix.lower() != ".tex" or not source.is_file():
        raise ValueError(f"Expected a .tex source file: {source}")
    if output.suffix.lower() != ".pdf" or output.resolve() == source:
        raise ValueError("Choose a separate .pdf output file.")
    with tempfile.TemporaryDirectory(prefix="resume-") as directory:
        work = Path(directory)
        compile_tex(source, work)
        images = check_pdf(work, pages, required_text)
        if preview:
            for index, image in enumerate(images, 1):
                publish(image, output.with_name(f"{output.stem}-{index}.png"))
        publish(work / "main.pdf", output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="trusted .tex file")
    parser.add_argument("-o", "--output", type=Path, help="default: PDF next to source")
    parser.add_argument("--pages", type=int, default=1, help="expected page count")
    parser.add_argument("--preview", action="store_true", help="keep numbered PNGs")
    parser.add_argument("--expect-text", action="append", default=[], help="required text, repeatable")
    args = parser.parse_args()
    if args.pages < 1:
        parser.error("--pages must be positive")
    output = args.output or args.source.with_suffix(".pdf")
    missing = [name for name in TOOLS if not shutil.which(name)]
    if missing:
        parser.error("Missing tools: " + ", ".join(missing) + ". Run scripts/check-deps.py.")
    try:
        build(args.source, output, args.pages, args.expect_text, args.preview)
    except (OSError, RuntimeError, ValueError) as exc:
        sys.exit(f"Build failed: {exc}")
    print(f"Verified {args.pages} page(s): {output}")


if __name__ == "__main__":
    main()

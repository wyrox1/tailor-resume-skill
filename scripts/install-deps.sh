#!/usr/bin/env bash
# Homebrew on macOS, apt on Debian/Ubuntu.
set -euo pipefail
script_dir="$(cd "$(dirname "$0")" && pwd)"

if [[ $# -gt 0 ]]; then
    echo "Usage: bash scripts/install-deps.sh" >&2
    exit 2
fi
if command -v python3 >/dev/null && python3 "$script_dir/check-deps.py"; then
    echo "PDF toolchain is ready."
    exit 0
fi

case "$(uname -s)" in
    Darwin)
        if ! command -v brew >/dev/null; then
            echo "Install Homebrew from https://brew.sh/ first." >&2
            exit 1
        fi
        if ! command -v python3 >/dev/null; then
            brew install python
        fi
        if ! command -v pdfinfo >/dev/null || ! command -v pdftotext >/dev/null || ! command -v pdftoppm >/dev/null; then
            brew install poppler
        fi
        if ! command -v xelatex >/dev/null; then
            brew install texlive
        elif python3 "$script_dir/check-deps.py"; then
            exit 0
        else
            echo "Existing TeX installation detected. Repair missing packages using its package manager." >&2
            exit 1
        fi
        ;;
    Linux)
        if ! command -v apt-get >/dev/null; then
            echo "For distributions without apt, install the dependencies listed in README.md." >&2
            exit 1
        fi
        run_apt() {
            if [[ $EUID -eq 0 ]]; then
                env DEBIAN_FRONTEND=noninteractive apt-get "$@"
            else
                sudo env DEBIAN_FRONTEND=noninteractive apt-get "$@"
            fi
        }
        run_apt update
        run_apt install -y --no-install-recommends python3 latexmk poppler-utils \
            texlive-xetex texlive-latex-extra texlive-lang-chinese \
            texlive-fonts-recommended tex-gyre fonts-texgyre fonts-noto-cjk
        ;;
    *)
        echo "Use install-deps.ps1 on Windows." >&2
        exit 1
        ;;
esac
python3 "$script_dir/check-deps.py"

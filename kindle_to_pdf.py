#!/usr/bin/env python3
"""Convert ebook files (.azw3, .azw, .mobi, .kfx, .epub, .txt, .docx, .html) to PDF using Calibre.

Usage:
    python kindle_to_pdf.py book.azw3 [more books...] [-o OUTPUT_DIR]

Only works on DRM-free files. Requires Calibre (https://calibre-ebook.com).
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

SUPPORTED = {".azw", ".azw3", ".mobi", ".kfx", ".prc", ".epub", ".txt", ".docx", ".html", ".htm"}
MAC_APP_PATH = "/Applications/calibre.app/Contents/MacOS/ebook-convert"


def find_converter():
    path = shutil.which("ebook-convert")
    if path:
        return path
    if Path(MAC_APP_PATH).exists():
        return MAC_APP_PATH
    sys.exit(
        "Error: Calibre's 'ebook-convert' was not found.\n"
        "Install Calibre (macOS: brew install --cask calibre) and try again."
    )


def unique_dest(out_dir, stem, used):
    """Pick a PDF path not already claimed this run (book.pdf, book-1.pdf, ...)."""
    dest, n = out_dir / f"{stem}.pdf", 1
    while dest in used:
        dest = out_dir / f"{stem}-{n}.pdf"
        n += 1
    used.add(dest)
    return dest


def convert(converter, src, dest):
    print(f"Converting {src.name} -> {dest}")
    result = subprocess.run([converter, str(src), str(dest)], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  Failed: {result.stderr.strip() or result.stdout.strip()}", file=sys.stderr)
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description="Convert ebook and document files to PDF.")
    parser.add_argument("files", nargs="+", type=Path, help="file(s) to convert")
    parser.add_argument("-o", "--output-dir", type=Path, help="where to write PDFs (default: next to each input)")
    args = parser.parse_args()

    converter = find_converter()
    if args.output_dir:
        args.output_dir.mkdir(parents=True, exist_ok=True)

    failures = 0
    used = set()
    for src in args.files:
        if not src.is_file():
            print(f"Skipping {src}: not a file", file=sys.stderr)
            failures += 1
        elif src.suffix.lower() not in SUPPORTED:
            print(f"Skipping {src}: unsupported type (expected {', '.join(sorted(SUPPORTED))})", file=sys.stderr)
            failures += 1
        elif not convert(converter, src, unique_dest(args.output_dir or src.parent, src.stem, used)):
            failures += 1
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()

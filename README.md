# kindle-to-pdf

Convert ebook files to PDF using [Calibre](https://calibre-ebook.com).

**Supported inputs:** `.azw`, `.azw3`, `.mobi`, `.kfx`, `.prc`, `.epub`, `.txt`, `.docx`, `.html`, `.htm`

> Only DRM-free files are supported. This tool does not remove DRM.

## Requirements

- Python 3
- Calibre (provides `ebook-convert`). On macOS: `brew install --cask calibre`

## Usage

```
python kindle_to_pdf.py book.azw3
python kindle_to_pdf.py book1.epub book2.mobi -o pdfs/
```

- PDFs are written next to each input file unless `-o OUTPUT_DIR` is given.
- If several inputs would produce the same PDF name in one run, later ones get a suffix (`book.pdf`, `book-1.pdf`).
- Exits with a non-zero status if any file fails or is skipped.

## Where to get DRM-free books

Project Gutenberg, Standard Ebooks, and stores that sell DRM-free ebooks (e.g. Humble Bundle, Baen, Tor).

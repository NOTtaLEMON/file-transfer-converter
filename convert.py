"""Command to convert a Markdown file to PDF: python convert.py notes.md"""

import sys
from pathlib import Path

from markdown_reader import markdown_to_html
from pdf_writer import html_to_pdf

ALLOWED_TYPES = (".md", ".markdown")
MAX_MB = 5


class BadFileError(Exception):
    """The user gave us a file we can't convert. The message tells them why."""


def read_markdown(path):
    """Return the file's text, or raise BadFileError if it isn't usable."""
    if path.suffix.lower() not in ALLOWED_TYPES:
        raise BadFileError(f"{path.name} is not a Markdown file. Use a .md or .markdown file.")
    if not path.is_file():
        raise BadFileError(f"Can't find a file at {path}. Check the name and folder.")
    if path.stat().st_size > MAX_MB * 1024 * 1024:
        raise BadFileError(f"{path.name} is too big. The limit is {MAX_MB} MB.")

    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise BadFileError(f"{path.name} is not saved as UTF-8. Save it as UTF-8 and try again.")


def unused_path(path):
    """Return path, or 'name (1).pdf', 'name (2).pdf'... if it is already taken."""
    candidate = path
    number = 1
    while candidate.exists():
        candidate = path.with_name(f"{path.stem} ({number}){path.suffix}")
        number += 1
    return candidate


def convert(markdown_path):
    """Create a PDF next to the Markdown file. Return its path and any warnings."""
    markdown_path = Path(markdown_path)
    text = read_markdown(markdown_path)
    html, warnings = markdown_to_html(text)

    pdf_path = unused_path(markdown_path.with_suffix(".pdf"))
    html_to_pdf(html, pdf_path)
    return pdf_path, warnings


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python convert.py notes.md")

    try:
        pdf_path, warnings = convert(sys.argv[1])
    except BadFileError as error:
        sys.exit(f"Error: {error}")

    for warning in warnings:
        print("Warning:", warning)
    print("Created", pdf_path)

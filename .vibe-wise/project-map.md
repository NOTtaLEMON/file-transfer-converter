# Project Map

## Purpose
Website for sharing files through expiring links and converting between Markdown, PDF and DOCX.

## Requirements
From the learner, 2026-12-22 (overrides PROJECT.md where they differ):
- Files are stored; share links expire; auth is present
- Used by external users; scalable and user friendly
- Built in 5-6 months (PROJECT.md said 1-2 months)
- DOCX conversion (not in PROJECT.md); exact directions not specified

## Components
- markdown_reader.py (implemented): Markdown text to HTML text; headings, paragraphs, flat '- ' bullets, fenced code blocks. Returns (html, warnings); an unclosed code block is closed at end of file with a warning (learner's idea; return shape and end-of-file rule were AI additions). Also warns when a language-tagged fence appears inside an open block (AI's variant of the learner's odd-count idea, chosen by learner). AI addition: HTML escaping.
- test_markdown_reader.py: 13 pytest cases
- pdf_writer.py (implemented): HTML text to A4 PDF with PyMuPDF; wraps long code lines (learner's choice)
- convert.py (implemented): command, notes.md to notes.pdf beside it, prints warnings; refuses wrong type, missing, over 5 MB and non-UTF-8 files; never replaces an existing PDF, uses notes (1).pdf
- test_convert.py: 10 pytest cases

## Main Flow
Markdown text -> markdown_reader (implemented) -> HTML text (learner's chosen handover) -> pdf_writer (implemented) -> PDF file; DOCX writer (not built)

## Data and Trust Boundaries
Unknown.

## Build and Deployment
Tests: python -m pytest
Convert: python convert.py notes.md

## Planned tools and order (from PROJECT.md; plan, not implemented)
Tools: Python, PyMuPDF, SQLite then PostgreSQL, FastAPI, Pydantic, JavaScript/TypeScript, Node/npm/Vite, Redis, RQ, Docker/Compose, nginx, Let's Encrypt, Git, GitHub Actions, pytest
Order: 1 MD to PDF CLI; 2 PDF to MD CLI; 3 web API and database; 4 queue and workers; 5 share links and accounts; 6 web page, Docker, deployment
Step 1 is being restarted from an empty file; earlier AI-written code is an answer key only.
Source: C:\Users\ragha\Downloads\PROJECT.md. Whiteboard linked there has not been read.

## Unknowns
Conversion directions, link expiry behaviour, file limits, storage location, hours per week, target role, whether the planned order still fits the new scope.

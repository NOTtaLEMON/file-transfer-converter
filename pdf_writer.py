"""Lays out HTML text on A4 pages and saves it as a PDF."""

import pymupdf

MARGIN = 56  # points; 72 points make an inch, so this is about 2 cm

# Wrap long code lines instead of letting them run off the page.
CSS = "pre { white-space: pre-wrap; overflow-wrap: break-word; word-break: break-all; }"


def html_to_pdf(html, pdf_path):
    page = pymupdf.paper_rect("a4")
    text_area = page + (MARGIN, MARGIN, -MARGIN, -MARGIN)

    story = pymupdf.Story(html=html, user_css=CSS)
    writer = pymupdf.DocumentWriter(str(pdf_path))

    more = True
    while more:
        canvas = writer.begin_page(page)
        more, _ = story.place(text_area)  # fit as much as possible on this page
        story.draw(canvas)
        writer.end_page()

    writer.close()

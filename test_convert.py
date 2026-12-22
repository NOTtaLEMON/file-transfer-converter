import pymupdf
import pytest

from convert import MAX_MB, BadFileError, convert


def pdf_from(tmp_path, markdown):
    """Convert the text and return the opened PDF and the warnings."""
    path = tmp_path / "notes.md"
    path.write_text(markdown, encoding="utf-8")
    pdf_path, warnings = convert(path)
    return pymupdf.open(pdf_path), warnings


def all_text(pdf):
    return "".join(page.get_text() for page in pdf)


def test_long_document_flows_over_pages_without_losing_text(tmp_path):
    markdown = "\n\n".join(f"Paragraph number {i}." for i in range(200))
    pdf, _ = pdf_from(tmp_path, markdown)
    text = all_text(pdf)
    assert len(pdf) > 1
    assert all(f"Paragraph number {i}." in text for i in range(200))


def test_long_code_line_is_wrapped_not_cut_off(tmp_path):
    pdf, _ = pdf_from(tmp_path, "```\n" + "a" * 300 + "END\n```")
    assert "a" * 300 + "END" in all_text(pdf).replace("\n", "")


def test_heading_is_larger_than_paragraph(tmp_path):
    pdf, _ = pdf_from(tmp_path, "# Title\n\nBody")
    sizes = {}
    for block in pdf[0].get_text("dict")["blocks"]:
        for line in block["lines"]:
            for span in line["spans"]:
                sizes[span["text"]] = span["size"]
    assert sizes["Title"] > sizes["Body"]


def test_unclosed_code_block_still_creates_a_pdf_with_a_warning(tmp_path):
    pdf, warnings = pdf_from(tmp_path, "```\n# setup")
    assert "# setup" in all_text(pdf)
    assert len(warnings) == 1


def test_existing_pdfs_are_never_replaced(tmp_path):
    (tmp_path / "notes.md").write_text("# Hi", encoding="utf-8")
    (tmp_path / "notes.pdf").write_bytes(b"my only copy")
    first, _ = convert(tmp_path / "notes.md")
    second, _ = convert(tmp_path / "notes.md")
    assert (tmp_path / "notes.pdf").read_bytes() == b"my only copy"
    assert [first.name, second.name] == ["notes (1).pdf", "notes (2).pdf"]


@pytest.mark.parametrize(
    "name, content, message",
    [
        ("photo.png", b"\x89PNG", "not a Markdown file"),
        ("data.csv", b"name,age", "not a Markdown file"),
        ("notes.md", "# Café".encode("utf-16"), "not saved as UTF-8"),
        ("notes.md", b"a" * (MAX_MB * 1024 * 1024 + 1), "too big"),
    ],
    ids=["photo", "csv", "utf-16", "too big"],
)
def test_bad_files_are_refused_and_no_pdf_is_made(tmp_path, name, content, message):
    (tmp_path / name).write_bytes(content)
    with pytest.raises(BadFileError, match=message):
        convert(tmp_path / name)
    assert list(tmp_path.glob("*.pdf")) == []


def test_missing_file_is_refused(tmp_path):
    with pytest.raises(BadFileError, match="Can't find"):
        convert(tmp_path / "nope.md")

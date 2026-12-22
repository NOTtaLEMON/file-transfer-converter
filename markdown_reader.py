"""Reads Markdown text and turns it into HTML text."""

from html import escape


def heading_level(line):
    """Return 1 to 6 if the line is a heading, or 0 if it is not."""
    hashes = len(line) - len(line.lstrip("#"))
    if 1 <= hashes <= 6 and line[hashes:hashes + 1] == " ":
        return hashes
    return 0


def is_bullet(line):
    return line.startswith("- ")


def opens_code_block(line):
    """True for ``` or ```python, but not for ```code``` on a single line."""
    return line.startswith("```") and "`" not in line[3:]


def closes_code_block(line):
    return line.strip() == "```"


def heading_html(line, level):
    text = line[level:].strip()
    return f"<h{level}>{escape(text)}</h{level}>"


def paragraph_html(lines):
    text = " ".join(line.strip() for line in lines)
    return f"<p>{escape(text)}</p>"


def list_html(items):
    rows = [f"<li>{escape(item)}</li>" for item in items]
    return "\n".join(["<ul>", *rows, "</ul>"])


def code_html(lines):
    code = "\n".join(lines)
    return f"<pre><code>{escape(code)}</code></pre>"


def markdown_to_html(text):
    """Return the HTML, and a list of warnings to show the user."""
    html = []        # finished pieces of HTML
    paragraph = []   # lines of the paragraph we are still reading
    items = []       # items of the list we are still reading
    code = []        # lines of the code block we are still reading
    code_start = 0   # line number that opened the code block, 0 if not in one
    warnings = []

    for number, line in enumerate(text.splitlines(), start=1):
        # Inside a code block, only the closing backticks mean anything.
        if code_start:
            if closes_code_block(line):
                html.append(code_html(code))
                code = []
                code_start = 0
            else:
                if opens_code_block(line):
                    warnings.append(
                        f"Line {number} looks like a new code block, but the one "
                        f"opened on line {code_start} was never closed."
                    )
                code.append(line)
            continue

        opens_code = opens_code_block(line)
        level = heading_level(line)
        bullet = is_bullet(line)
        blank = line.strip() == ""

        # First, does this line end something we were still reading?
        if paragraph and (blank or level or bullet or opens_code):
            html.append(paragraph_html(paragraph))
            paragraph = []
        if items and not bullet:
            html.append(list_html(items))
            items = []

        # Then, what is this line itself?
        if opens_code:
            code_start = number
        elif level:
            html.append(heading_html(line, level))
        elif bullet:
            items.append(line[2:].strip())
        elif not blank:
            paragraph.append(line)

    # The file can end while something is still open.
    if paragraph:
        html.append(paragraph_html(paragraph))
    if items:
        html.append(list_html(items))

    if code_start:
        html.append(code_html(code))
        warnings.append(f"The code block opened on line {code_start} was never closed.")

    return "\n".join(html), warnings

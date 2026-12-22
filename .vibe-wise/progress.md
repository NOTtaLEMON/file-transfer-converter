# Learning Progress

## Parsing
- Introduced: what a parser is; CommonMark facts (space needed after # and -, 1-6 # levels, single newline continues a paragraph, blank line / heading / list item ends it, two trailing spaces or a backslash force a line break)
- Demonstrated understanding: classify a line by marker plus space; more # means a smaller heading; noticed that a newline alone is ambiguous; blank line separates paragraphs
- Demonstrated understanding (review): explained that without the end-of-file step, a file ending in a paragraph or list loses that text
- Needs reinforcement: single newline becomes a space, not nothing

## Separating reading from output
- Introduced: intermediate representation; HTML text vs a document tree; how existing converters do it
- Demonstrated understanding: noticed unprompted that a function per document type gets harder as formats are added; proposed HTML as the shared handover
- Needs reinforcement: weighing HTML text against a document tree
- Outcome: learner chose HTML text as the handover over the AI's suggested block list; reason not stated

## Finding bugs
- Introduced: passing tests only cover cases someone thought of
- Demonstrated understanding: found that fenced code blocks and HTML comments convert wrongly; also suggested emojis, which work; for convert.py found non-Markdown files, huge files and non-UTF-8 encoding
- Needs reinforcement: predicting the actual output before running

## Handling bad input
- Introduced: standard Markdown runs an unclosed code block to the end of the file; when a fixed rule beats an AI call
- Demonstrated understanding: proposed warning the user about an unclosed code block instead of silently fixing it, closing it only if they choose to ignore the warning; questioned whether AI was needed
- Demonstrated understanding: proposed that an odd number of ``` lines signals a missing one
- Introduced: state / state machine; false alarms vs missed cases
- Needs reinforcement: tracing code_start line by line; purpose of `continue` (both explained by AI, not answered); what the reader must remember inside a code block (not answered; AI proposed it, now implemented)

## Planning order
- Introduced: going end to end early exposes design problems sooner
- Demonstrated understanding: chose end to end; reason not stated

## PDF output
- Introduced: what PyMuPDF is; pagination (fill a page, continue while text remains); AGPL licence; comparing libraries on licence and running cost
- Demonstrated understanding: chose PyMuPDF and wrapping for long code lines; reasons not stated
- Needs reinforcement: the page loop in pdf_writer.py

## Validating input
- Introduced: encodings and UTF-8; upload limits; custom exceptions carrying a user-facing message
- Demonstrated understanding: bad input should stop with a direct message that makes the user supply a proper file; existing PDFs keep their name and the new one is numbered
- Needs reinforcement: why the size limit matters on a server (explained by AI)

## Git
- Introduced: commits, GitHub, .gitignore; a secret already committed stays in history; commit email is public on GitHub
- Demonstrated understanding: leave caches, private notes and API keys out of Git; reasons not stated
- Learner is setting up Git and making commits themselves (2026-12-22); do not run git init, add or commit for them unless asked

## Open items
Next step after Git: not chosen yet
Still undecided: HTML comments / raw HTML (currently shown as text)
Known gaps: bold/links, * bullets, numbered lists, nested lists, blank lines between bullets, fences of 4+ backticks

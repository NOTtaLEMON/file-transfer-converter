from markdown_reader import markdown_to_html


def html_of(text):
    html, warnings = markdown_to_html(text)
    assert warnings == []
    return html


def test_number_of_hashes_sets_heading_level():
    assert html_of("# Trip\n## Day two") == "<h1>Trip</h1>\n<h2>Day two</h2>"


def test_hash_without_space_is_plain_text():
    assert html_of("#notatag") == "<p>#notatag</p>"


def test_single_newline_becomes_a_space():
    assert html_of("We left early\nand reached by noon.") == (
        "<p>We left early and reached by noon.</p>"
    )


def test_blank_line_starts_a_new_paragraph():
    assert html_of("One\n\nTwo") == "<p>One</p>\n<p>Two</p>"


def test_bullets_share_one_list_even_at_end_of_file():
    assert html_of("- dosa\n- filter coffee") == (
        "<ul>\n<li>dosa</li>\n<li>filter coffee</li>\n</ul>"
    )


def test_minus_inside_a_line_is_not_a_bullet():
    assert html_of("I scored -5 in the quiz.") == (
        "<p>I scored -5 in the quiz.</p>"
    )


def test_html_in_the_input_is_shown_as_text():
    assert html_of("<script>") == "<p>&lt;script&gt;</p>"


def test_code_block_is_kept_exactly_as_written():
    text = "```python\n# setup\n\n    - x < 1\n```\nAfter"
    assert html_of(text) == (
        "<pre><code># setup\n\n    - x &lt; 1</code></pre>\n<p>After</p>"
    )


def test_code_block_ends_an_open_paragraph():
    assert html_of("Run this:\n```\nls\n```") == (
        "<p>Run this:</p>\n<pre><code>ls</code></pre>"
    )


def test_unclosed_code_block_is_closed_with_a_warning():
    html, warnings = markdown_to_html("Intro\n\n```\n# setup")
    assert html == "<p>Intro</p>\n<pre><code># setup</code></pre>"
    assert warnings == ["The code block opened on line 3 was never closed."]


def test_new_code_block_inside_an_open_one_gives_a_warning():
    text = "```\npip install app\n\n# Usage\n\n```python\nrun()\n```\n\nDone."
    html, warnings = markdown_to_html(text)
    assert warnings == [
        "Line 6 looks like a new code block, but the one opened on line 1 was never closed."
    ]
    assert html.endswith("<p>Done.</p>")


def test_two_missing_closings_are_noticed():
    text = "```\none\n```python\ntwo\n```js\nthree\n```"
    html, warnings = markdown_to_html(text)
    assert len(warnings) == 2


def test_two_properly_closed_code_blocks_give_no_warning():
    assert html_of("```\none\n```\n```python\ntwo\n```") == (
        "<pre><code>one</code></pre>\n<pre><code>two</code></pre>"
    )

import feedparser
import pytest

from src.common.html import feed_field, html_to_text


@pytest.mark.parametrize("html, expected", [
    ("<p>A</p>\n<p>B</p>", "A\n\nB"),
    ("<div>A</div>   <p>B</p>", "A\n\nB"),
    ("<p>A</p>\n  <pre>  x\n\n    y</pre>", "A\n\n  x\n\n    y"),
    ("<pre><code>    indented\n    second</code></pre>", "    indented\n    second"),
    ("<p>Example<br>next line</p><pre>def f():\n    return 1</pre>", "Example\nnext line\n\ndef f():\n    return 1"),
    ("New in version 2.1<ul><li>5 models</li></ul>3 fixes", "New in version 2.1\n\n5 models\n\n3 fixes"),
    ("<ul><li>Python 3<ol><li>12 fixes</li></ol></li></ul>", "Python 3\n\n12 fixes"),
    ("Price in 2026<table><tr><td>15 USD</td></tr></table>", "Price in 2026\n\n15 USD "),
    ("<b>News</b> from AT&T", "News from AT&T"),
    ("/search?a=1&lang", "/search?a=1&lang"),
])
def test_html_to_text(html, expected):
    assert html_to_text(html) == expected


@pytest.mark.parametrize("media_type, expected", [
    ("html", "Read the docs"),
    ("text", "<p>Read <b>the</b> docs</p>"),
])
def test_summary_copied_from_content_keeps_its_type(media_type, expected):
    entry = feedparser.parse(
        '<feed xmlns="http://www.w3.org/2005/Atom"><entry>'
        f'<content type="{media_type}">&lt;p&gt;Read &lt;b&gt;the&lt;/b&gt; docs&lt;/p&gt;</content>'
        "</entry></feed>"
    ).entries[0]

    assert feed_field(entry, "summary") == expected

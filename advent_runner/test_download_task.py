from advent_runner.download_task import puzzle_to_markdown


def test_puzzle_to_markdown_preserves_emphasis_and_example_layout():
    html = b"""<header>Navigation</header>
        <article class="day-desc">
            <h2>Day 3</h2>
            <p>Use <em>this</em> <code>x_y</code> &amp; <strong>that</strong>.<br>
            Type &lt;example&gt;.</p>
            <ul><li><a href="/2026/day/2">Previous day</a></li></ul>
            <pre><code>  x &lt; y

 z
</code></pre>
            <pre><code>
  #<em>##</em>
  <em>#</em>..
</code></pre>
        </article>
        <form>Answer</form>
        <article class="day-desc">
            <h2>Part Two</h2><p>Try <code>x<em>+</em>y</code> <code><em>5</em></code> times.</p>
            <p>Compare <code><strong>1</strong><em>2</em></code>.</p>
        </article>"""

    markdown = puzzle_to_markdown(html, "https://adventofcode.com/2026/day/3")

    assert markdown == (
        "## Day 3\n\n"
        "Use *this* `x_y` \\& **that**.\\\nType \\<example\\>.\n\n"
        "- [Previous day](https://adventofcode.com/2026/day/2)\n\n"
        "```\n  x < y\n\n z\n```\n\n"
        "```\n  ##️⃣#️⃣\n  #️⃣..\n```\n\n"
        "## Part Two\n\nTry `x`*`+`*`y` *`5`* times.\n\n"
        "Compare __`1`__*`2`*.\n"
    )

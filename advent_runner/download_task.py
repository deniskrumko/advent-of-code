"""Download the Advent of Code description or input for the selected puzzle."""

import argparse
import os
import re
from contextlib import closing
from http.client import HTTPException, HTTPSConnection
from itertools import groupby
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urljoin

from bs4 import BeautifulSoup, Comment, Tag
from markdownify import STRIP_ONE, MarkdownConverter

PROJECT_DIR = Path(__file__).resolve().parents[1]
AOC_HOST = "adventofcode.com"
EMPHASIS = {"em": "*", "i": "*", "strong": "__", "b": "__", "mark": "__"}


def code_fragments(element: Tag) -> list[tuple[str, str]]:
    fragments = []
    for node in element.find_all(string=True):
        if isinstance(node, Comment):
            continue
        marker = ""
        for parent in node.parents:
            if parent is element:
                break
            if parent.name in EMPHASIS:
                marker = EMPHASIS[parent.name]
                break
        fragments.append((marker, str(node)))
    return [
        (marker, "".join(fragment for _, fragment in group))
        for marker, group in groupby(fragments, key=lambda fragment: fragment[0])
    ]


class PuzzleConverter(MarkdownConverter):
    # The markdownify type stub omits its convert_* hooks.
    def convert_code(self, el: Tag, text: str, parent_tags: set[str]) -> str:
        if "_noformat" in parent_tags or not el.find(list(EMPHASIS)):
            return super().convert_code(el, text, parent_tags)  # ty: ignore[missing-attribute]

        spans = []
        for marker, fragment in code_fragments(el):
            delimiter = "`" * (1 + max(map(len, re.findall(r"`+", fragment)), default=0))
            if fragment.strip(" ") and (fragment[0] in " `" or fragment[-1] in " `"):
                fragment = f" {fragment} "
            spans.append(f"{marker}{delimiter}{fragment}{delimiter}{marker}")
        return "".join(spans)


def puzzle_to_markdown(html: bytes, url: str) -> str:
    page = BeautifulSoup(html, "html.parser", from_encoding="utf-8")
    articles = page.select("article.day-desc")
    if not articles:
        raise ValueError("no puzzle description found on the page")

    converter = PuzzleConverter(
        heading_style="atx",
        bullets="-",
        newline_style="backslash",
        strip_pre=STRIP_ONE,
        escape_misc=True,
    )
    parts = []
    for article in articles:
        for block in article.select("pre"):
            for node in block.find_all(string=True):
                if "#" in node and not isinstance(node, Comment) and node.find_parent("em"):
                    node.replace_with(node.replace("#", "#️⃣"))

        for element in article.select("a[href], img[src]"):
            attribute = "href" if element.name == "a" else "src"
            value = element.get(attribute)
            if isinstance(value, str):
                element[attribute] = urljoin(url, value)
        parts.append(converter.convert_soup(article).strip())
    return "\n\n".join(parts) + "\n"


def fetch_aoc(path: str, session: str, *, accept: str) -> bytes:
    headers = {
        "Accept": accept,
        "Cookie": f"session={session}",
        "User-Agent": "https://github.com/deniskrumko/advent-of-code (puzzle download)",
    }
    with closing(HTTPSConnection(AOC_HOST, timeout=30)) as connection:
        connection.request("GET", path, headers=headers)
        with connection.getresponse() as response:
            if response.status != 200:
                raise ValueError(f"Advent of Code returned HTTP {response.status}")
            return response.read()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", action="store_true", help="download the personal puzzle input")
    parser.add_argument("day_directory", metavar="YEAR/DAY_DIRECTORY")
    args = parser.parse_args()
    day_directory = args.day_directory
    match = re.fullmatch(r"([0-9]{4})/day_?([0-9]{1,2})", day_directory)
    if match is None or not 1 <= int(match[2]) <= 25:
        parser.error("day directory must have the form YEAR/day_DD or YEAR/dayD (days 1–25)")
    year, day = match[1], int(match[2])

    directory = PROJECT_DIR / day_directory
    if not directory.is_dir():
        raise SystemExit(f"Day directory does not exist: {day_directory}")

    destination = directory / ("input.txt" if args.input else "task.md")
    display_path = destination.relative_to(PROJECT_DIR)
    if args.input and (destination.exists() or destination.is_symlink()):
        print(f"Already exists: {display_path}")
        return

    session = os.environ.get("AOC_SESSION", "").strip()
    if not session:
        raise SystemExit("Set AOC_SESSION=<session cookie value> in .env")

    path = f"/{year}/day/{day}"
    try:
        if args.input:
            content = fetch_aoc(f"{path}/input", session, accept="text/plain")
        else:
            html = fetch_aoc(path, session, accept="text/html")
            content = puzzle_to_markdown(html, f"https://{AOC_HOST}{path}").encode("utf-8")

        with TemporaryDirectory(dir=directory) as temp_directory:
            replacement = Path(temp_directory) / destination.name
            replacement.write_bytes(content)
            if args.input:
                try:
                    destination.hardlink_to(replacement)
                except FileExistsError:
                    print(f"Already exists: {display_path}")
                    return
            else:
                replacement.replace(destination)
    except (OSError, HTTPException, ValueError) as error:
        raise SystemExit(f"Could not download {display_path}: {error}") from None
    print(f"Saved {display_path}")


if __name__ == "__main__":
    main()

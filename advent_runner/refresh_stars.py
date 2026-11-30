"""Refresh the Advent of Code progress section in README.md."""

import argparse
import json
import os
import re
import time
from contextlib import closing
from datetime import date
from http.client import HTTPException, HTTPSConnection
from pathlib import Path
from stat import S_IMODE
from tempfile import TemporaryDirectory

README = Path(__file__).resolve().parents[1] / "README.md"
FIRST_YEAR = 2015
REQUEST_DELAY_SECONDS = 15
ACCOUNT_ID = "207379"  # deniskrumko also owns the private leaderboard.
YEAR_URL = "https://github.com/deniskrumko/advent-of-code/tree/main/{year}"
PROGRESS_SECTION = re.compile(
    r"(^# Year to year progress 📈(\r?\n)).*?(?=^# |\Z)", re.MULTILINE | re.DOTALL
)
YEAR_ROW = re.compile(r"^- \[(\d{4})\]\([^\r\n]+\) (⭐+)\r?$", re.MULTILINE)


def fetch_stars(year: int, session: str) -> int:
    headers = {
        "Accept": "application/json",
        "Cookie": f"session={session}",
        "User-Agent": "https://github.com/deniskrumko/advent-of-code (README star refresh)",
    }
    try:
        with closing(HTTPSConnection("adventofcode.com", timeout=30)) as connection:
            connection.request(
                "GET", f"/{year}/leaderboard/private/view/{ACCOUNT_ID}.json", headers=headers
            )
            with connection.getresponse() as response:
                if response.status != 200:
                    raise ValueError(f"Advent of Code returned HTTP {response.status}")
                leaderboard = json.load(response)
        if str(leaderboard["event"]) != str(year):
            raise ValueError("the leaderboard returned a different year")
        member = leaderboard["members"].get(ACCOUNT_ID)
        stars = 0 if member is None else member["stars"]
        if type(stars) is not int or not 0 <= stars <= 50:
            raise ValueError("invalid star count")
        return stars
    except (OSError, HTTPException) as error:
        raise SystemExit(f"{year}: could not reach Advent of Code ({error})") from None
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        raise SystemExit(f"{year}: could not read leaderboard ({error})") from None


def update_readme(readme: Path, fetched: dict[int, int], *, all_years: bool) -> bool:
    original = readme.read_bytes().decode("utf-8")
    section = PROGRESS_SECTION.search(original)
    if section is None:
        raise SystemExit("README.md: missing Year to year progress section")

    stars_by_year = fetched.copy()
    if not all_years:
        stars_by_year = {
            int(year): len(stars) for year, stars in YEAR_ROW.findall(section[0])
        } | fetched

    lines = []
    for year, stars in sorted(stars_by_year.items(), reverse=True):
        if stars:
            lines.append(f"- [{year}]({YEAR_URL.format(year=year)}) {'⭐' * stars}")
    if lines:
        lines.append("")
    lines.extend(["This section is managed by `make refresh-stars`", "", ""])
    heading, newline = section.groups()
    updated = original[: section.start()] + heading + newline + newline.join(lines)
    updated += original[section.end() :]
    if updated == original:
        return False

    with TemporaryDirectory(dir=readme.parent) as directory:
        replacement = Path(directory) / readme.name
        replacement.write_bytes(updated.encode("utf-8"))
        replacement.chmod(S_IMODE(readme.stat().st_mode))
        replacement.replace(readme)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", nargs="?", default="CURRENT", metavar="CURRENT|ALL|YEAR")
    selection = parser.parse_args().year
    current_year = date.today().year
    if selection == "ALL":
        years = range(FIRST_YEAR, current_year + 1)
    elif selection == "CURRENT":
        years = (current_year,)
    elif re.fullmatch(r"[0-9]{4}", selection) and FIRST_YEAR <= int(selection) <= current_year:
        years = (int(selection),)
    else:
        parser.error(f"year must be CURRENT, ALL, or a year from {FIRST_YEAR} to {current_year}")

    session = os.environ.get("AOC_SESSION", "").strip()
    if not session:
        raise SystemExit("Set AOC_SESSION=<session cookie value> in .env")

    fetched = {}
    print("Fetching Advent of Code stars…", flush=True)  # noqa: T201
    for index, year in enumerate(years):
        if index:
            time.sleep(REQUEST_DELAY_SECONDS)
        stars = fetch_stars(year, session)
        fetched[year] = stars
        unit = "star" if stars == 1 else "stars"
        print(f"[{index + 1}/{len(years)}] {year}: {stars} {unit}", flush=True)  # noqa: T201

    updated = update_readme(README, fetched, all_years=selection == "ALL")
    print("README.md updated." if updated else "README.md is already up to date.")  # noqa: T201


if __name__ == "__main__":
    main()

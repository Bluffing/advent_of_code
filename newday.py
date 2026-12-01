"""Create a new day folder from the year's dayxz template and download its input.

Usage:
    python newday.py              # today's day and year
    python newday.py 5            # day 5 of the current year
    python newday.py 5 2025       # day 5 of 2025

The input download needs your adventofcode.com session cookie, read from the
AOC_SESSION env var or from a `.aoc_session` file next to this script
(gitignored). Get it from your browser's dev tools: Application > Cookies >
adventofcode.com > `session`.
"""

import os
import shutil
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = "dayxz"
USER_AGENT = os.environ.get("AOC_USER_AGENT", "advent_of_code newday.py (personal input fetcher)")


def read_session() -> str | None:
    session = os.environ.get("AOC_SESSION")
    if session:
        return session.strip()
    session_file = ROOT / ".aoc_session"
    if session_file.exists():
        return session_file.read_text().strip() or None
    return None


def fetch_input(year: int, day: int) -> str | None:
    session = read_session()
    if not session:
        print("! No session cookie (AOC_SESSION or .aoc_session): input not downloaded.")
        return None
    request = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(request) as response:
            return response.read().decode()
    except urllib.error.HTTPError as e:
        hint = {400: "session cookie expired or invalid?", 404: "puzzle not unlocked yet?"}.get(e.code, "")
        print(f"! Input download failed: HTTP {e.code} {hint}")
        return None


def main() -> None:
    today = date.today()
    day = int(sys.argv[1]) if len(sys.argv) > 1 else today.day
    year = int(sys.argv[2]) if len(sys.argv) > 2 else today.year

    year_dir = ROOT / str(year)
    template_dir = year_dir / TEMPLATE
    if not template_dir.is_dir():
        template_dir = ROOT / str(today.year) / TEMPLATE
    if not template_dir.is_dir():
        sys.exit(f"No template found at {year_dir / TEMPLATE}")

    name = f"day{day}"
    day_dir = year_dir / name
    if day_dir.exists():
        print(f"{day_dir} already exists, not touching the code.")
    else:
        day_dir.mkdir(parents=True)
        for src in template_dir.iterdir():
            dst = day_dir / src.name.replace(TEMPLATE, name)
            if src.suffix == ".py":
                dst.write_text(src.read_text().replace(TEMPLATE, name))
            else:
                shutil.copy(src, dst)
        print(f"Created {day_dir.relative_to(ROOT)}")

    input_file = day_dir / f"{name}_input.txt"
    if input_file.exists() and input_file.stat().st_size > 0:
        print(f"{input_file.relative_to(ROOT)} already has content, not re-downloading.")
        return
    puzzle_input = fetch_input(year, day)
    if puzzle_input is not None:
        input_file.write_text(puzzle_input)
        print(f"Downloaded input to {input_file.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env -S uv run --locked
"""Create new folder using template.

make new
"""

import os
import shutil
from pathlib import Path

RUNNER_DIR = Path(__file__).resolve().parent
PROJECT_DIR = RUNNER_DIR.parent
TEMPLATE_DIR = RUNNER_DIR / "template_task"
MAKEFILE_PATH = PROJECT_DIR / "Makefile"


def make_template() -> None:
    latest_year = sorted(f for f in os.listdir(PROJECT_DIR) if f.isdigit())[-1]
    days = sorted(f for f in os.listdir(PROJECT_DIR / latest_year) if f.startswith("day_"))
    latest_day = days[-1] if days else "day_00"

    new_day_number = int(latest_day.split("_")[1]) + 1
    new_folder = f"{latest_year}/day_{str(new_day_number).zfill(2)}"

    shutil.copytree(TEMPLATE_DIR, PROJECT_DIR / new_folder)
    print(f"Directory created: {new_folder}")  # noqa: T201

    with open(MAKEFILE_PATH, "r") as f:
        data = f.readlines()

    with open(MAKEFILE_PATH, "w") as f:
        f.writelines([f"CURRENT_DAY = {new_folder}\n"] + data[1:])


if __name__ == "__main__":
    make_template()

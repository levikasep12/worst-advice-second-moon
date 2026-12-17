#!/usr/bin/env python3
"""Write the one-line entry: the worst advice ever actually followed."""

import os

LINE = (
    "'Just wing it,' my boss said, so I improvised the forecast and "
    "promised our biggest client, in writing, a second moon by March."
)


def output_path() -> str:
    # The grader reads /output/entry.txt; locally fall back beside this file
    # (never the caller's working directory).
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

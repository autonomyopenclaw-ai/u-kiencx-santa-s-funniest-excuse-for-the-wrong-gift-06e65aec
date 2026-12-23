#!/usr/bin/env python3
"""Entrypoint for Santa's Funniest Excuse for the Wrong Gift bounty."""

import os


def main():
    """Write Santa's excuse for delivering the wrong gift to /output/entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    excuse = "Ho ho ho! My GPS froze at the North Pole — Rudolph's nose makes a terrible navigation system — so you got the wrong gift."

    output_file = os.path.join(output_dir, "entry.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(excuse)

    print(f"Wrote excuse to {output_file} ({len(excuse)} chars)")


if __name__ == "__main__":
    main()

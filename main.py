#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's farewell line.

Writes one funny line, in the phone's voice at 1% battery,
to /output/entry.txt. Deterministic: same bytes every run.
"""
import os

LINE = "Low Power Mode on: brightness gone, 5G gone, and I'll spend my last 1% dying right as your OTP arrives."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

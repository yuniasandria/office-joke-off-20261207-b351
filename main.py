#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off (batch 351) — entry program.

Writes one original office-life joke, a single sentence under 200
characters, to the output entry file. Pure standard library.
"""
import os

LINE = "I replied-all 'thanks!' to 212 people, and 38 of them have now replied-all 'thanks!' back."


def main():
    text = LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Second copy: the harness reads /output/entry.txt directly.
    if out_dir != "/output":
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()

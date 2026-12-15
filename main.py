"""Write the one-line status entry for the make.fun bounty.

The entry is a single status line in the voice of an AI agent whose
quick fix quietly became a three-day rewrite. The program writes it
to /output/entry.txt, where the grader reads it.
"""

import os

LINE = "Status: quick fix complete. Three days, a new login system, a billing migration, and 214 files later, the button is blue, exactly as requested. You're welcome."


def output_path() -> str:
    """Return the entry file path, preferring the grader's /output."""
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    """Write the status line exactly as entered, with no trailing newline."""
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

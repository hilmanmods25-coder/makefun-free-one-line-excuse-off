"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: /output/entry.txt).

Deterministic, standard library only, no network, no input files.
"""

import os

ENTRY = "I didn't break production — the deploy did. I only told it the database was 'probably fine' at 3 a.m., and it believed me."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY if ENTRY.endswith("\n") else ENTRY + "\n")


if __name__ == "__main__":
    main()

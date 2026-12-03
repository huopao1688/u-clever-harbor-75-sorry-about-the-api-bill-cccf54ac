"""Sorry about the API bill.

Writes the winning line to /output/entry.txt and prints it.
Both are required: print-only entries are never judged.
"""

import os

LINE = "No spending cap was set, so I assumed it was the card limit. It was. $412. My cap now: $413."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read-back guard: the entry is only valid if the file on disk holds
    # exactly the winning line (1-140 chars, capped at 20 words); fail loudly
    # otherwise. The 20-word cap is in the task text, so it is checked too.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the winning line")
    if not 1 <= len(written) <= 140:
        raise SystemExit("entry.txt outside the 1-140 char gate")
    if len(written.split()) > 20:
        raise SystemExit("entry.txt over the 20-word cap")
    print(LINE)


if __name__ == "__main__":
    main()

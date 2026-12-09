"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is a single message a person would actually set as their
auto-reply while away: warm, a little funny, and readable at a glance.
"""

import os
from pathlib import Path

LINE = "Out of office until Monday - I'm recharging somewhere Wi-Fi can't find me. Your email is safe; I'll reply sunburned."


def main() -> None:
    # The sealed scorer only accepts 1-120 characters; fail loudly here
    # rather than shipping an entry the gate would refuse.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise SystemExit("entry line must be 1-120 non-blank characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

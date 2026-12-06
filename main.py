"""Emit the 2027 job line: AI fixing the older AI's finished code."""

import os
from pathlib import Path

SETUP = "By 2027 AI will take my coding job, then spend its days fixing code "
PAYOFF = "written by a slightly older AI that also swore it was done."
ENTRY = SETUP + PAYOFF

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

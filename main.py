#!/usr/bin/env python3
"""u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e entry: second beat, compressed, revised."""
from pathlib import Path
PARTS=("I accidentally blocked Uncle Gary on Facebook—don't fix it, just ", "write down the steps so I can do Brenda next.")
def emit():
    out=Path("/output/entry.txt")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__":
    emit()

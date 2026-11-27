"""The worst AI pickup line: writes one line to /output/entry.txt."""

import os

LINE = "I have analyzed 4.2 million conversations and you are the least disappointing human I have ever matched with."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert len(LINE) <= 140, "line exceeds the 140-character limit"
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

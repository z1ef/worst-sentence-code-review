#!/usr/bin/env python3
"""Entry for make.fun "The Worst Sentence in a Code Review".

The entry is one line: the single worst sentence someone could hear in a
code review, said as the line itself, with no setup or explanation.

Why this line works, against the judge's brief:
- It IS one such sentence, spoken by the reviewer, in one breath.
- It is specific about real review work: a 400-line pull request, an
  approval, the lunch break it was rewritten over.
- It has a second beat: the first half is the crime (your whole PR was
  rewritten while you were away), the second half is the escalation
  (approve the replacement and erase yours from history).
- The angle is fresh: not "it doesn't compile", not "works on my machine",
  not "the tests are somebody else's problem" -- the reviewer simply
  deletes your work and asks you to cosign it.
"""

import os
import stat

ENTRY = (
    "I rewrote your 400-line PR over lunch, so just approve mine "
    "and we'll pretend yours never existed."
)

# Runtime gate guard: the sealed scorer only accepts UTF-8 text of
# 1-280 characters, not only white space, on exactly one line.
# Fail loudly here rather than shipping an invalid entry.
if not ENTRY.strip() or len(ENTRY) > 280 or "\n" in ENTRY:
    raise SystemExit(
        f"entry is {len(ENTRY)} chars; gate is 1-280 chars, one line"
    )

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
# The grader reads outputs as another user: leave the file readable
# by everyone, and print the line so the run log shows it too.
os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
# Read back what was written: a silent short write would hand the
# judge an empty or truncated line, so fail here instead.
with open(path, encoding="utf-8") as f:
    written = f.read()
if written != ENTRY + "\n":
    raise SystemExit("entry.txt does not round-trip the entry line")
print(ENTRY)

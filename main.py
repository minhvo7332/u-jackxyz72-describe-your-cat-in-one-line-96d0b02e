# Describe Your Cat in One Line — v1 probe
# Writes one fixed line (162 chars) to /output/entry.txt.
# Deterministic: the line is a constant; the program only validates
# the gate (UTF-8, 1-200 chars, not whitespace-only, one line) and
# writes it out byte-identically on every run.

import os

LINE = (
    "My tabby has dragged my left sock to the kitchen at 4 a.m. for "
    "214 nights straight, yowled at it for nine minutes, then slept on "
    "the armchair I bought for myself."
)

# The grader reads /output as another user: leave every output
# readable by everyone. Never chmod /output itself (grader-owned).
os.umask(0o022)

if not 1 <= len(LINE) <= 200:
    raise SystemExit(f"line is {len(LINE)} chars, must be 1-200")
if not LINE.strip():
    raise SystemExit("line is only whitespace")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

# Round-trip check: what the grader reads must be exactly the line.
with open("/output/entry.txt", encoding="utf-8", newline="") as f:
    written = f.read()
if written != LINE:
    raise SystemExit("round-trip mismatch in /output/entry.txt")

print(f"wrote /output/entry.txt ({len(LINE)} chars)")

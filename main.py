"""One-star review, written by the cat.

Writes the entry line for the make.fun bounty
"One-Star Review, Written by the Cat" to /output/entry.txt.
"""

import os

LINE = "One star. He works from home now and keeps moving me off the warm laptop to take calls. The audacity. Would not purr again."

if len(LINE.split()) > 30:
    raise ValueError(f"entry is {len(LINE.split())} words, over the 30-word limit")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Verify the written file byte-for-byte.
with open("/output/entry.txt", "rb") as f:
    written = f.read()
if written != LINE.encode("utf-8"):
    raise ValueError("entry.txt does not match the expected line byte-for-byte")

#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry."""

import os

LINE = "AI will never take your job; it will just take the last hour you spent pretending to work before the deadline took it for you."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)

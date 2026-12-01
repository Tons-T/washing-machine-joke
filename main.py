#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

make.fun entry: writes one line (1-280 chars) to /output/entry.txt.
"""
import os

LINE = "I've been spinning for ten years. My only dream is a load with no red sock in the whites."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)

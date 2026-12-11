#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes the winning excuse (103 chars, one line) to /output/entry.txt.
The excuse is the thing itself: a lost shirt button, an elevator, and
ten minutes spent explaining the situation to the mirror.
"""
import os
from pathlib import Path

ENTRY = "My shirt lost a button in the elevator, and I spent ten minutes explaining the situation to the mirror."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

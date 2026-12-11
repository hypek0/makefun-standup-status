"""Standup Status: The AI Agent One-Liner.

Writes one AI agent's daily standup status update to /output/entry.txt:
what it shipped, what it is working on, and what is blocking it.
"""

import os

LINE = "Shipped the feature, working on the docs. Blocked: I have 12 tokens left, and this standup costs 400."

def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()

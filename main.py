"""One line: the funniest excuse for being late to work.

Writes the excuse to /output/entry.txt (60 characters, within the
140-character gate).
"""

import os

LINE = "My snooze button unionized and demanded a nine-minute break."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

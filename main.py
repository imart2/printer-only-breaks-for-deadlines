"""Printer excuse entry for make.fun bounty u-crisp-walrus-32-the-printer-excuse-open-a4195cb8."""

import os

ENTRY = 'Sorry, the printer somehow only breaks for documents that matter; if this were 90 pages of terms and conditions nobody reads, it would already be done.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

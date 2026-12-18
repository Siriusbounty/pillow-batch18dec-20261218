"""Pillow alibi entry: the agenda held the head hostage, not the pillow."""

import os

ENTRY = "I did not keep you asleep; I was holding your head hostage until it stopped rehearsing tomorrow's meeting at 3 a.m., so blame the agenda, not me."
CAP = 160


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

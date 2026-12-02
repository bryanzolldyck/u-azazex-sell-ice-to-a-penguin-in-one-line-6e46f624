#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry."""

import os

ENTRY_LINE = "Forget the free stuff under your feet — this is hand-carved, glacier-aged, limited-edition ice, the only cube in Antarctica with a waiting list. Reserve yours before the emperor does."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()

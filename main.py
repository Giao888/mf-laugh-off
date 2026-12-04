"""A one-line laugh-off entry — a make.fun entry.

Writes the joke line to entry.txt.
"""
import os

TEXT = 'I finally folded my fitted sheet, by which I mean I wadded it into a ball with the confidence of a man signing a treaty.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

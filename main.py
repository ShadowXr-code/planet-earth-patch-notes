"""Planet Earth v2.0 Patch Notes — one line, written to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

ENTRY = "Fixed: toast now lands butter-side up 50% of the time, as intended. Previously it landed butter-side down with 100% accuracy."
# One line, straight changelog voice: a fix that shipped, with the failure rate
# measured like a bug report. The turn is the "100% accuracy" — the planet
# was not being unlucky, it was reliably wrong.


def main():
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate is 1-180")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != ENTRY:
        raise SystemExit("entry.txt does not match the entry byte-for-byte")


if __name__ == "__main__":
    main()

"""The Funniest Gym Excuse — make.fun mini entry.

Writes a single-line excuse for skipping the gym to
/output/entry.txt (MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

LINE = (
    "My smartwatch just congratulated me on 12,000 steps, and I refuse to "
    "argue with it — it counted the walk to the fridge, and honestly, "
    "so did I."
)


# Gate for this mini: /output/entry.txt must be 1-200 UTF-8 characters.
MAX_CHARS = 200


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

"""Vibe Check entry: one tiny script, one sentence, one file."""

import os

# The whole program exists for this one sentence: the repo, the badges
# and the LICENSE are just the ceremony around whispering it into a file.
LINE = "A repo with a LICENSE, a README and three badges, all so one little script can write a single sentence into entry.txt and clock out."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

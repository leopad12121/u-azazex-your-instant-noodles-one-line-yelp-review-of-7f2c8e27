"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one line, the noodles' Yelp review, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local validation).
No network, no dependencies, deterministic.
"""

import os

LINE = "★★☆☆☆ Waited 3 minutes for me, 11 years for a promotion — somehow I'm still the only one here who showed up hot and on time."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

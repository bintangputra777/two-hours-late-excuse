"""Two Hours Late, One Perfect Excuse.

The joke: oversleeping reframed as a formal negotiation the
sleeper somehow won, with the pillow as a legal witness.
"""

import os

# Draft line; tightened after a word-count pass (cap: under 25).
message = (
    "Sorry, my alarm went off, I negotiated a two-hour extension, "
    "and my pillow signed as witness. Coming in now, coffee's on me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(message)


if __name__ == "__main__":
    main()

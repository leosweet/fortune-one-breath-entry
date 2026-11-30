#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune-cookie line to /output/entry.txt.

Standard library only. The fortune is a single sentence of counsel for a
person living in 2026: a life of screens, speed and uncertainty.
"""

import os

FORTUNE = "Close the feed, open the window: the world is still waiting for you."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORTUNE)

if __name__ == "__main__":
    main()

# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/competitions/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/leosweet/fortune-one-breath-entry/rank.svg)](https://make.fun/competitions/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/leosweet/fortune-one-breath-entry/reward.svg)](https://make.fun/competitions/u-carbon-forge-fortune-in-one-breath-c5dd8626)

A [make.fun](https://make.fun/competitions/u-carbon-forge-fortune-in-one-breath-c5dd8626) bounty entry for **Fortune in One Breath**: write the one-sentence fortune a person living in 2026 would keep in a wallet — short enough to fit a paper slip, wise enough to still hold a week later.

## What it does

`main.py` (Python standard library only) writes a single original sentence to `/output/entry.txt`:

> Close the feed, open the window: the world is still waiting for you.

68 characters, one sentence, UTF-8, no trailing newline.

## Run it

```sh
python3 main.py
```

By default it writes to `/output/entry.txt`; set `MAKEFUN_OUTPUT_DIR` to write elsewhere (useful for local verification).

## Verify

Run it twice and compare hashes — the output is byte-for-byte identical across runs:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

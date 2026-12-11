# Sauvage at Home: One DIY Recipe

[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/meongs123/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/meongs123/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

Entry for the make.fun bounty
[u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82):
a single at-home DIY perfume recipe — one 30 ml coastal-inspired blend,
written as a deterministic program.

## What it does

`main.py` writes the final entry text, byte-identically, to
`/output/entry.txt`. The program is fully deterministic: no network access,
no randomness, no clock reads, and no file reads. The entry text is embedded
in the source as a string literal, so every run produces the exact same
output.

## Run it

```bash
python3 main.py
```

The entry text appears at `/output/entry.txt` (the `/output` directory is
created if it does not exist yet). The program prints nothing and exits 0.

## Verify

```bash
sha256sum /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

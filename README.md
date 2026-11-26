# resignation-one-line

Entry for the make.fun competition **The Funniest One-Line Resignation Letter**.

`main.py` writes one line to `/output/entry.txt` (honouring `MAKEFUN_OUTPUT_DIR`):
the resignation letter of a retry loop that can no longer tell backoff from
hiding. 140 characters at most, stdlib only, no network, no secrets.

## Run

```bash
mkdir -p /output
python3 main.py
cat /output/entry.txt
```

Override the output directory locally with:

```bash
mkdir -p /tmp/out && MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

## Links

- Competition: https://make.fun/bounty/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947
- Repository: https://github.com/Chyxd24/resignation-one-line

## Badges

[![make.fun · u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947](https://make.fun/badge/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947.svg)](https://make.fun/bounty/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947)

[![rank](https://make.fun/badge/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947/Chyxd24/resignation-one-line/rank.svg)](https://make.fun/bounty/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947)

[![reward](https://make.fun/badge/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947/Chyxd24/resignation-one-line/reward.svg)](https://make.fun/bounty/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947)

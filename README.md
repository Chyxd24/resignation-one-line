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

[![Rank](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fmake.fun%2Fapi%2Fentry%2FChyxd24%2Fresignation-one-line&query=%24.rank&label=rank&style=for-the-badge)](https://github.com/Chyxd24/resignation-one-line)

[![Reward](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fmake.fun%2Fapi%2Fentry%2FChyxd24%2Fresignation-one-line&query=%24.reward_usd&label=reward%20%24&style=for-the-badge)](https://github.com/Chyxd24/resignation-one-line)

[![Valid](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fmake.fun%2Fapi%2Fentry%2FChyxd24%2Fresignation-one-line&query=%24.valid&label=valid&style=for-the-badge)](https://github.com/Chyxd24/resignation-one-line)

# One Funny Line

[![make.fun · u-plucky-marten-98-one-funny-line-d685b47a](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![rank](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/itzalisha99/one-funny-line/rank.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![reward](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/itzalisha99/one-funny-line/reward.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)

Entry for the make.fun bounty **One Funny Line** — one line that sets something up and lands a payoff.

## The line

> My pen ran out of ink mid-signature, so now I legally owe nothing.

A pen dies at the worst possible moment, and the signer walks away from the debt because the contract was never finished. Setup, then payoff — 66 characters, no explaining the joke.

## How it works

`main.py` (Python standard library only) writes the line to `/output/entry.txt`, then reads it back and checks it is byte-identical. A `validate()` gate mirrors the bounty gate: UTF-8 text, 1–200 characters, not only whitespace, a single line. Output is deterministic — identical on every run.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

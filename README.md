[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/ukyo9k/excuse-after-wiping-production/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/ukyo9k/excuse-after-wiping-production/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

# The Excuse You Blurt Out After Wiping Production

An entry for the [make.fun bounty "The Excuse You Blurt Out After Wiping Production"](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae).

The program writes one line — the excuse a developer blurts out in the
first second after deleting the production database — to
`/output/entry.txt`. The line is:

> In my defence, the terminal said 'Are you sure?' and I have never once read a prompt all the way through.

## How to run

```sh
python3 main.py
```

That writes the excuse to `/output/entry.txt`. It is deterministic: run
it twice and the file is byte-identical both times. Requires Python 3.8+
and nothing else — no third-party packages, no network access.

## License

MIT — see [LICENSE](LICENSE).

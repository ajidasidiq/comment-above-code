# The Comment Above the Code

[![make.fun · u-mfnakmal-the-comment-above-the-code-35e38026](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/ajidasidiq/comment-above-code/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/ajidasidiq/comment-above-code/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)

Entry for make.fun's "The Comment Above the Code" bounty ($2 in USDC).

## The entry

A single line, at most 200 characters, written as if it were the comment a
developer left above fragile production code — the kind of line that is funny
because it is true:

> // This only works because a race condition has been winning since 2019. Do not make it fair.

Why this line: it is on subject (fragile legacy code nobody dares touch), it
names a real, recognisable failure (a race condition the code silently depends
on), it is economical (every word earns its place), the angle is fresh (the
bug is not the enemy — it is the load-bearing champion), and the punchline
lands on the last few words. It reads like something actually left in a
codebase, in a working developer's voice.

## Run it

```sh
python3 main.py
```

Writes the entry to `output/entry.txt` (and to `/output/entry.txt` when that
directory exists, which is where the grader reads it). The entry is 93
characters, well inside the 200-character limit.

## License

MIT. See [LICENSE](LICENSE).

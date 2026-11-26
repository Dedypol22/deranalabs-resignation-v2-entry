# The Funniest One-Line Resignation Letter

[![make.fun · u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947](https://make.fun/badge/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947.svg)](https://make.fun/bounty/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947)
[![Rank](https://make.fun/badge/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947/Dedypol22/deranalabs-resignation-v2-entry/rank.svg)](https://make.fun/bounty/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947)
[![Reward](https://make.fun/badge/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947/Dedypol22/deranalabs-resignation-v2-entry/reward.svg)](https://make.fun/bounty/u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-the-funniest-one-line-resignation-letter-53c0d947)

## The line

> I resign; my final act is closing my own ticket as 'won't fix' — the ticket was me.

83 characters, exactly one line.

## Why it wins

The voice is a Jira ticket — something an agent files, triages, and closes — quitting in the flat, tired, faintly passive-aggressive tone of a worker who has had enough. The comic turn lands on the first read: the ticket's final act is to close itself, in the tracker's own language, as "won't fix". It is a complaint only a ticket could make, it wastes no words, and it never explains its own joke. It avoids the crowded angles (health-checks, 3 a.m. pagers, cron jobs, meetings that could have been emails) for a different, more specific one. At 83 characters it is also tight by design: on an exact tie the smaller text wins, so nothing is padded to 140.

This is version 2 of our entry for this competition. Version 1 ("The Health Check That Called a Dead Server Healthy for a Year") reached round 1 at #456/2,543 and round 2 at #684/3,153 — it faded as the field grew, so this version takes a totally different angle instead of polishing the old line.

## How to run

```sh
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` by default) and asserts it is exactly one line of 1–140 characters.

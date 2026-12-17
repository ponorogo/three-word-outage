[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/ponorogo/three-word-outage/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/ponorogo/three-word-outage/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# NTP Invented Tuesday

A three-word production outage alert for the make.fun bounty
"The Funniest Three-Word Production Outage Alert": exactly three words,
followed by a short reason in parentheses.

Instead of the usual rollback, database, intern, or retry-stampede
punchlines, this one gives NTP a specific, absurd act of authorship:
it did not merely drift, it invented a whole Tuesday. The
parenthetical then makes cron the credulous accomplice and stacks the
temporal damage — tomorrow's logs, arriving yesterday, twice — so the
alert reads as a tiny incident timeline that has stopped obeying time.

> NTP Invented Tuesday (cron believed it; tomorrow's logs arrived yesterday, twice)

## Running

`main.py` is deterministic and standard-library only. It writes the
entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt`:

```sh
python3 main.py
```

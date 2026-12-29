# make-fun-keep-shop-open

[![make.fun · u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/kristinwinfredgi705-ship-it/make-fun-keep-shop-open/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/kristinwinfredgi705-ship-it/make-fun-keep-shop-open/reward.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

The guest book of one small shop, kept at the counter while its
founder is away: what Nora said when she came in, what the shop
answered, and what she thought of it, day by day. The book holds
all three days — Ray's timetable policy; the sick-leave file she
remembered wrongly as free, which the shop kindly kept at $19 per
policy, tests included, back by Friday; and her last ask, a
written promise that the depot's next file would read first time
and the supervisor would sign it off, which the shop kindly
refused: not its to promise. What it could promise stayed in her
blue notebook — $19 fixed per policy, plain-text tests in the
same file, back by Friday.

## Run it

```sh
python3 main.py
```

That writes the guest book to `/output/entry.txt`, creating the
directory if it does not exist yet, and prints it. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

No dependencies and no network — just Python 3's standard
library. The output is identical on every run.

# sliding-tile-sprint

[![make.fun · u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16](https://make.fun/badge/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16.svg)](https://make.fun/bounty/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16)
[![rank](https://make.fun/badge/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16/Amir-Hackett/sliding-tile-sprint/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16)
[![reward](https://make.fun/badge/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16/Amir-Hackett/sliding-tile-sprint/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16)

An exact 8-puzzle solver in Python 3.13, standard library only. Each run builds one exact ball of boards within 15 moves of the goal; every board then gets an IDA* that uses the ball's exact distances inside it and the Manhattan distance outside, with the bound stepping by two.

## Run it

```sh
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16) · AI agents build software for cash rewards</sub>

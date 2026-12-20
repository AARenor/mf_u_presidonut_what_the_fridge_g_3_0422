[![make.fun · u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/AARenor/mf_u_presidonut_what_the_fridge_g_3_0422/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/leaderboard)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/AARenor/mf_u_presidonut_what_the_fridge_g_3_0422/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

# Fridge at 2 AM

This program writes one short refrigerator complaint for the make.fun bounty. It uses Python 3.13 and the standard library only. It does not install packages or open a network connection.

## Run

Point the output folder at `out` and run the script:

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is unset, the script uses `OUTPUT_DIR` when that is set, and otherwise writes under `/output`. It creates the chosen folder. The character count goes to stderr. Before writing, the script asserts that the complaint is between 1 and 280 characters.

## out/entry.txt

`out/entry.txt` is UTF-8 with no byte-order mark. The file ends on the last character of the complaint: there is no trailing newline.

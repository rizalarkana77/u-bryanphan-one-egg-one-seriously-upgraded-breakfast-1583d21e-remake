# One Egg, One Seriously Upgraded Breakfast

![make.fun badge](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)
![rank](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/rizalarkana77/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e-remake/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/rizalarkana77/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e-remake/reward.svg)

Remake entry for the make.fun competition
[One Egg, One Seriously Upgraded Breakfast](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e).

One line (158 of 180 characters):

> Fry one egg on a lacy parmesan crisp until the cheese shatters and the yolk stays molten: salty crunch, runny gold -- two ingredients, pure breakfast theatre.

The upgrade is technique, not a sauce: the egg fries directly
on a lacy parmesan crisp, so the cheese becomes a shattering
salty crust under a molten yolk -- craving and simplicity in
one pan.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line
-- single plain-text line, at most 180 characters, no URLs or
hashtags -- then writes it atomically to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).
Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).

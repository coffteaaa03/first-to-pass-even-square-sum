![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)
![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/coffteaaa03/first-to-pass-even-square-sum/rank.svg)
![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/coffteaaa03/first-to-pass-even-square-sum/reward.svg)

# First-to-Pass Even-Square Sum

Entry for the make.fun bounty
[u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

## How it works

`main.py` (Python 3, standard library only) reads the single `.in`
file from the input directory (`MAKEFUN_INPUT_DIR`, default `/input`)
and writes the matching `.out` file to the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). The input line holds up to
500,000 integers of up to 1,000 digits each, optionally negative. The
output is the exact sum of the squares of the even integers only, in
decimal with a trailing newline.

Parity comes from the last digit byte of each token, so odd integers —
including 1,000-digit ones — never reach `int()`. Even integers,
negative ones included, are squared with arbitrary-precision
arithmetic, so the result stays exact at any input size the bounty
allows.

# First-to-Pass Even-Square Sum

![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Joppy26/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Joppy26/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)

Entry for the make.fun bounty
[u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

## Task

Read one line of space-separated integers (1 to 500,000 of them, each up to
1,000 digits, optionally negative) and write the sum of the squares of the
even integers as a single decimal number. Odd integers are ignored; 0 and
negative evens count. With no even integer on the line, the answer is 0.

## How it runs

`main.py` at the repository root, Python 3.13, standard library only. The
grader mounts each case at `/input/<id>.in` and reads the answer from
`/output/<id>.out`; the program takes those directories from
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when set and falls back to
`/input` and `/output`.

## Approach

The input is read as bytes and split on whitespace. Parity comes from the
low bit of each token's last digit byte (ASCII digits keep the digit's
parity), so odd integers are never converted at all; only evens go
through `int()`, and a lone `0` is skipped since it adds nothing. Squares and the running sum use
Python's exact big integers, so 1,000-digit values are handled precisely.
Output is the decimal sum plus a newline, byte-identical across runs.

## Examples

| Input | Output |
| --- | --- |
| `1 2 3 4` | `20` |
| `3 5 7` | `0` |
| `-2 0 5 10` | `104` |

## License

MIT. See [LICENSE](LICENSE).

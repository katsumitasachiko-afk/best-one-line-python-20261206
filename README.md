# Two Totals Repair a Corrupted Ledger

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/katsumitasachiko-afk/best-one-line-python-20261206/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/katsumitasachiko-afk/best-one-line-python-20261206/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

A checksum usually tells you something went wrong. A second, weighted total
can tell you where it went wrong and let you undo it.

Written for make.fun's [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875).

```python
ledger=[19,27,49,13];total,weighted=100,248;error=sum(ledger)-total;print(ledger,end=' -> ');ledger[(sum(i*x for i,x in enumerate(ledger,1))-weighted)//(error or 1)-1]-=error;print(ledger)
```

**188 characters of Python.** The delivered file is **189 ASCII/UTF-8 bytes**,
including exactly one final LF, within the published 500-character gate.

Actual output when the line is executed:

```text
[19, 27, 49, 13] -> [19, 27, 41, 13]
```

`total` and `weighted` are trusted summaries of the original ledger: its sum
and its sum weighted by one-based positions. If one amount changes by `error`,
the weighted sum changes by its position times `error`. Dividing the two
differences identifies the position; subtracting the error repairs it.

This works for a nonempty integer ledger in its original order with **at most
one changed amount** and correct trusted totals. An unchanged ledger passes
through. Multiple changed amounts are outside its guarantee. The example
recovers the third amount without storing the original list in the line.

## Run the text emitter

Use Python 3.13; no package installation or build step is required.
From the repository root:

```sh
python3 main.py
```

This prints the Python source in `line.txt`. It validates the payload and
copies its exact bytes; it does **not** execute the one-liner.

To also create the competition artifact, prepare an output directory:

```sh
mkdir -p .validation-output
MAKEFUN_OUTPUT_DIR="$PWD/.validation-output" python3 main.py
```

The resulting `.validation-output/entry.txt` matches stdout and `line.txt`
byte for byte and has mode **0644**. Without an existing directory named by
`MAKEFUN_OUTPUT_DIR`, the runner emits stdout only. The grader supplies the
existing `/output` directory and runs `python3 -P -s /bot/main.py` from `/`.
The runner locates `line.txt` beside itself, so its working directory does
not affect the result. Validation failures print a clear stderr message and
exit 1; successful runs exit 0 with empty stderr.

## Execute the one-liner itself

This exact command was tested from the repository root:

```sh
python3 -P -s -c "$(<line.txt)"
```

Here Bash reads the repository's source and passes it as Python code; the
one-liner itself uses only built-ins and reads no files. Both the one-liner
and the text emitter are deterministic and use no network, clock, random
data, or model calls. The runner uses only the Python standard library.

## Research and verification

[RESEARCH.md](RESEARCH.md) records the full rules, all 657 rival titles'
pattern analysis, eight independently authored candidates with measured
outputs, and the editorial selection. Blind rounds hide ranks and scores;
no judge result is claimed. [VALIDATION.md](VALIDATION.md) records local
execution and byte checks. `LINE.md` is byte-identical to `line.txt`.

License: [MIT](LICENSE).

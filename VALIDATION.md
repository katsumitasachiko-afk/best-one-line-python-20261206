# Local validation — Best One Line of Python

Validated on 6 December 2026. These are measured local results, not a make.fun
grade or judge verdict. The same final entry was tested with **CPython 3.12.3**
and **CPython 3.13.18**, using only the standard library.

## Payload

```python
ledger=[19,27,49,13];total,weighted=100,248;error=sum(ledger)-total;print(ledger,end=' -> ');ledger[(sum(i*x for i,x in enumerate(ledger,1))-weighted)//(error or 1)-1]-=error;print(ledger)
```

| Check | Measured result |
| --- | --- |
| Code character count, excluding LF | **188** |
| Complete file character / byte count | **189 / 189**, including LF |
| Published gate | 1–500 characters; passes including LF |
| UTF-8 strict decode | Pass; final payload is ASCII |
| Physical code lines | Exactly 1 |
| Terminal newline | Exactly one LF, byte `0a` |
| Extra LF, CR, control / format / Unicode line separators | None |
| Nonempty Python AST | Pass on both interpreters |
| Imports in the one-liner | None; built-ins only |
| `LINE.md` versus `line.txt` | Byte-identical |

SHA-256 of both complete payload files:

```text
769a75ecd0c16de5b6aa6446e74e2e22e41544f818d4617935da7d23f2d825c2
```

## Runner checks

The full verification script was authored with a file-tool call at
`../best-one-line-python-20261206-work/verify-entry.py`. It captures stdout
and stderr separately, checks return codes, and compares raw bytes with
assertions. Executed from the work directory:

```sh
python3 -P -s verify-entry.py
./python/bin/python3 -P -s verify-entry.py
```

Both completed with **ALL LOCAL CHECKS PASSED**. The second interpreter is
Python 3.13.18, whose archive digest was verified against its official release
metadata; provenance is recorded in RESEARCH.md.

The following results hold separately for **each** interpreter:

| Check | Result |
| --- | --- |
| `python3 main.py`, two independent processes | Both exit 0; stdout identical to each other and `line.txt` |
| `python3 -P -s` with absolute `main.py` path, twice | Both exit 0; exact source bytes |
| Absolute runner path with cwd `/` | Exit 0; same bytes, proving script-relative source resolution |
| Stderr for every successful subprocess | Empty |
| Fresh `.validation-output` directory inside the repo | Created for the test, initially empty |
| `MAKEFUN_OUTPUT_DIR` pointing there | `entry.txt == stdout == line.txt`, byte for byte |
| Output file under process umask `077` | Mode **0644** |
| Overwrite an existing output changed to mode `0600` | Bytes correct; final mode restored to **0644** |
| Output directory contents | Only `entry.txt` |
| Environment unset, missing directory, or regular-file destination | Stdout only; no extra directory or cwd `entry.txt` created |
| Test output cleanup | `entry.txt` and `.validation-output` removed before verification exited |

The runner reads and validates the payload, writes an artifact only into an
existing requested directory, and emits the original bytes without trimming
or formatting. The grader supplies `/output` as that directory.

## Execute the actual one-liner

The verifier passed the exact contents of `line.txt`, minus its terminal LF,
as the `-c` argument to `python3 -P -s`. It ran the line twice in independent
processes per interpreter. All four runs exited **0** with **empty stderr**
and identical stdout:

```text
[19, 27, 49, 13] -> [19, 27, 41, 13]
```

The captured string, including its final newline, was exactly:

```text
'[19, 27, 49, 13] -> [19, 27, 41, 13]\n'
```

The README's exact Bash command was also executed successfully from the repo
root with system Python 3.12.3, producing the same displayed output:

```sh
python3 -P -s -c "$(<line.txt)"
```

The Bash wrapper reads the source file; the Python one-liner itself performs
no file reads or writes and uses no network, clock, random data, or models.

## Validation failures and proof of text-only emission

For each interpreter, **30 malformed or disallowed payloads** were checked
through both `validate_payload` and `main`. The tests replace the read bytes
in memory; no entry file is modified.

Cases cover empty and whitespace-only text; missing, duplicate, or interior
LF; CR, tab, NUL, DEL, form feed, vertical tab, U+0085, U+2028, U+2029,
zero-width formatting, BOM; invalid UTF-8; invalid syntax; comment-only text;
third-party imports; relative imports; dynamic imports and aliased import
helpers; and 501-character text. Every case returns **1**, writes **no stdout**,
and supplies a clear, single-line stderr message beginning `Entry error:`.

**Six valid inputs** were accepted per interpreter: the final entry, static
standard-library imports (including a dotted module), a 500-character boundary
case, and `raise RuntimeError('must never execute')` as source text. In each
case, `main` returned **0**, emitted the exact supplied bytes, and kept stderr
empty. The raising statement being emitted successfully proves that the runner
does not execute the payload. Dynamic import helpers are rejected so import
validation can rely on static module names.

## Genuine runner revision

The initial full `main.py` write was tested on Python 3.13.18: two correct
deterministic emissions and eight invalid-input rejections. A probe found that
`__import__('numpy')` was accepted as text despite its non-standard import.
In a separate edit operation, the runner gained rejection of dynamic import
helpers and their obvious aliases. The final cross-version verification above
ran after that revision and rejected the probe and related cases.

`line.txt` was written only after candidate selection and has not changed:
its first write already contained the selected, executed 188-character C1.
There was no replacement of a drafted payload requiring a later line edit.

## Verify the useful behavior, beyond the fixed example

Each interpreter executed **82 repair cases** using the same one-liner with
only the literal ledger and trusted totals replaced:

- Original integer ledgers of lengths 4, 5, 3, and 1, including zero, negative,
  and very large values.
- Every position independently changed by each of `-10**20`, `-31`, `-1`,
  `1`, `8`, and `10**20`: 78 single-error cases.
- The four unchanged ledgers.

All **164 cross-version cases** printed their supplied input followed by the
correct original ledger, with exit 0 and empty stderr. This tests actual
correction, both error signs, arbitrary precision, and the zero-error guard.
It establishes behavior under the stated at-most-one-error assumptions;
the line makes no multi-error repair guarantee.

## Resources and metadata

For each interpreter, the runner and one-liner were additionally executed
from `/` in children restricted to **one available CPU**, a **512 MiB address
space ceiling**, and **5 seconds CPU time** per child. Both exited 0 with
correct output and empty stderr. Combined measured wall times for the two
children were **0.079 s** (3.12.3) and **0.067 s** (3.13.18), well inside the
published 60-second wall budget. These are local resource checks; the pinned
grader container and its full filesystem/network isolation were not run here.

The verifier also confirmed:

- All three README badge lines exactly match the requirement template after
  owner/repo substitution, including its UTM links.
- The README's code and displayed output match the actual payload and result.
- `package.json` has the requested name and `.makefun/owner.json` has exactly
  the provided wallet object followed by LF.
- RESEARCH.md contains all eight authored candidate lines, with C1 matching
  the delivered payload.

Research scores are editorial judgments. The tests here establish local code
and artifact behavior; no model judge was called and no entry was submitted.

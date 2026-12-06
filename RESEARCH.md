# Research before code — Best One Line of Python

Date: 6 December 2026. Builder: Sol.
Competition: `u-mfnakmal-best-one-line-of-python-04eb5875`.

This file was first written while the target repository was empty, before
candidate code, `line.txt`, `LINE.md`, or `main.py` was built. Subsequent
sections will record the full title analysis, executed candidates, selection,
and measured validation results. Statements marked planned are not test results.

## Sources read

- The complete local `../best-one-line-python-20261206-work/requirements.json`.
  Its single long JSON line exceeded the Read tool's per-line display limit;
  a JSON parse and wrapped rendering were read in consecutive sections,
  including every deliverable, check, deadline, and submission template.
- The local `competition.json`, parsed in full; all 657 submission titles,
  the full rules string, the resolution criteria, and the bundle metadata.
- The local `leaderboard-live.json`, including its blind-round notice.
- Our earlier `last-slice-one-line-20261206` and
  `indonesia-in-one-line-20261206`: each `main.ts`, `line.txt`, `README.md`,
  `package.json`, and complete `RESEARCH.md`.
- The workspace instructions supplied from `/home/hatch/AGENTS.md`.

The competition inputs are snapshots supplied for this build. No new public
rank, winner, model verdict, or rival artifact has been obtained.

## Brief and exact gate

Invent one physical line of Python that gives an unexpected and useful result.
The line must make sense and work as written, with no explanatory preamble
inside the delivered text. A short, legible idea should carry its own value.
The sponsor's prose describes a plain-text entry; the actual program harness
requires a repository whose runner writes that text to `/output/entry.txt`.

Exact rule, quoted from `competition.json.rules`:

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 500 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

Thus the published cap is **500 characters**, not 280. The build will still
aim for at most 280 code characters and count both code and final LF. The
user additionally requires exactly one code line followed by exactly one LF,
valid Python 3.13, standard library only, deterministic output, no network,
file reads, clock, randomness, or model calls in the one-liner itself.

The runner is a text emitter. It may read the repository's `line.txt` and
write `entry.txt`; it must not execute the one-liner. The sandbox runs
`python3 -P -s /bot/main.py` from `/`, with `/bot` read-only and `/output`
writable, 1 CPU, 512 MB, 64 processes, and a 60-second wall limit. Successful
output files must have mode 0644. The chosen source path must be relative to
the runner, not the process working directory.

## Judge priorities and ranking

The full published judge brief has an initial eligibility/value criterion
followed by the four axes requested in the build brief:

1. Be one line of Python doing something surprising, clever, or useful;
   a line combining surprise and usefulness defeats one supplying only one.
2. Surprise on a first read: an unexpected insight rather than a stunt.
3. Usefulness or cleverness beyond novelty: a real job or reusable insight.
4. Run as written: valid syntax and complete, correct behavior.
5. Tightness with legibility: each character earns its place.

The candidate score table will use **S/U/R/T**, the four axes in that order,
plus **O**, originality relative to the visible title patterns. All such
scores will be Sol's editorial judgments, not judge outputs or predictions.
Totals are only an aid; the first substantive difference in the ordered
criteria takes priority unless a later difference is much larger.

The published house judge routes calls to `z-ai/glm-5.3-flash`; metadata
records `superbot`, high reasoning, at most 12,100 output tokens. Pairings
have both A/B orders, margin 1–5, call shares `0.5 + margin/10` for the winner,
and a game's share is the mean. There are three house anchors, three Swiss
rounds, and a playoff among the top three. A Bradley–Terry fit determines
rates; playoff participants place above other finalists, who place above cut
entries. Exact ties use playoff games, then fewer artifact bytes, then receipt.

The final field includes the top 500 rated entrants from the development
standings and unrated valid entries. Under blind rounds, the latest judged
round stands in for that development board. A short file alone does not win.

## Blind rounds and evidence limits

The snapshot contains **657 submissions from 645 distinct hunters**:
656 have status `passed`, one `verifying`. Every submission has
`sourceWithheld = true` and an empty artifact link. Titles can name techniques
or even contain code, but they are not verified copies of hidden `entry.txt`.

The leaderboard's `entries = []` means no public rows are revealed. It does
**not** mean zero rivals. Metadata says `metrics_withheld = true`,
`scores_visible = false`, `placements_held = true`, `resultsOut = false`,
`winner = null`, and `blindRounds.judged = 0`. No actual winning line or rival
ranking is available to study. Receipt order is not rank; `passed` is not
evidence that an entry is good or won.

| Round | UTC cutoff | WIB cutoff |
| --- | --- | --- |
| 1 | 2026-12-06 16:12:46 | 6 Dec 23:12:46 |
| 2 | 2026-12-07 00:11:23 | 7 Dec 07:11:23 |
| Final | 2026-12-07 08:10:00 | 7 Dec 15:10:00 |

Entries pass checks and wait. Each round uses completed grades available
when judging begins, no later than 15 minutes after its cutoff. Each entrant's
latest entry, or explicitly selected final, is the one counted. Before the
final, entrants can see their own result and five neighbors on each side,
not the whole board. Generic live-development language is overridden by this
competition's explicit blind-round notice. The entry deadline is 08:10 UTC;
the later 08:40 escrow deadline is not extra submission time.

Entry is free; the prize is $2 USDC for first place. These are published terms,
not a claim about our entry's eventual result.

## What the earlier house entries teach

The two earlier runners read bytes beside their entrypoint, emit those exact
bytes, and explicitly chmod their output to 0644. This runner will adapt that
structure to Python and add the validations requested in this task. The
earlier fallback of writing to the current directory is unnecessary here:
this brief requests a file only when `MAKEFUN_OUTPUT_DIR` is an existing
directory. Their payloads and creative ideas will not be reused.

Their research usefully distinguishes observed title counts from hidden
artifact contents, editorial scores from model scores, and validated text
from validated runtime behavior. Their revisions also show why a vivid idea
must survive a literal reading. Here, a Python trick needs a real, measured
result and an honest account of its assumptions.

## Next research steps (planned at this initial write)

1. Extract and classify every one of the 657 titles programmatically, using
   explicit case-insensitive patterns and an unknown/generic bucket.
2. Record common techniques, classic ideas already named, and gaps in titles.
3. Author 8–10 new, runnable candidates; execute each under `python3 -P -s`,
   capture the real stdout/stderr and exit status, and compare S/U/R/T/O.
4. Choose the strongest, then build the entry files and test the runner twice
   with a genuine intervening edit.

The builder's authorized endpoint is a pushed public GitHub repository with
verified About settings. The coordinator performs subsequent competition
operations. No entry has been sent in this session.

## Programmatic study of all 657 titles

Executed `python3 ../best-one-line-python-20261206-work/analyze-rivals.py`.
It parses every object in `competition.json.submissions`, asserts both the
array length and `submissionCount` are 657, and counts each title once per
matching family using `re.search(pattern, title, re.I)`. It does not execute
any rival code. The 645-hunter count comes from a set of the `hunter` fields.

Titles matching the two-word adjective/noun pattern are first treated as
uninformative. This prevents names such as “Prime Ion” being miscounted as
prime algorithms. Then the first matching technique supplies an exclusive
primary cluster. All matching techniques also supply overlapping counts.
Generic competition titles and residual unclear titles have explicit buckets.
The primary counts below sum to **657**, so no submission is dropped.

| Technique or title bucket | Exclusive primary count | Overlapping mentions |
| --- | ---: | ---: |
| Generic competition / entry title | 156 | — |
| Uninformative two-word title | 125 | — |
| Other / unclear from title | 8 | — |
| Recursive flattening | 31 | 31 |
| Sierpinski / Rule 90 / Pascal mod 2 | 23 | 23 |
| Mandelbrot | 22 | 22 |
| Word frequency / word histogram | 17 | 17 |
| Pi / BBP | 14 | 14 |
| Web / HTTP / file server | 14 | 14 |
| Deduplication / duplicate finding | 12 | 15 |
| Calendar / weekday / Computus | 12 | 12 |
| Primes / primality | 11 | 11 |
| Luhn / card validation | 10 | 10 |
| CSV / table conversion | 10 | 10 |
| Birthday paradox | 8 | 8 |
| Quine / self-reproduction | 8 | 10 |
| Fibonacci | 8 | 8 |
| Sparkline / generic bar chart | 7 | 15 |
| Duplicate files / disk size | 7 | 8 |
| Merge / key-value dict construction | 6 | 6 |
| Sudoku | 6 | 6 |
| Quicksort | 6 | 6 |
| Password / passphrase generation | 6 | 6 |
| JWT decoding | 6 | 6 |
| Natural filename sorting | 6 | 6 |
| Moon phase | 6 | 7 |
| Game of Life | 5 | 5 |
| Other arithmetic / small utilities | 5 | 5 |
| Edit / Levenshtein distance | 5 | 5 |
| Eight queens | 4 | 4 |
| Collatz | 4 | 4 |
| Regex engine / run-length encoding | 4 | 4 |
| Clock / reminders / cron | 4 | 4 |
| Bracket balance | 3 | 3 |
| Benford | 3 | 3 |
| IBAN | 3 | 3 |
| FizzBuzz | 3 | 3 |
| Monty Hall | 3 | 3 |
| Rational enumeration / repeating decimal | 3 | 3 |
| Maze | 3 | 3 |
| Donut / torus | 3 | 3 |
| TOTP | 3 | 3 |
| Anagrams | 2 | 2 |
| Smallest missing positive | 2 | 2 |
| Armstrong numbers | 2 | 2 |
| Topological / dependency order | 2 | 2 |
| Shared-iterator chunking | 2 | 2 |
| Dijkstra / shortest path | 2 | 2 |
| Miscellaneous explicitly named ideas | 42 | 47 |

These are operational pattern counts, not a semantic oracle or a ranking.
For example, a word histogram can also match “bar chart”; a lunar calendar
can match both calendar and moon; self-reproducing primes can match both
primes and self-reproduction. “Pi digits” used only as quicksort input was
excluded from the Pi-algorithm pattern. Flat-list-to-dict was assigned to
dictionary construction rather than recursive flattening. Code-bearing
titles with recognizable syntax were included in the relevant families.

The eight residual titles are submission numbers **7, 52, 53, 148, 267,
369, 500, 571**. The last two name email extraction and nameless recursion
without enough detail for the chosen specific families. No missing family
was silently presented as a rare or new idea.

The exact patterns for the dominant families, in Python regex notation:

```text
flatten|flattener|lambda x:\[.*isinstance\(.*list
sierpinski|rule\s*90|x&y|i&j|operator draws a fractal
mandelbrot|z:=z\*z\+c
word.{0,15}(?:frequency|histogram|bar.chart)|word.histogram|top.?10 word|word.length histogram|counter\(|most_common\(|uniq -c
\bpi\b(?! digits)|\bbbp\b|1/16\*\*k
(?:web|http|file|api) server|http\.server|httpserver|serve_forever
dedup|\bdedupe\b|\buniq\b|dict\.fromkeys|duplicate finder
sparkline|bar chart|labelled bar|▁▂▃▄▅▆▇█
```

Concrete observed titles include #1 “Mandelbrot in one line”, #2 “Eight Queens
in One Line”, #3 “Non-mutating deep merge”, #4 “Braille Sparkline One-Liner”,
#15 “A 31-character quine”, #21 “fzf in one line: type chk, get git checkout”,
and #477 “Dijkstra in one line: shortest path A-C-B-D-E-F = 12”. They identify
occupied ideas, not known winners. Their code was not copied or adapted.

### Originality decisions

Avoid the named classics: recursive flattening, both fractals, queens, quines,
FizzBuzz, Pi/BBP, prime sieves, Sudoku, Life, Collatz, Luhn, IBAN, JWT,
quicksort, natural sort, Fibonacci, birthday/Monty Hall, and one-call servers.
Some are useful, but reproducing a known one-liner cannot meet this task's
originality requirement. Anonymous recursion alone is also well represented.

The following searches run over **all 657 titles**, including generic ones.
Each result is **0 matches**. They motivate eight fresh compositions rather
than establish that nobody anywhere, or inside a hidden entry, used the idea.

| Candidate direction | Exact case-insensitive search pattern |
| --- | --- |
| Two-total repair | `checksum\|syndrome\|weighted.{0,15}(?:sum\|total)\|ledger\|corrupt\|repair` |
| Cent apportionment | `apportion\|largest remainder\|penny\|pennies\|rounding\|invoice` |
| Unique path suffixes | `unique.{0,10}suffix\|suffix.{0,10}(?:path\|file)\|disambiguat` |
| Distinguishing columns | `candidate key\|distinguish\|unique.{0,15}columns?\|minimal.{0,15}columns?` |
| Shared meeting slots | `availability\|free slots?\|meeting\|schedule intersection` |
| Conversion-rate inference | `exchange\|conversion rate\|rounded prices?` |
| Identifier normalization | `nfkc\|normalization\|normalisation\|identifier\|unicode.{0,15}collision` |
| Cohort reidentification | `re.identif\|cohort\|anonymi[sz]\|anonymity\|privacy` |

The backslashes before pipes in this Markdown table escape table separators;
the executed regular expressions use ordinary `|` alternation. An exploratory
`anonym` search initially matched five anonymous-recursion titles; inspecting
them showed the false positive, so the final privacy search uses the more
specific pattern shown above. This is a correction to the classifier, not
evidence of five privacy competitors.

## Eight authored candidates and real execution results

All eight expressions below were written in a file-tool call to
`../best-one-line-python-20261206-work/evaluate-candidates.py`, then executed
in independent subprocesses using `-P -s -c`. Each was run twice with system
**Python 3.12.3**, then twice with **Python 3.13.18**. All 32 executions
returned **0**, had **empty stderr**, and produced the corresponding stdout
below byte for byte. Each candidate parses with `ast.parse`, is one physical
code line, and remains below 280 characters even with its final LF.

Python 3.13.18 came from the official `astral-sh/python-build-standalone`
GitHub release `20261201`, asset
`cpython-3.13.18+20261201-x86_64-unknown-linux-gnu-install_only.tar.gz`.
The downloaded archive's SHA-256 matched the release API's asset digest:
`74476ed07c13f985dec8d55715c71154c1b2e88c9bcd0ef3c3ed39e8e14fef0c`.
This is build tooling outside the entry repository, not an entry dependency.

### Scoring, explicitly editorial

**Every score in this table is Sol's own editorial judgment, 1–5 per axis,
not model-judge data, measured popularity, a win rate, or a rival result.**
S = surprise, U = usefulness/insight, R = runs as written, T = tightness and
legibility, O = originality relative to the observed title patterns.
All eight satisfy the initial one-line/value criterion. O is an additional
build consideration, not a sixth official judge criterion. The total is a
convenience and does not override S, then U, then R, then T.

| Candidate | Code characters | S | U | R | T | O | Total /25 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **C1: two totals repair a ledger** | **188** | **5** | **5** | **5** | **4** | **5** | **24** |
| C2: no lost cent | 209 | 3 | 5 | 5 | 3 | 4 | 20 |
| C3: shortest unambiguous path labels | 192 | 3 | 5 | 5 | 4 | 4 | 21 |
| C4: minimal identifying columns | 226 | 4 | 5 | 5 | 3 | 5 | 22 |
| C5: bit calendars | 159 | 3 | 4 | 5 | 4 | 4 | 20 |
| C6: rounded prices reveal an interval | 158 | 4 | 4 | 5 | 4 | 5 | 22 |
| C7: colliding identifiers | 179 | 4 | 4 | 5 | 4 | 4 | 21 |
| C8: linked cohort disclosure | 167 | 3 | 4 | 5 | 5 | 4 | 21 |

### C1 — two totals repair one changed ledger amount — selected

```python
ledger=[19,27,49,13];total,weighted=100,248;error=sum(ledger)-total;print(ledger,end=' -> ');ledger[(sum(i*x for i,x in enumerate(ledger,1))-weighted)//(error or 1)-1]-=error;print(ledger)
```

Real stdout, ending in one LF:

```text
[19, 27, 49, 13] -> [19, 27, 41, 13]
```

188 code characters / 189 ASCII bytes including LF. A total normally only
flags a discrepancy; the weighted total turns the discrepancy into its
address. The output shows a repair rather than just claiming cleverness.
The `error or 1` denominator also lets an unchanged nonempty ledger pass
through: the moment difference is zero and the final element loses zero.
The assumptions are trusted original totals, original order, and at most
one changed integer amount. Multiple errors are outside its guarantee.

### C2 — apportion whole cents without losing the remainder

```python
weights=[19,19,19];cents=100;q=[divmod(cents*w,sum(weights))for w in weights];order=sorted(range(len(q)),key=lambda i:(-q[i][1],i));print([a+(i in order[:cents-sum(a for a,b in q)])for i,(a,b)in enumerate(q)])
```

Real stdout:

```text
[34, 33, 33]
```

209 characters, 210 bytes with LF. Useful integer-only allocation, with stable
ties by original index; the displayed portions sum to 100. It needs nonnegative
integer weights of positive sum and nonnegative cents. Largest-remainder
apportionment is established mathematics; this expression was composed here.
It is less surprising on first read and the repeated sums cost legibility.

### C3 — shortest labels that still distinguish paths

```python
paths=[p.split('/')for p in['a/app/config.py','b/app/config.py','b/app/main.py']];print([next('/'.join(p[-n:])for n in range(1,len(p)+1)if sum(q[-n:]==p[-n:]for q in paths)==1)for p in paths])
```

Real stdout:

```text
['a/app/config.py', 'b/app/config.py', 'main.py']
```

192 characters, 193 bytes with LF. A concrete editor/log-labeling utility:
the unique basename stays short while colliding ones gain enough context.
It operates on literal slash-separated strings and reads no filesystem.
It assumes distinct input paths; exact duplicate paths have no unique suffix.
The search is transparent and useful, but its insight is less unexpected.

### C4 — find the smallest identifying set of columns

```python
from itertools import combinations;rows=[('Ada','red',1),('Ada','blue',2),('Bo','red',2),('Bo','blue',1)];print(next(c for n in range(4)for c in combinations(range(3),n)if len({tuple(r[i]for i in c)for r in rows})==len(rows)))
```

Real stdout:

```text
(0, 1)
```

226 characters, 227 bytes with LF. It discovers a minimal-width key rather
than assuming a database identifier exists. It enumerates column subsets in
size order and handles hashable cells in the supplied distinct rows. The
domain is this three-column table; exhaustive scaling is exponential. It is
strong on usefulness but takes longer to grasp than an obvious numerical repair.

### C5 — shared free meeting starts from binary calendars

```python
from functools import reduce;free=[0b00111100,0b00011110,0b00110110];print([f'{9+i//2:02}:{30*(i%2):02}'for i in range(8)if reduce(int.__and__,free)&(128>>i)])
```

Real stdout:

```text
['10:30', '11:30']
```

159 characters, 160 bytes with LF. Eight high-to-low bits stand for half-hour
slots starting at 09:00. The bit intersection produces common free starts,
not a claim about multi-slot meeting duration. The output is immediately
usable, but bitset intersection is a fairly expected trick.

### C6 — recover an exact rate interval from rounded prices

```python
from fractions import Fraction as F;prices=[(100,92),(250,231)];print('rate >=',max(F(2*b-1,2*a)for a,b in prices),'and <',min(F(2*b+1,2*a)for a,b in prices))
```

Real stdout:

```text
rate >= 461/500 and < 37/40
```

158 characters, 159 bytes with LF. Each pair is positive source/rounded target
units, with positive-value half-up rounding. Intersecting the rounding bins
reveals a rational interval instead of pretending a rounded quote specifies
one exact rate. It assumes consistent observations; inconsistent data would
produce reversed bounds without an explicit diagnosis. The rounding convention
needs more context than the ledger's visible before/after demonstration.

### C7 — expose identifier normalization collisions

```python
import unicodedata as u;names=['K','K','x','ｘ'];print({k:g for k in dict.fromkeys(u.normalize('NFKC',s)for s in names)if len(g:=[s for s in names if u.normalize('NFKC',s)==k])>1})
```

Real stdout:

```text
{'K': ['K', 'K'], 'x': ['x', 'ｘ']}
```

179 Unicode characters, 184 UTF-8 bytes with LF. It groups distinct spellings
that Python normalizes to the same identifier. Dictionary insertion order
makes the display deterministic. It is a useful audit for a supplied list of
valid identifiers, not a general confusable-character detector. NFKC itself
is a standard facility, so O is lower than the custom ledger composition.

### C8 — three broad releases disclose a unique identity

```python
cohorts=[{'Ada','Bo','Cy'},{'Bo','Cy','Di'},{'Ada','Cy','Di'}];print('Each release has',*[len(s)for s in cohorts],'people; linked:',sorted(set.intersection(*cohorts)))
```

Real stdout:

```text
Each release has 3 3 3 people; linked: ['Cy']
```

167 characters, 168 bytes with LF. Each release includes three people, yet
linking all three leaves one. Sorting the intersection prevents hash order
from affecting output. The privacy lesson is real, but the code is a direct
set intersection rather than an unexpected computational technique.

All eight candidate code strings had **0 exact matches** among all 657 titles.
Their descriptive draft names were not copied from a rival title. Neither
the exact-match test nor the gap searches inspect withheld rival payloads.

## Why C1 wins this editorial comparison

The line was derived here from a single-error model rather than retrieved
from a known one-liner. If entry k changes by e, the ordinary total changes
by e, while the one-based weighted total changes by k*e. Their ratio gives
k, and subtracting e repairs the amount. With the supplied trusted totals,
`sum(ledger) - 100 = 8` and the weighted difference is `272 - 248 = 24`:
the ratio is 3, so the third amount changes from 49 to 41. The correct list
is not embedded in the code or looked up in a table.

This is a compact application of established checksum/error-correction
algebra, not a claim to have discovered new mathematics. The expression,
example, variable choices, and presentation were independently composed in
this session. No rival title names ledger repair, weighted totals, or a
checksum syndrome; Luhn and IBAN are occupied validation ideas and were
deliberately avoided. The final both locates and repairs an arbitrary single
integer substitution under its assumptions, rather than validating a card.

Against C4 and C6, the first editorial difference is surprise: a pair of
summary numbers repairing a specific cell is the sharper reveal. Against
C7, the chosen line supplies its own before/after result and has no import
or Unicode-display dependency. The meaningful names `ledger`, `weighted`,
and `error` preserve the algebra's legibility; printing before and after
earns its characters by making the result directly visible. At 188 code
characters it comfortably meets both the 500-character gate and our 280 aim.

The line's limitation is substantive: it cannot guarantee correction of
two altered cells, reordered records, or untrusted totals. That limitation
will be stated in the README and checked with single-error and unchanged
cases. No model judge was called and no competition outcome is predicted.

## Build and validation plan after selection

- Write C1 unchanged to `line.txt` and `LINE.md`, each with exactly one LF.
- Write an initial `main.py`, exercise it, then genuinely revise it and test
  again in separate assistant/tool operations.
- Validate UTF-8, exactly one terminal LF, nonempty code, absence of control
  and line-separator characters, Python AST, and standard-library imports.
- Emit original bytes only; if `MAKEFUN_OUTPUT_DIR` names an existing
  directory, write identical `entry.txt` bytes and explicitly set mode 0644.
- Check two plain runs, two safe-flag runs, output bytes and restrictive
  umask, a different working directory, failures, and absence of execution.
- Execute the chosen line twice independently and test its actual algebra
  for both signs of a single change, every position, and unchanged data.
- Record measured results below and in `VALIDATION.md` before committing.

## Measured build results

The plan above is complete. C1 was written unchanged to both payload files;
each is **188 code characters, 189 bytes including LF**, SHA-256
`769a75ecd0c16de5b6aa6446e74e2e22e41544f818d4617935da7d23f2d825c2`.
The README's exact command executed the line and printed the recorded repair.

The first complete `main.py` write passed two deterministic runs and eight
invalid-input cases on Python 3.13.18. An additional probe exposed acceptance
of a dynamic non-standard import. A later, separate edit added rejection of
dynamic import helpers and obvious aliases. The final verifier then passed
with both **Python 3.12.3** and **Python 3.13.18**:

- Two plain runner processes and two `-P -s` runner processes per interpreter
  emitted byte-identical source with exit 0 and empty stderr.
- An absolute-path invocation from `/` succeeded, independently of cwd.
- A fresh output directory inside the repo received exactly the stdout bytes;
  `entry.txt` was 0644 even under umask 077 and after overwriting mode 0600.
  The directory and output were removed after each interpreter's test.
- Two independent executions of the actual line per interpreter produced
  `[19, 27, 49, 13] -> [19, 27, 41, 13]` followed by LF.
- Thirty invalid inputs per interpreter returned 1 with no stdout and clear
  stderr. Six valid inputs, including static stdlib imports and a raising
  statement emitted as text, passed. The latter confirms no payload execution.
- Eighty-two repair scenarios per interpreter passed: every position, both
  signs, large/negative/zero values, singletons, and unchanged lists.
- Runner and line passed local one-CPU, 512 MiB address-space, 5-second-CPU
  checks from `/`; their combined wall times were 0.079 s and 0.067 s.
- The three badge lines exactly matched the supplied template, the owner
  claim and package name matched, and all eight research candidates matched
  the authored source. Full details and scope are in `VALIDATION.md`.

No pinned-container run, online grade, revealed rank, or judge verdict is
claimed. The line's final choice is the editorial comparison recorded above.

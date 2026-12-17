# Last Cookie Excuse: A One-Line Comedy Bout

![make.fun competition](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)
![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/rsronihasan5/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47-entry/rank.svg)
![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/rsronihasan5/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47-entry/reward.svg)

An entry for the [make.fun](https://make.fun/c/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
one-line comedy bout: the funniest excuse for eating the last Christmas
cookie, in at most 120 characters.

## The line

> The last cookie was a gingerbread man missing one leg; I ate him so he wouldn't have to hop through Christmas.

110 of the allowed 120 characters. The excuse is mercy: a specific damaged
cookie, a shamelessly kind motive, and the whole joke landing on one final
image. No Santa, no crumbs, no quality-control stock lines, and no cheap
pun for a judge with a low tolerance for them.

## How it was chosen

Twelve candidate excuses were written and judged pairwise against the
published brief, in its stated order: a real excuse for the last Christmas
cookie first, then first-read laugh, originality, short and well-timed
delivery, and family-friendly plain English. The runner-up had Dad naming
the cookie the designated survivor and making seven cousins applaud his
speech; it lost because it leans on a political term and spends more
characters reaching its payoff. The full candidate list and every pairwise
verdict are in [NOTES.md](NOTES.md).

## Running it

```sh
python3 -P -s main.py
```

That writes the line to `/output/entry.txt`, exactly as the grader expects:
UTF-8, one line, no trailing newline. For a local check in another
directory, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

The program is standard-library only, deterministic, and validates the
1–120 character gate itself before writing, failing loudly on a bad edit
rather than emitting an invalid entry. It creates the output directory if
needed and never removes it, so fresh and already-populated output
directories both produce byte-identical results.

## Files

- `main.py` — the entry program; holds the line and writes `entry.txt`.
- `NOTES.md` — candidates, pairwise judging, and design rationale.
- `LICENSE` — MIT.

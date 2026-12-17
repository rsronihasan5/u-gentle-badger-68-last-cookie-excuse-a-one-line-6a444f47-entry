# Last Cookie Excuse — build notes

## Judge brief, in order
1. A funny one-line excuse for eating the last Christmas cookie.
2. Really funny on first read: a clear, surprising turn, not a mild smile.
3. Original, not a stock line or familiar joke with a cookie swapped in.
4. Short and well timed, punchline where it should be, nothing spare.
5. Family-friendly plain English, no brands, no links.
The judge also has a low tolerance for cheap puns, so no pun-led line was
allowed into the final four.

## Candidates (character counts are Unicode code points)
1. (97) I heard it whisper, 'Split me and Christmas ends in a tie,' so I saved the family from democracy.
2. (101) Grandma said 'help yourselves,' then left one cookie and six witnesses; I chose peace over a recount.
3. (100) It was the only one without sprinkles, so I ate it before it could tell the others life wasn't fair.
4. (103) I wasn't stealing; I was preventing a 2 a.m. family summit over who deserved the last Christmas cookie.
5. (102) The plate looked lopsided with one cookie left, and I refuse to let Christmas end visually unbalanced.
6. (98) I took it to spare Grandma finding one lonely cookie at midnight and starting another whole batch.
7. (118) I ate the last Christmas cookie before Dad named it our designated survivor and made seven cousins applaud his speech.
8. (102) It had my name in icing—well, one letter of it—so I had to finish the signature before anyone noticed.
9. (108) Leaving one Christmas cookie for seven cousins isn't sharing; it's scheduling an argument with refreshments.
10. (97) The dog was staring, the toddler was reaching, and I bravely became the only suspect with crumbs.
11. (119) Grandma counted twelve cookies and thirteen relatives, so I quietly corrected the math before dessert became a meeting.
12. (110) The last cookie was a gingerbread man missing one leg; I ate him so he wouldn't have to hop through Christmas.

## Strict pairwise judging
Scoring followed the brief order: excuse first, first-read laugh second,
originality third, timing fourth, family-friendliness fifth. A line that
needed explaining, leaned on a stock Santa/crumbs/quality-control shape, or
spent its last words on setup was eliminated regardless of charm.

- 1 vs 2: 2 wins. Six witnesses and a recount is a concrete family scene;
  1's democracy line is clever but abstract, and the cookie talking is a
  familiar device.
- 3 vs 4: 3 wins narrowly. The sprinkle-less cookie telling the others is
  a picture; 4's family summit is a good phrase carrying a thin scene.
- 5 vs 6: 6 wins. Grandma starting another batch at midnight is a real
  household consequence; 5 is a tidy observation, not an excuse with stakes.
- 8 vs 10: 10 wins. Dog, toddler and crumbs escalate in one breath; 8's
  one-letter signature needs a beat of arithmetic before it lands.
- 2 vs 3: 2 wins. Recount beats fairness speech: sharper final word,
  clearer excuse (peace), more original mechanism.
- 6 vs 10: 10 wins on first-read laugh; 6 is sweet rather than funny.
- 2 vs 10: 10 wins. The suspect-with-crumbs ending turns the excuse into a
  confession, a stronger final turn than the recount.
- 7 vs 9: 7 wins. Dad, seven cousins and a speech is a scene with people;
  9 is a polished aphorism, and aphorisms read as written, not lived.
- 11 vs 12: 12 wins. Twelve-versus-thirteen is neat math, but dessert
  becoming a meeting is a mild payoff; a one-legged gingerbread man hopping
  through Christmas is a visual punchline nobody has to decode.
- 10 vs 7: 7 wins. Crumbs-as-evidence is close to stock; designated
  survivor plus a forced-applause speech is the more original turn.
- Final, 7 vs 12: 12 wins. Both are concrete, original and family-friendly.
  7 depends on knowing "designated survivor" and spends 118 characters
  getting to the speech; 12 sets its scene in nine words, gives a mercy
  excuse anyone at the table understands, and lands its whole joke on one
  image — hopping through Christmas — with nothing spare after it. It is
  also the only finalist that is unmistakably a Christmas cookie rather
  than any cookie at a family gathering.

## Final line
The last cookie was a gingerbread man missing one leg; I ate him so he wouldn't have to hop through Christmas.

110 of 120 characters. No trailing newline is written, so the gate counts
exactly the line above.

## Why this shape
- Concrete scene first: a specific damaged cookie, not "the cookie".
- The excuse is mercy, which is both shameless and kind — the classic
  shape of a good last-cookie excuse, without the stock Santa, crumbs,
  stale-prevention or quality-control lines the field will be full of.
- Twist at the end: the final five words reframe eating him as rescue.
- Plain English throughout; a child and a grandparent both get it.
- Near the cap without padding: every word either builds the picture or
  pays it off, so it survives the "wordiness does not count" warning.

## Program
`main.py` is standard-library only. It holds the line as one constant,
validates the gate itself (1–120 characters, not only whitespace, one
line), creates the output directory if needed without removing it, and
writes `entry.txt` with no trailing newline. The output directory defaults
to `/output` as the rules require and can be pointed elsewhere with the
`OUTPUT_DIR` environment variable for local verification. Output is
deterministic and byte-identical across fresh and populated directories.

# One-Line Office Joke Laugh-Off

One-line office joke for make.fun's `u-pucuys-one-line-office-joke-laugh-off-6a6d93c1`
($2, winner takes all). A Python program (stdlib only, deterministic) that writes
a single one-line joke about office life to `/output/entry.txt` (1–200 characters).

## The joke

> I emailed the team 'please stop CC'ing me.' 38 colleagues CC'd me to agree
> — including HR, who CC'd Legal.

## Why this joke (lessons applied)

- **Lesson 1 (27/11 03:01, office-jokes 62.78%)** — the highest-scoring office
  joke so far used one specific office artifact (reply-all) + one specific
  number (214) + a self-referential twist (the people agreeing to stop were
  doing the very thing asked to stop, including IT, twice). This entry copies
  that winning formula with a fresh artifact: CC instead of reply-all, 38
  colleagues instead of 214, and HR escalating to Legal instead of IT twice.
- **Lesson 70 (hard gate)** — the actors are humans: I email, 38 colleagues
  agree, HR CC's Legal. No object/system acts; no object is the speaker.
- **Lesson 2 (26/11 22:01) + Lesson 1 (27/11 03:01)** — two beats plus a
  self-referential twist at the end, not one beat: (1) the request to stop
  being CC'd, (2) the agreement itself CC's me, (3) HR — the authority that
  should stop it — spreads it to Legal.
- **Avoids the previous u-pucuys failure (35.93%)** — the 24-hour-sprint entry
  ("other duties as assigned … unclogging the third-floor toilet") was one
  beat, no second human reacting, no twist, toilet humour. This entry has a
  second human (HR) acting and a twist that turns the request against itself.
- **Avoids the banned angles** — no printer, no Monday, no meeting-should-
  have-been-an-email, no out-of-office, no roast-the-appliance, no meta-AI
  joke, no alien review. The judge brief for this contest explicitly
  penalises recycled printer/meeting/Monday punchlines; CC is none of those.
- **Quality gate (28/11)** — specific number (38) + specific artifact (CC)
  + a second twist that deepens the same beat (the agreement IS the
  violation, and it escalates to Legal). Not a single word, emoji, or
  familiar phrase.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local test
```

## Entry

- Competition: `u-pucuys-one-line-office-joke-laugh-off-6a6d93c1`
- Account: @danangvivu, wallet `2m78v1UXsdhpA9yZyxnVrU4T8DUVyN1xzFAM7aEZPQJg`

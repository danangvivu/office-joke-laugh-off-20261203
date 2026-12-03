#!/usr/bin/env python3
"""One-line office joke (u-pucuys-one-line-office-joke-laugh-off-6a6d93c1).

Writes a single one-line joke about office life to /output/entry.txt.
Stdlib only, no network, deterministic: the same joke every run.

Draft v1 — the joke, before tightening:
  "I emailed the team: 'Please stop CC'ing me.' 38 colleagues CC'd me
  to agree, including HR — who CC'd Legal."

Revision v2 (final) — tightened against judge criterion 4 ("no
throat-clearing setup", "every word works"): dropped the colon after
"team" (it read like a memo header), lowercased 'please' (real email
voice, not a formal notice), and moved the em-dash before "including"
so HR — the authority that should stop the CC'ing — lands as the
terminal kicker, the way the winning reply-all entry ends on "IT, twice":
  "I emailed the team 'please stop CC'ing me.' 38 colleagues CC'd me
  to agree — including HR, who CC'd Legal."
"""

import os

JOKE = (
    "I emailed the team 'please stop CC'ing me.' "
    "38 colleagues CC'd me to agree \u2014 including HR, who CC'd Legal."
)


def main() -> None:
    if not 1 <= len(JOKE) <= 200:
        raise SystemExit(f"joke must be 1-200 characters, got {len(JOKE)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()

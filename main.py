"""Writes the Santal 33 at the Kitchen Table entry to /output/entry.txt.

A beginner recipe for one 100 g batch: grams for every note of the fragrance blend, the
alcohol and water carrier that brings the batch to exactly 100 g, mixing and maceration
steps, curing time, and a patch test warning. The note lines and their totals are built
from the gram table, so the printed sums cannot drift, and main() checks the batch total
and the contest's 1000 character limit before writing.
"""

import os

MAX_CHARS = 1000

TOP = [("cardamom essential oil", 1.0), ("violet leaf absolute", 0.5)]
HEART = [("methyl ionone", 2.0), ("ISO E Super", 3.0), ("cashmeran", 0.5)]
BASE = [
    ("sandalwood essential oil", 4.0),
    ("cedarwood essential oil", 3.0),
    ("ambroxan", 3.5),
    ("nagarmotha essential oil", 1.0),
    ("suede accord", 1.5),
]
BLEND_G = 20.0
ALCOHOL_G = 78.0
WATER_G = 2.0
BATCH_G = 100.0


def rows(items):
    return "\n".join(f"{name} {grams:g} g" for name, grams in items)


def grams(items):
    return sum(g for _, g in items)


def build_entry():
    blend = grams(TOP) + grams(HEART) + grams(BASE)
    batch = blend + ALCOHOL_G + WATER_G
    assert abs(blend - BLEND_G) < 1e-9 and abs(batch - BATCH_G) < 1e-9, f"blend {blend} g, batch {batch} g"
    return f"""SANTAL 33 AT THE KITCHEN TABLE, 100 g BATCH
Inspired by, not the original, 20 percent.
Notes: sandalwood, cardamom, iris, violet, ambroxan, leather, papyrus.

TOP {grams(TOP):g} g
{rows(TOP)}

HEART {grams(HEART):g} g
{rows(HEART)}

BASE {grams(BASE):g} g
{rows(BASE)}

BLEND TOTAL {blend:g} g

CARRIER {ALCOHOL_G + WATER_G:g} g
perfumer alcohol 95 percent {ALCOHOL_G:g} g
distilled water {WATER_G:g} g
BATCH TOTAL {batch:g} g

HOW TO MIX
1. Weigh each item on a 0.01 g scale, in glass.
2. Stir blend 3 min, add alcohol in 3 pours, stirring between.
3. Add water last, stir, cap, date the bottle.

CURING
Leave 3 weeks in a cool dark spot, shake daily.
Chill 24 hours, filter, bottle in amber, rest 1 week.

SAFETY
Patch test 24 hours on inner elbow, stop if red or itchy. Not on broken skin, eyes or face. Flammable, keep from flame and children. Skip if pregnant or sensitive to oils."""


def main():
    text = build_entry()
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

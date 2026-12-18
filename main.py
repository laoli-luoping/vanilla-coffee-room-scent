#!/usr/bin/env python3
"""Entry for the Vanilla Coffee Room Scent recipe contest (<=800 chars).

A DIY room spray: vanilla and coffee dissolved in a little alcohol
first so the oils disperse, rested 48 hours, kept under 1% oils.
"""
import os

ENTRY = """Vanilla Coffee Room Scent (DIY spray, makes about 120 ml)

You need: 100 ml distilled water, 15 ml vodka or perfumer's alcohol, 2 g vanilla extract (or 10 drops vanilla oleoresin), 8 drops coffee essential oil, 4 drops tonka or benzoin, 1 small spray bottle.

Steps:
1. Add the alcohol to the bottle, stir in the vanilla, coffee and tonka.
2. Top with distilled water and shake 30 seconds.
3. Rest 48 hours in a dark cupboard; shake before each use.
4. Mist 2-3 sprays toward curtains or bedding from 30 cm away.

Scent: warm vanilla first, then roasted coffee, like a cafe table near the pastry case.

Safety: essential oils are concentrated — keep total oils under 1% of the mix, patch-test fabrics first, avoid spraying near eyes, pets or open flame, and keep out of reach of children."""
LIMIT = 800  # gate: 1..800 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

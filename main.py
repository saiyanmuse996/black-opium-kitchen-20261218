#!/usr/bin/env python3
"""Emit a beginner Black Opium inspired perfume recipe.

Batch size is 30 grams total. Fragrance materials make up
4.5 grams, which is fifteen percent, and perfumer alcohol
makes up the remaining 25.5 grams. Coffee and vanilla lead,
white flowers support them, and woods keep the drydown tidy.
"""

import os

LINES = [
    "Black Opium inspired EDP, 30.0g, about 35ml, 15% fragrance.",
    "Tare a 0.1g scale, weigh into clean glass.",
    "Top: pear accord 0.5g, pink pepper oil 0.2g, orange blossom absolute 0.4g.",
    "Heart: black coffee CO2 extract 0.8g, jasmine absolute 0.5g.",
    "Base: vanilla absolute 1.0g, patchouli oil 0.6g, cedarwood oil 0.5g.",
    "Fragrance total 4.5g. Perfumer alcohol 95% (not vodka) 25.5g.",
    "Ventilate, wear gloves. Soften thick absolutes in warm water 5 minutes.",
    "Add base, heart, top with clean pipettes. Swirl 1 minute.",
    "Add alcohol, cap, shake 30 seconds, label date and ingredients.",
    "Macerate sealed dark and cool 14 days, swirl daily week one.",
    "Cure 7 more days, decant to spray bottle, blotter test first.",
    "Safety: flammable. Keep from flames, eyes, broken skin. Never undiluted.",
    "Check supplier IFRA limits; reduce anything above its limit.",
    "Patch test inside elbow, wait 24-48 hours, stop if itching or redness.",
    "Store dark, use within 12 months.",
]

ENTRY = "\n".join(LINES)


def destination():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

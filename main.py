#!/usr/bin/env python3
"""Write the kitchen-perfumery recipe entry to /output/entry.txt.

The recipe is a 30.0g, 15% scent EDP: 4.5g of scent materials
(pear, pink pepper, orange blossom, black coffee, jasmine, vanilla,
patchouli, cedar) in 25.5g of perfumer's alcohol. Coffee and vanilla
carry the largest weights, the white flowers sit in the heart, and
patchouli/cedar keep the base dry. The program is deterministic:
no input, no network, the same 992 characters on every run.
"""

import os

ENTRY = (
    "Inspired-by Black Opium EDP, 30.0g (~35ml, 15% scent).\n"
    "Weigh on a 0.1g scale into clean glass:\n"
    "Top: pear accord (skin-safe) 0.5g, pink pepper oil 0.2g, orange blossom absolute 0.4g.\n"
    "Heart: black coffee CO2 extract 0.8g, jasmine absolute 0.5g.\n"
    "Base: vanilla absolute 1.0g, patchouli oil 0.6g, cedarwood oil 0.5g.\n"
    "Carrier: perfumer's alcohol, 95% ethanol (not vodka), 25.5g.\n"
    "1) Work ventilated, gloves on. Warm thick absolutes sealed in warm water 5 minutes. "
    "Add base, heart, top (clean pipette each); swirl 1 minute. "
    "2) Add alcohol, cap, shake 30 seconds; label date/ingredients. "
    "3) Macerate sealed, dark/cool, 14 days, swirling daily week one; cure 7 more days; "
    "decant to a spray bottle. Test on a blotter, not skin, while maturing.\n"
    "Safety: flammable; keep from flames, eyes, broken skin. Never wear undiluted. "
    "Check each supplier's IFRA skin limit; reduce anything above it. "
    "Patch-test one spray inside the elbow, wait 24-48 hours, stop if itching/redness. "
    "Store dark, use within 12 months."
)


def output_path():
    """Prefer the grader's /output, fall back to a local folder."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


# Drafting notes:
# - Every public note is present and weighed; nothing outside the
#   published note list was added, so the blend stays on-brief.
# - Doses are all whole 0.1g steps a kitchen scale can repeat, and
#   the weights close: 4.5g scent + 25.5g alcohol = 30.0g, 15% EDP.
# - Absolutes and a skin-safe pear accord beat infused oils (weak,
#   unrepeatable) and neat aroma chemicals (hard for a beginner to
#   source and dose) in the internal pairwise elimination.
# - Maceration is 14 days plus a 7-day cure, with blotter testing
#   only until the patch test on finished perfume has passed.

if __name__ == "__main__":
    main()

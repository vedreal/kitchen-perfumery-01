#!/usr/bin/env python3
"""Write the kitchen-perfumery entry text to /output/entry.txt."""
import os

ENTRY = """Libre-inspired kitchen perfume (original, not the proprietary formula), one 30 g bottle. Use ready-made fragrance oils/accords for each note and a 0.1 g scale.
Top: lavender 0.8 g, mandarin 0.7 g, blackcurrant 0.3 g, petitgrain 0.3 g.
Heart: lavender 0.5 g, orange blossom 0.9 g, jasmine 0.6 g.
Base: musk 0.6 g, vanilla 0.7 g, cedar 0.4 g, ambergris accord 0.2 g.
Perfumer's alcohol 24.0 g.
Mix: put a clean glass on the scale, add the alcohol, tare, then add base, heart and top ingredients one by one, taring and swirling after each. Funnel into a spray bottle, cap, macerate 14 days in a dark cupboard, shaking gently daily.
Patch test: spray inside your elbow, wait 24 hours, and do not use if skin reddens or itches."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

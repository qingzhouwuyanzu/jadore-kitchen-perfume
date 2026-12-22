import os

ENTRY = """Golden Pear Bouquet, inspired by J'adore (original blend, not the proprietary formula): one 30g bottle, 18% strength. Need a 0.01g scale, beaker and 30ml spray bottle; use perfume fragrance oils/accords.
Perfumer's alcohol 24.60g.
Base: musk 0.90g, vanilla 0.45g, cedar 0.30g, blackberry 0.20g.
Heart: jasmine 0.60g, lily-of-the-valley 0.40g, tuberose 0.30g, freesia 0.25g, rose 0.25g, orchid 0.15g, plum 0.15g, violet 0.15g.
Top: pear 0.40g, melon 0.20g, magnolia 0.20g, peach 0.20g, mandarin 0.15g, bergamot 0.15g.
Mixing: Weigh base oils into beaker and swirl to blend. Stir in heart oils, then top oils last to keep the fruit bright. Add alcohol slowly, stir 1 minute, funnel into bottle and cap.
Macerate 2 weeks in a cool, dark cupboard, shaking gently every few days; best after 3-4 weeks.
Patch test on inner elbow and wait 24 hours; do not wear if redness or itching appears."""


def main():
    """Write the J'adore-inspired kitchen perfumery recipe to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= 900, len(ENTRY)
    assert ENTRY.strip()
    # Guard the safety/process notes so a future edit cannot drop them silently.
    for required in ("Base:", "Heart:", "Top:", "Macerate", "Patch test"):
        assert required in ENTRY, f"missing required section: {required}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()

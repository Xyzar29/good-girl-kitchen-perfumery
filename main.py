import os

RECIPE = """Good Girl, Inspired (50 g eau de parfum)
Cosmetic-grade oils/absolutes only; 0.1 g scale, clean glass bottle.
Bright floral heart: tuberose 2.0 g, jasmine sambac 1.7 g.
Coffee-cacao middle: coffee 1.3 g, cacao 1.0 g.
Sweet base: almond 1.0 g, tonka bean 1.3 g, vanilla 1.7 g.
Perfumer's alcohol 40.0 g; total 50.0 g (20% scent).
Safety: check each supplier's IFRA skin limit first; if below an oil's share, use that limit, top up with alcohol to 50.0 g. Never use bitter-almond oil neat.
Mix: weigh alcohol into bottle. Add vanilla, tonka bean, cacao, almond; swirl to dissolve. Add coffee, then jasmine sambac and tuberose last, keeping florals bright. Cap, shake 30 seconds.
Macerate/cure: label with date; store dark, cool, 4 weeks. Shake daily in week 1, then weekly. Smell on paper strip while curing, not skin.
Patch test: after curing, 1 drop on inner elbow, wait 24 hours. Wear only if no itching, redness or burning; stop if any appear. Keep from eyes, broken skin, flames, children."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()

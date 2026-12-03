"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt.
Pure Python standard library only. Deterministic: same output every run.
"""

import os

RECIPE = """One Pound, One Perfect Banana Cake

1 lb (454 g) plain flour; 1 lb (454 g) butter, softened; 1 lb (454 g) caster sugar; 1 lb (454 g) eggs, beaten; 1 lb (454 g) very ripe bananas, mashed. Plus 2 tsp baking powder, 1 tsp vanilla, salt.

Heat oven to 180 C (350 F); line a 23 cm tin. Beat butter and sugar 4 minutes until pale. Add eggs, then vanilla and banana. Fold in flour, baking powder and salt. Bake 55-60 minutes until golden; a skewer comes out clean. Cool 15 minutes in the tin, then on a rack. Tender, buttery, smelling of caramelised banana.

Variations: 1) Brown-butter pecan: brown half the butter and fold in 100 g toasted pecans. 2) Chocolate swirl: whisk 60 g cocoa into half the batter and marble it.

Tips: Moist crumb: stop at the last flour streak; overmixing toughens it. Even rise: middle shelf, door shut 40 minutes so the rise sets. Banana flavour: bananas black-speckled and soft right through; under-ripe fruit bakes bland.
"""


def validate(text):
    """Check the entry meets the competition gates."""
    assert 1 <= len(text) <= 1000, "char count out of range: %d" % len(text)
    for ingredient in ("flour", "butter", "sugar", "eggs", "bananas"):
        assert ingredient in text.lower(), "missing ingredient: %s" % ingredient
    assert text.count("454 g") >= 5, "each ingredient needs its gram amount"
    assert "Variations" in text, "missing variations"
    assert "Tips" in text, "missing tips"
    return True


def main():
    validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote /output/entry.txt (%d chars)" % len(RECIPE))


if __name__ == "__main__":
    main()

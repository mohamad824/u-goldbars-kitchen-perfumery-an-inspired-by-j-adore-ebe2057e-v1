import os

RECIPE = (
    "Golden Hour in a Bottle (30 ml) - inspired by J'adore's luminous pear-jasmine glow, rebuilt for a kitchen scale.\n"
    "Weigh into a sterile glass vial, base first: 0.6 g white musk oil, 0.4 g vanilla absolute, 0.3 g cedarwood, 0.2 g blackberry accord.\n"
    "Add the heart: 1.2 g jasmine sambac, 0.8 g tuberose, 0.6 g lily-of-the-valley, 0.5 g freesia, 0.4 g rose, 0.3 g orchid, 0.2 g plum, 0.1 g violet leaf.\n"
    "Finish with the top: 0.9 g pear, 0.5 g melon, 0.4 g magnolia, 0.3 g peach, 0.3 g mandarin, 0.2 g bergamot.\n"
    "Top to 30 ml with perfumer's alcohol and swirl, never shake, for 60 seconds. "
    "The differentiator: rest the vial 10 minutes between layers so the florals bloom instead of colliding. "
    "Macerate dark and cool for 14 days, swirling daily, then filter through a coffee filter. "
    "Patch-test one drop inside the elbow for 24 hours before wearing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        assert len(RECIPE) <= 900, len(RECIPE)
        fh.write(RECIPE.strip())


if __name__ == "__main__":
    main()

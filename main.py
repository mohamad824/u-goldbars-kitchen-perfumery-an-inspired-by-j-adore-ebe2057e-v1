#!/usr/bin/env python3
"""Golden Hour kitchen perfumery entry writer."""
import os

LINES = [
    "Golden Hour in a Bottle (30 ml) - inspired by J'adore's luminous pear-jasmine glow, rebuilt for a kitchen scale.",
    "Weigh into a sterile glass vial, base first: 0.6 g white musk oil, 0.4 g vanilla absolute, 0.3 g cedarwood, 0.2 g blackberry accord.",
    "Add the heart: 1.2 g jasmine sambac, 0.8 g tuberose, 0.6 g lily-of-the-valley, 0.5 g freesia, 0.4 g rose, 0.3 g orchid, 0.2 g plum, 0.1 g violet leaf.",
    "Finish with the top: 0.9 g pear, 0.5 g melon, 0.4 g magnolia, 0.3 g peach, 0.3 g mandarin, 0.2 g bergamot.",
    "Top to 30 ml with perfumer's alcohol and swirl, never shake, for 60 seconds. The differentiator: rest the vial 10 minutes between layers so the florals bloom instead of colliding. Macerate dark and cool for 14 days, swirling daily, then filter through a coffee filter. Patch-test one drop inside the elbow for 24 hours before wearing.",
]


def assemble(lines):
    return "\n".join(lines)


MAX_CHARS = 900


def normalize_and_validate(text, limit=MAX_CHARS):
    cleaned = "\n".join(" ".join(line.split()) for line in text.splitlines())
    if not cleaned:
        raise ValueError("entry text is empty")
    if len(cleaned) > limit:
        raise ValueError(f"entry text {len(cleaned)} chars exceeds limit {limit}")
    return cleaned


def main():
    text = normalize_and_validate(assemble(LINES))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

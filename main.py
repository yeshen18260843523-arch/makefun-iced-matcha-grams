#!/usr/bin/env python3
"""A weighed iced matcha latte, assembled line by line like a pour."""

from pathlib import Path

# The recipe is kept as small weighed sections: title, whisk, sweeten,
# layer, tip, and the final stir before drinking.
GLASS_SECTIONS = (
    "Iced Matcha Latte, weighed",
    "5 g ceremonial matcha + 40 g water at 75°C: sift the matcha, add water, whisk in a fast W for 20 seconds until glossy with fine foam.",
    "Stir 10 g honey into the warm matcha until it disappears.",
    "Fill a glass with 90 g ice and 140 g cold milk, then pour the matcha slowly over the back of a spoon so it floats in a green layer.",
    "Tip: the 1:8 matcha-to-water ratio (5 g : 40 g) keeps it vivid, and 75°C — never boiling — keeps the sweetness instead of bitterness.",
    "Stir three times and drink while the layers still show.",
)

WEIGHED_INGREDIENTS = (
    "5 g ceremonial matcha",
    "40 g water",
    "10 g honey",
    "90 g ice",
    "140 g cold milk",
)


def pour_recipe() -> str:
    """Join the sections in serving order, one line per step."""
    return "\n".join(GLASS_SECTIONS)


def check_the_glass(recipe: str) -> None:
    """Refuse to serve a recipe that lost its weights or its layers."""
    lowered = recipe.lower()
    for weighed in WEIGHED_INGREDIENTS:
        if weighed not in recipe:
            raise ValueError(f"missing weighed ingredient: {weighed}")
    if "whisk" not in lowered:
        raise ValueError("the whisking step went missing")
    if "floats" not in lowered or "layer" not in lowered:
        raise ValueError("the layered pour went missing")
    if "75°C" not in recipe:
        raise ValueError("the 75°C water temperature went missing")
    if "1:8" not in recipe:
        raise ValueError("the 1:8 matcha-to-water tip went missing")
    if len(recipe.splitlines()) != 6 or not recipe.endswith("layers still show."):
        raise ValueError("the recipe must stay six lines and end on the layers")


def serve(recipe: str) -> Path:
    """Write the recipe to /output/entry.txt, falling back beside main.py."""
    payload = recipe + "\n"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
        return target
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(payload, encoding="utf-8")
        return fallback


def main() -> None:
    recipe = pour_recipe()
    check_the_glass(recipe)
    serve(recipe)


if __name__ == "__main__":
    main()

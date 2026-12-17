"""Iced matcha latte weighed in grams, whisked glossy, layered clean."""

from pathlib import Path

RECIPE_STEPS = [
    "Iced Matcha Latte, by grams",
    "4 g ceremonial matcha + 30 g water at 80°C: sift, whisk in a fast W until glossy and foamy.",
    "Stir in 8 g honey (or sugar syrup) while warm so it fully dissolves.",
    "Fill a glass with 90 g ice, pour in 150 g cold milk, then float the matcha slowly over the back of a spoon for clean layers.",
    "Tip: keep water at 80°C, never boiling — hotter water turns matcha bitter; the 4:30:150 ratio keeps it vivid, not milky.",
    "Stir once before drinking.",
]
GRAM_REQUIREMENTS = ("4 g ceremonial matcha", "30 g water", "150 g cold milk", "8 g honey")


def taste_check(recipe: str) -> None:
    for weighed in GRAM_REQUIREMENTS:
        if weighed not in recipe:
            raise ValueError(f"recipe is missing {weighed}")
    if "whisk" not in recipe or "layers" not in recipe:
        raise ValueError("whisking and layering steps are both required")
    if recipe.count("80°C") < 2:
        raise ValueError("the 80°C water tip must appear in step and tip")
    if not recipe.startswith("Iced Matcha Latte, by grams"):
        raise ValueError("recipe must open with its title")
    if "90 g ice" not in recipe or "4:30:150" not in recipe:
        raise ValueError("ice weight and the vivid ratio must stay in the recipe")
    if not recipe.endswith("Stir once before drinking."):
        raise ValueError("recipe must end with the final stir")


def serve_recipe() -> Path:
    recipe = "\n".join(RECIPE_STEPS)
    taste_check(recipe)
    counter = Path("/output")
    try:
        counter.mkdir(parents=True, exist_ok=True)
        glass = counter / "entry.txt"
        glass.write_text(recipe + "\n", encoding="utf-8")
    except OSError:
        glass = Path(__file__).resolve().parent / "entry.txt"
        glass.write_text(recipe + "\n", encoding="utf-8")
    print(recipe)
    print(f"characters: {len(recipe)}")
    return glass


if __name__ == "__main__":
    serve_recipe()

"""Write a one-line grilled cheese recipe to /output/entry.txt.

The recipe is a single sentence of at most 200 characters. Grated cheese
plus a covered skillet is the trick: trapped heat melts the filling fully
before the buttered crust can scorch on low heat.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

RECIPE = (
    "Butter outsides of 2 thick sourdough slices edge-to-edge, fill with "
    "60g grated sharp cheddar and 30g mozzarella, cook covered in a skillet "
    "on low 4 minutes a side, rest 1 minute, cut diagonally."
)


def main() -> None:
    assert len(RECIPE) <= 200, "recipe must fit in 200 characters"
    assert RECIPE.endswith(".") and RECIPE.count(".") == 1, "one sentence only"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

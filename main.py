"""Print the Sauvage-inspired DIY recipe for the make.fun bounty.

The recipe lives in entry.txt beside this file. This script copies it
verbatim to the grader's output folder, checking first that the safety
section survived, because a home fragrance recipe without its safety
notes is not a recipe anyone should follow.
"""

import os

ENTRY_NAME = "entry.txt"
SAFETY_MARKER = "Safety:"


def recipe_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_NAME)


def emit_recipe():
    with open(recipe_path(), encoding="utf-8") as handle:
        recipe = handle.read().strip()
    if not recipe or SAFETY_MARKER not in recipe or "macerate" not in recipe.lower():
        raise SystemExit("entry.txt is missing the recipe, its safety notes or its maceration step")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, ENTRY_NAME), "w", encoding="utf-8") as handle:
        handle.write(recipe + "\n")


if __name__ == "__main__":
    emit_recipe()

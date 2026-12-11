"""Write one 3-ingredient recipe line that tastes expensive.

The trick is sequencing, not shopping: mushrooms get a dry sear so
they brown instead of steaming, butter is foamed to nut-brown for
depth, and starchy pasta water emulsifies it into a glossy sauce.
"""

from pathlib import Path

# Exactly three bought ingredients: mushrooms, butter, spaghetti.
# Quantities and the 5-minute dry sear keep it cookable tonight.
RECIPE = (
    "Tear 400g mushrooms, sear dry 5min till mahogany; "
    "foam 40g butter nut-brown, toss 200g al-dente spaghetti "
    "+ pasta water till glossy, silky, steakhouse-rich."
)


INGREDIENTS = ("mushrooms", "butter", "spaghetti")


def main() -> None:
    assert 1 <= len(RECIPE) <= 160, len(RECIPE)
    assert "\n" not in RECIPE
    assert all(name in RECIPE for name in INGREDIENTS)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

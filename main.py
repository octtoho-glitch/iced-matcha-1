import os

# Ratio first: 4 g matcha to 60 g water; 75°C water keeps it sweet, boiling makes it bitter.
TEXT = (
    "Iced matcha latte (grams): ceremonial matcha 4 g, water 60 g at 75°C, honey/syrup 8 g, cold milk 180 g, ice 120 g. "
    "1) Sift matcha (no sift = lumps), add water, whisk in a fast W 20 seconds until glossy with fine foam. "
    "2) Stir in sweetener while warm so it dissolves. "
    "3) Glass: ice, then milk, then matcha poured slowly over a spoon so it layers green over white. "
    "Tip: 75°C, never boiling (boiling scorches it bitter); keep 4 g : 60 g — weaker is milk, stronger is chalk. Stir once."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

import os

TEXT = """1. Ladle half the soup (about 1.5 litres) into a tub; chill it as salty stock for later—nothing wasted.
2. Top the pot back up with 1.5 litres boiling water, 2 finely diced potatoes (300g) and 200g frozen peas. Simmer 10 minutes, until the potato is tender.
3. Stir in 1 tablespoon lemon juice or vinegar, 1 teaspoon sugar, 2 tablespoons olive oil or butter, black pepper and any soft herbs. Simmer 1 minute, then taste.
4. Still sharp? Add 250ml hot water and another teaspoon of lemon. Serve over plain bread or unsalted rice.
Why: halving and replacing the broth halves the salt; acid, fat and starch make the rest taste balanced.
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 780, len(TEXT)
    assert len(TEXT.split()) <= 120, len(TEXT.split())
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "Bleu de Cuisine, worn by the room. Ten minutes before guests sit down, "
    "simmer 500 ml water with the peel of 1 lemon, 6 bruised mint leaves, "
    "3 coins of fresh ginger, 4 cracked black peppercorns, and a pinch of "
    "nutmeg for exactly 90 seconds, then kill the heat. The citrus and mint "
    "hit first, ginger and pepper keep it awake, nutmeg leaves the warm "
    "wood underneath. Strain it into a small jug and set it by the door, "
    "not on the table. Nobody can name it, everybody asks why the kitchen "
    "smells expensive, and dinner has not even started. Freeze what is "
    "left in ice cubes; drop one into rice water next week and the room "
    "does an encore."
)

assert 1 <= len(ENTRY) <= 800
assert "\n" not in ENTRY and "  " not in ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

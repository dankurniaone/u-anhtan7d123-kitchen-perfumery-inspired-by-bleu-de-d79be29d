import os

ENTRY = """BLEU, SIMMERED: a three-act stovetop perfume for one room.
Act 1, the citrus opening (0-10 min): 1 L water, peel of 1 lemon and 1 grapefruit, 10 g sliced ginger, 6 crushed cardamom pods. Bare simmer at 85C, never a rolling boil, or the top notes turn to marmalade.
Act 2, the green heart (10-40 min): add 4 sprigs rosemary, 2 bay leaves, 1 tsp cracked black peppercorns. This is the clean, shirt-collar middle.
Act 3, the woody drydown (40-90 min): drop in 1 cinnamon stick, 3 whole cloves, and a handful of pine needles. Lowest heat, lid ajar.
Top up with hot water every 30 minutes. Kill the heat before guests arrive; the room should smell like someone just left, not like soup. Discard after one evening, never reboil on day two. Never leave the pot unattended."""


def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

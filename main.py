import os

ENTRY = """Blue kitchen spray (30.00g, 10% oils)
Top: lemon oil 0.45g, mint oil 0.15g
Heart: grapefruit oil 0.45g, ginger oil 0.30g
Base: cedarwood oil 0.70g, sandalwood oil 0.65g, incense oil 0.30g
Oils total 3.00g. Add perfumer's alcohol 27.00g. Batch total 30.00g.
1. In a clean glass, stir base oils, then heart, then top, weighing on a 0.01g scale.
2. Add alcohol slowly, stir 1 minute, pour into an amber spray bottle, cap tight.
3. Macerate 3 weeks in a dark, cool cupboard. Shake gently daily for the first week, then leave still. Coffee-filter if sediment forms. Label and date the bottle.
Patch test first: dab 1 drop of diluted spray inside your elbow, wait 24 hours. Stop if red or itchy. Keep off broken skin and out of eyes. Flammable, keep from flame.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

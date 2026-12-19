import os

TEXT = """Black Opium-inspired perfume, 30.0 g (gentle beginner strength, ~2.7%)

Weigh on a 0.1 g scale. Strong materials are 10% dilutions in perfumer's alcohol (pear 1%); never use neat.
Base: vanilla absolute 10% 2.4 g; black coffee absolute 10% 2.1 g; patchouli oil 10% 0.6 g; cedarwood oil 10% 0.5 g.
Heart: jasmine absolute 10% 1.2 g; orange blossom absolute 10% 1.0 g.
Top: pear accord 1% 0.4 g; pink pepper oil 10% 0.2 g.
Perfumer's alcohol 21.6 g. Total: 8.4 + 21.6 = 30.0 g.

Steps: 1) Base into a glass bottle; swirl 1 minute. 2) Add heart; swirl. 3) Add top, then alcohol. Cap, shake 30 seconds; label date/ingredients.
Maceration: cool, dark place 2 weeks, shaking every 2 days.
Safety: patch-test one drop inside elbow, wait 24 hours; stop if redness, itching or burning. Avoid broken skin, eyes, mouth. Flammable: keep from heat/flame, children, pets.
Fix: if coffee dominates, add 0.3 g vanilla 10% + 0.1 g orange blossom 10%; rest 3 days."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(path)
    print(len(TEXT))
    print(TEXT)


if __name__ == "__main__":
    main()

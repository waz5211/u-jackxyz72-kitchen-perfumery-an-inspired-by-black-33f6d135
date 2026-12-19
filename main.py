import os

TEXT = """Black Opium-inspired perfume, 30.0 g (15% concentrate)

Weigh on a 0.1 g scale: concentrate 4.5 g + perfumer's alcohol 25.5 g = 30.0 g. Dilutions are in perfumer's alcohol; use as listed, not neat—black coffee/patchouli are strong.
Base: vanilla absolute 10% 0.9 g; black coffee absolute 10% 0.6 g; patchouli oil 10% 0.5 g; cedarwood oil 0.8 g.
Heart: jasmine absolute 10% 0.6 g; orange blossom absolute 10% 0.5 g.
Top: pear accord (ethyl 2,4-decadienoate) 1% 0.4 g; pink pepper oil 0.2 g.

Steps: 1) Base into a glass bottle; swirl 1 minute. 2) Add heart; swirl. 3) Add top, then alcohol. Cap, shake 30 seconds; label date/ingredients.
Maceration: cool, dark place 2 weeks, shaking every 2 days.
Safety: patch-test one drop inside elbow, wait 24 hours; stop if redness, itching or burning. Avoid broken skin, eyes, mouth. Flammable: keep from heat/flame, children, pets.
Fix: if coffee/patchouli dominates, add 0.2 g vanilla dilution + 0.1 g orange blossom dilution; rest 3 days."""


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

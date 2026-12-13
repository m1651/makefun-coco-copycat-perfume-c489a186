import os

TEXT = """Cashmere Citrus, Coco Mademoiselle-inspired perfume (15 ml)

Need: 15 ml spray bottle, 12 ml perfumer's alcohol (or high-proof vodka), oils in drops:
Base: white musk oil 5, vanilla 4, patchouli 2, vetiver 2.
Heart: rose 6, jasmine 5, lychee oil 4.
Top: sweet orange 10, bergaptene-free bergamot 8.

1. Add base first: this vanilla-musk "cashmere cushion" is my twist — flowers rest on it, warm, never sharp.
2. Add heart oils; juicy lychee bridges rose and jasmine to the citrus.
3. Add top oils, then the alcohol.
4. Cap, shake 30 seconds, rest overnight, shake again. No long maceration.
5. Test on paper, then patch-test skin. Flat? +3 orange. Sharp? +2 musk.

Sicilian orange and bergamot over May rose, jasmine and lychee, settling into patchouli, vetiver, vanilla and white musk."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

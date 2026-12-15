import os

# Entry text gate: the recipe below must stay within 1-800 characters.
# Keep TEXT byte-identical when revising the surrounding code, so the
# written entry.txt remains exactly the same length and content.
TEXT = """Kitchen Perfumery: La Vie Est Belle-inspired, original 30 g blend from public notes
Need 0.1 g scale, glass spray bottle, funnel. Weigh labelled cosmetic fragrance oils in:
Top: blackcurrant 0.6 g, pear 0.6 g.
Heart: iris 0.6 g, jasmine 0.9 g, orange blossom 0.6 g.
Base: praline 0.9 g, vanilla 0.9 g, patchouli 0.3 g, tonka bean 0.6 g.
Perfumer's alcohol 24.0 g. Total 30.0 g (6.0 g oils).
1) Tare bottle; add base, then heart, then top oils. Swirl 30 seconds.
2) Add alcohol slowly, cap, shake 1 minute until clear.
3) Label it. Macerate 14 days in dark cupboard; shake gently daily 7 days, then leave still.
4) Rest 2 days, test on paper 10 minutes; if harsh, rest another week.
Safety: patch-test a little on inner wrist and wait 24 hours before wearing; skip it if skin feels irritated."""


def candidate_targets():
    """Return entry.txt locations in priority order."""
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    return targets


def main():
    for path in candidate_targets():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT)
            try:
                os.chmod(path, 0o644)
            except OSError:
                pass
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()

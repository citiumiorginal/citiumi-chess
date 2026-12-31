import csv, json, random, sys
THEMES = "pin skewer fork mateIn1 mateIn2 mateIn3 discoveredAttack hangingPiece backRankMate promotion endgame".split()
BANDS = [("easiest", 1000), ("easier", 1300), ("normal", 1700), ("harder", 2100), ("hardest", 9999)]
LIMIT = 300  # per theme and band: 11 x 5 x 300 = up to 16500
out = {t: {b: [] for b, _ in BANDS} for t in THEMES}
seen = {}
random.seed(1)
for n, row in enumerate(csv.DictReader(sys.stdin), 1):
    if n % 200000 == 0:
        print("read:", n, file=sys.stderr, flush=True)
    if n > 2000000:  # enough rows for the rarer bands; stops the download early
        break
    if int(row["Popularity"]) < 85 or int(row["NbPlays"]) < 500:
        continue
    rating = int(row["Rating"])
    band = next(b for b, top in BANDS if rating < top)
    themes = [t for t in THEMES if t in row["Themes"].split()]
    if themes:
        # each puzzle goes into one theme only (the emptiest), so none is repeated
        t = min(themes, key=lambda x: (len(out[x][band]), seen.get((x, band), 0)))
        key = (t, band)
        seen[key] = seen.get(key, 0) + 1
        item = [row["FEN"], row["Moves"], rating]
        if len(out[t][band]) < LIMIT:
            out[t][band].append(item)
        else:
            i = random.randrange(seen[key])
            if i < LIMIT:
                out[t][band][i] = item
total = sum(len(v) for t in out.values() for v in t.values())
if total < 1000:
    sys.exit("too few puzzles: %d" % total)
print("window.PZ=" + json.dumps(out, separators=(",", ":")) + ";")
print("puzzles:", total, file=sys.stderr)

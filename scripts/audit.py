"""Final audit: data consistency, figure integrity, README/dashboard link validity."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

import matplotlib.image as mpimg

ROOT = Path(__file__).resolve().parent.parent
issues = []

# 1. CSV integrity
rows = list(csv.DictReader(open(ROOT / "data" / "papers.csv", encoding="utf-8")))
print(f"[1] papers.csv rows: {len(rows)} (expect 20)")
if len(rows) != 20:
    issues.append("CSV row count != 20")
ids = [int(r["id"]) for r in rows]
assert ids == list(range(1, 21)), "IDs not 1..20 unique"
print("    IDs 1..20 unique: OK")

# 2. Counts vs README claims
themes = Counter(r["primary_theme"] for r in rows)
langs = Counter(r["language_focus"] for r in rows)
venues = Counter(r["venue_type"] for r in rows)
print(f"[2] themes: {dict(themes)}")
print(f"    venues: {dict(venues)}")
print(f"    languages: {dict(langs)}")
assert venues == {"Conference paper": 16, "Article": 3, "Chapter": 1}, "venue counts mismatch README"
assert themes["Hate speech & toxicity"] == 5 and themes["Gendered harms"] == 4
assert themes["Extremism & terrorism"] == 4 and sum(themes.values()) == 20
assert sum(langs.values()) == 20
print("    venue/theme/language counts match README claims: OK")

# 3. highlights.json integrity
hl = json.loads((ROOT / "data" / "highlights.json").read_text(encoding="utf-8"))
print(f"[3] highlights.json entries: {len(hl)} (expect 5)")
assert len(hl) == 5
for h in hl:
    assert h["url"].startswith("https://link.springer.com/"), h["citation"]
print("    all 5 entries have Springer URLs: OK")

# 4. Figures exist, load, non-trivial
figs = sorted((ROOT / "figures").glob("*.png"))
print(f"[4] figures: {len(figs)} (expect 7)")
for f in figs:
    img = mpimg.imread(f)
    kb = f.stat().st_size // 1024
    assert img.shape[0] > 300 and img.shape[1] > 400, f"{f.name} too small"
    print(f"    {f.name}: {img.shape[1]}x{img.shape[0]}px, {kb} KB")
assert len(figs) == 7

# 5. README local links resolve
readme = (ROOT / "README.md").read_text(encoding="utf-8")
links = re.findall(r"\]\(((?:analysis|data|figures|scripts|dashboard)[^)]+)\)", readme)
print(f"[5] local README links: {len(links)}")
for lnk in links:
    ok = (ROOT / lnk).exists()
    if not ok:
        issues.append(f"missing link target: {lnk}")
    print(f"    {'OK ' if ok else 'MISSING'} {lnk}")

# 6. dashboard.html figure references
dash = (ROOT / "dashboard.html").read_text(encoding="utf-8")
refs = re.findall(r'src="(figures/[^"]+)"', dash)
print(f"[6] dashboard figure refs: {len(refs)}")
for r in refs:
    ok = (ROOT / r).exists()
    if not ok:
        issues.append(f"dashboard missing fig: {r}")
assert len(refs) == 6
print("    all 6 dashboard figures exist: OK")

# 7. dashboard embedded data matches CSV
for theme, n in [("Hate speech & toxicity", 5), ("Gendered harms", 4),
                 ("Extremism & terrorism", 4), ("Child safety", 2),
                 ("Support & mitigation", 2), ("Enabling resources", 2)]:
    assert f'["{theme}", {n},' in dash, f"dashboard theme mismatch: {theme}"
print("[7] dashboard embedded theme data matches CSV: OK")

# 8. Analysis docs all non-trivial
docs = sorted((ROOT / "analysis").glob("*.md"))
print(f"[8] analysis docs: {len(docs)}")
for d in docs:
    words = len(d.read_text(encoding="utf-8").split())
    print(f"    {d.name}: {words} words")
    assert words > 200, f"{d.name} suspiciously short"

print()
print("ISSUES:", issues if issues else "NONE - audit clean")

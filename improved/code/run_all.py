"""One command: python3 code/run_all.py <inputs folder> [<out folder>]
Inputs folder holds ilo/ISCO-08_EN_Structure_and_definitions.xlsx and paper/article.txt (text of the article)."""
import sys, subprocess
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from settings import SETTINGS
import count_words as cw

if len(sys.argv) < 2:
    sys.exit("usage: python3 code/run_all.py <inputs folder> [<out folder>]")
inp = Path(sys.argv[1])
out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "out"
xlsx = inp / "ilo" / "ISCO-08_EN_Structure_and_definitions.xlsx"
art = inp / "paper" / "article.txt"
if not xlsx.exists():
    sys.exit("STOP: input missing: " + str(xlsx) + " (the ILO's ISCO-08 structure and definitions file; see the report, section 7)")
if not art.exists():
    sys.exit("STOP: input missing: " + str(art) + " (the text of the article, https://doi.org/10.1108/JEBDE-10-2023-0021,"
             " extracted from its PDF; the word list is read from its note 2, page 114)")
out.mkdir(parents=True, exist_ok=True)

words, rows, res = cw.run(xlsx, art, SETTINGS)
(out / "word_list.txt").write_text("\n".join(words) + "\n")
cw.write_tsv(out / "job_counts.tsv", res, ["code", "level", "major", "n_words", "class", "words"])
test = Path(__file__).resolve().parent.parent / "test" / "checks.py"
if test.exists() and len(sys.argv) <= 3:
    if subprocess.call([sys.executable, "-I", str(test), str(out), "gate"]) != 0:
        sys.exit("STOP: gate failed (unit or word list); no share computed")

majors = sorted({r["major"] for r in res}, key=lambda m: (m == "0", m))
tab = []
for m in majors:
    c = Counter(r["class"] for r in res if r["major"] == m)
    tab.append({"major": m, "rows": sum(c.values()), "full": c["full"], "partial": c["partial"], "none": c["none"]})
cw.write_tsv(out / "table2.tsv", tab, ["major", "rows", "full", "partial", "none"])

tot = Counter(r["class"] for r in res)
N = len(res)
sh = [{"class": k, "count": tot[k], "rows": N, "share_pct": f"{100 * tot[k] / N:.2f}"} for k in ("full", "partial", "none")]
cw.write_tsv(out / "shares.tsv", sh, ["class", "count", "rows", "share_pct"])
print(f"rows {N}; words {len(words)}; " + "; ".join(f"{s['class']} {s['count']} ({s['share_pct']}%)" for s in sh))

if test.exists() and len(sys.argv) <= 3:
    sys.exit(subprocess.call([sys.executable, "-I", str(test), str(out)]))

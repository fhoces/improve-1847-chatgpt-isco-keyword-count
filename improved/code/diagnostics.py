"""Diagnostics after the frozen result (log/frozen.txt, C7): the other readings, run only to explain the miss.
Usage: python3 -I code/diagnostics.py <inputs folder> <out file>"""
import sys, itertools, re
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from settings import SETTINGS
import count_words as cw
import openpyxl

inp = Path(sys.argv[1]); outf = Path(sys.argv[2])
xlsx = inp / "ilo" / "ISCO-08_EN_Structure_and_definitions.xlsx"; art = inp / "paper" / "article.txt"
lines = ["text\tcount\tseven_is\tthree_is\tfull\tpartial\tnone\tfull_pct\tpartial_pct\tnone_pct"]
for text, count, seven, three in itertools.product(["tasks", "definition_and_tasks"], ["distinct", "occurrences"],
                                                   ["partial", "full"], ["none", "partial"]):
    s = dict(SETTINGS, text=text, count=count, seven_is=seven, three_is=three)
    _, _, res = cw.run(xlsx, art, s)
    c = Counter(r["class"] for r in res); N = len(res)
    lines.append("\t".join([text, count, seven, three] + [str(c[k]) for k in ("full", "partial", "none")]
                           + [f"{100*c[k]/N:.1f}" for k in ("full", "partial", "none")]))
# distribution of the frozen count
_, _, res = cw.run(xlsx, art, SETTINGS)
dist = Counter(int(r["n_words"]) for r in res)
lines.append("")
lines.append("frozen reading, rows by number of distinct list words: " + ", ".join(f"{k}:{dist[k]}" for k in sorted(dist)))
# 902 unique tasks (p. 110): distinct words ending in -ing in the Tasks column
rows = cw.read_isco(xlsx)
ing = set()
allw = set()
for r in rows:
    toks = re.findall(r"[a-z]+(?:-[a-z]+)*", str(r["tasks"]).lower())
    allw.update(toks)
    ing.update(t for t in toks if t.endswith("ing"))
lines.append(f"distinct words ending in -ing in the Tasks column: {len(ing)}; all distinct words: {len(allw)}")
# British spellings in the file of list words written with z
words = cw.read_word_list(art)
for w in words:
    if "z" in w:
        b = w.replace("yz", "ys").replace("iz", "is")
        nb = sum(1 for r in rows if re.search(r"\b" + b + r"\b", str(r["tasks"]), re.I))
        nz = sum(1 for r in rows if re.search(r"\b" + w + r"\b", str(r["tasks"]), re.I))
        lines.append(f"spelling: {w} in {nz} rows; {b} in {nb} rows")
outf.write_text("\n".join(lines) + "\n"); print("\n".join(lines))

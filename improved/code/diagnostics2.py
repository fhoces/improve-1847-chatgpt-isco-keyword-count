"""Two more diagnostics after the miss, to explain it, not to search for a match:
(a) list words with z also matched in their British spelling (analysing, organising, summarising);
(b) naive substring counting (no word boundary), distinct and occurrences, frozen class cut-offs.
Usage: python3 -I code/diagnostics2.py <inputs folder> <out file>"""
import sys, re
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from settings import SETTINGS
import count_words as cw
inp = Path(sys.argv[1]); outf = Path(sys.argv[2])
xlsx = inp / "ilo" / "ISCO-08_EN_Structure_and_definitions.xlsx"; art = inp / "paper" / "article.txt"
words = cw.read_word_list(art); rows = cw.read_isco(xlsx); N = len(rows)
def share(counts):
    c = Counter(cw.classify(n, SETTINGS) for n in counts)
    return " ".join(f"{k} {c[k]} ({100*c[k]/N:.1f}%)" for k in ("full", "partial", "none"))
out = []
pats = []
for w in words:
    alts = {w, w.replace("yz", "ys").replace("iz", "is")}
    pats.append(re.compile(r"(?<![A-Za-z])(" + "|".join(re.escape(a).replace(r"\-", r"[-\s]") for a in alts) + r")(?![A-Za-z])", re.I))
txt = [" ".join(str(r["tasks"]).split()) for r in rows]
out.append("(a) both spellings, distinct, whole word: " + share([sum(1 for p in pats if p.search(t)) for t in txt]))
low = [t.lower() for t in txt]
out.append("(b) substring, distinct: " + share([sum(1 for w in words if w in t) for t in low]))
out.append("(b) substring, occurrences: " + share([sum(t.count(w) for w in words) for t in low]))
outf.write_text("\n".join(out) + "\n"); print("\n".join(out))

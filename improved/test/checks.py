"""Checks against numbers printed in the paper. Printed targets live here only, never in code/.
Usage: python3 -I test/checks.py <out folder> [gate]"""
import csv, sys
from pathlib import Path

out = Path(sys.argv[1])
gate_only = len(sys.argv) > 2 and sys.argv[2] == "gate"

# Table 1 (p. 108): ISCO-08 sub-major, minor, unit groups by major group; a row of Table 2 = 1 + these.
TABLE1 = {"1": (4, 11, 31), "2": (6, 27, 92), "3": (5, 20, 84), "4": (4, 8, 29), "5": (4, 13, 40),
          "6": (3, 9, 18), "7": (5, 14, 66), "8": (3, 14, 40), "9": (6, 11, 33), "0": (3, 3, 3)}
# Table 2 (p. 109), full / partial / none, mapped to ISCO major groups (log/frozen.txt, C2).
TABLE2 = {"2": (95, 22, 9), "3": (60, 34, 16), "1": (20, 21, 6), "4": (8, 20, 14), "7": (8, 33, 45),
          "8": (5, 19, 34), "6": (4, 24, 3), "5": (3, 37, 18), "0": (0, 0, 10), "9": (0, 16, 35)}
SHARES = {"full": 32.8, "partial": 36.5, "none": 30.7}   # abstract p. 100, Figure 8
N_WORDS = 56                                              # note 2 (p. 114), counted by the census triage

lines, ok = [], True
def check(name, ours, target, passed):
    global ok
    ok = ok and passed
    lines.append(f"{'PASS' if passed else 'FAIL'}\t{name}\tours={ours}\tpaper={target}")

rows = list(csv.DictReader(open(out / "job_counts.tsv"), delimiter="\t"))
words = [w for w in (out / "word_list.txt").read_text().split("\n") if w]
check("gate: words in note 2", len(words), N_WORDS, len(words) == N_WORDS)
check("gate: rows counted", len(rows), 619, len(rows) == 619)
for m, (a, b, c) in TABLE1.items():
    n = sum(1 for r in rows if r["major"] == m)
    check(f"gate: rows in major group {m}", n, 1 + a + b + c, n == 1 + a + b + c)
gate_ok = ok

if not gate_only and gate_ok:
    sh = {r["class"]: r for r in csv.DictReader(open(out / "shares.tsv"), delimiter="\t")}
    den = {int(r["rows"]) for r in sh.values()}
    tot = sum(int(r["count"]) for r in sh.values())
    check("total: share denominator and class counts", f"{sorted(den)} / {tot}", 619, den == {619} and tot == 619)
    struct_ok = ok   # gates and the total: a failure here means the chain itself is broken
    for k, t in SHARES.items():
        v = float(sh[k]["share_pct"])
        inband = abs(v - t) <= 0.04 * t
        lines.append(f"{'PASS' if inband else 'FAIL'}\t{'MAIN' if k == 'full' else 'side'}: share {k} (within 4 percent)\tours={v:.2f}\tpaper={t}")
        if k == "full":
            main = (v, t, inband)
    tab = {r["major"]: r for r in csv.DictReader(open(out / "table2.tsv"), delimiter="\t")}
    exact = 0
    for m, t in TABLE2.items():
        o = tuple(int(tab[m][k]) for k in ("full", "partial", "none"))
        exact += o == t
        lines.append(f"{'PASS' if o == t else 'FAIL'}\tside: Table 2 major group {m} (full, partial, none)\tours={o}\tpaper={t}")
    lines.append(f"INFO\tTable 2 rows matching exactly\t{exact} of 10")

if not gate_only and gate_ok:
    # Added by the second check (28 December 2026): the exit code says whether the chain ran, not whether it matched.
    lines.append(f"RESULT\tmain number {'matches' if main[2] else 'misses'}\tours={main[0]:.2f}\tpaper={main[1]}")
name = "gate.txt" if gate_only else "checks.txt"
(out / name).write_text("\n".join(lines) + "\n")
print("\n".join(lines))
# exit 0: every gate and the total passed (the main number may match or miss, see RESULT); exit 1: a gate or the total failed
sys.exit(0 if (gate_ok if gate_only else (gate_ok and struct_ok)) else 1)

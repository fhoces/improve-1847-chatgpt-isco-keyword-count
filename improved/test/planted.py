"""Planted errors (log/frozen.txt P1 to P4): each copy of the code gets one error; the checks must fail.
Usage: python3 -I test/planted.py <project folder> <inputs folder>"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
root = Path(sys.argv[1]).resolve(); inp = Path(sys.argv[2]).resolve()
PLANTS = {
    "P1 wrong filter: unit groups only": ("code/settings.py", '"unit": "all_levels"', '"unit": "unit_only"'),
    "P2 wrong key: major group from the last digit": ("code/count_words.py", '"major": code[0]', '"major": code[-1]'),
    "P3 word list cut to its first half": ("code/count_words.py", "    return items\n", "    return items[: len(items) // 2]\n"),
    "P4 shares over unit groups only": ("code/run_all.py", "N = len(res)", 'N = sum(1 for r in res if r["level"] == 4)'),
}
allok = True
for name, (f, a, b) in PLANTS.items():
    d = Path(tempfile.mkdtemp())
    for sub in ("code", "test"):
        shutil.copytree(root / sub, d / sub)
    p = d / f; s = p.read_text()
    assert s.count(a) == 1, "plant not applied: " + name
    p.write_text(s.replace(a, b))
    r = subprocess.run([sys.executable, "-I", str(d / "code/run_all.py"), str(inp), str(d / "out")], capture_output=True, text=True)
    caught = r.returncode != 0 and ("FAIL" in r.stdout)
    fails = [l.split("\t")[1] for l in r.stdout.splitlines() if l.startswith("FAIL") and not l.split("\t")[1].startswith(("MAIN", "side"))]
    print(f"{'CAUGHT' if caught and fails else 'MISSED'}\t{name}\tfailed checks: {'; '.join(sorted(set(fails))) or 'none besides the main number'}")
    allok = allok and caught and bool(fails)
    shutil.rmtree(d)
sys.exit(0 if allok else 1)

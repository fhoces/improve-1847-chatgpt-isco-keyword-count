"""Classify every ISCO-08 row by the number of AI task words (note 2 of the article) in its text."""
import csv, re, sys
from pathlib import Path
import openpyxl

NOTE_START = "These tasks include:"
NOTE_END = re.compile(r"\n\s*3\.\s+There are")


def read_word_list(article_txt):
    """Note 2 of the article (p. 114), read from the text copy at run time."""
    text = Path(article_txt).read_text(encoding="utf-8")
    i = text.find(NOTE_START)
    if i < 0:
        sys.exit("STOP: note 2 not found in " + str(article_txt))
    m = NOTE_END.search(text, i)
    if not m:
        sys.exit("STOP: end of note 2 not found")
    body = " ".join(text[i + len(NOTE_START):m.start()].split())
    body = body.rstrip(".")
    items = []
    for part in body.split(","):
        part = part.strip()
        if part.startswith("and "):
            part = part[4:]
        # the last item is "typing and data-processing"
        for p in re.split(r"\s+and\s+", part):
            if p:
                items.append(p.strip().lower())
    return items


def read_isco(xlsx):
    ws = openpyxl.load_workbook(xlsx, read_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    head = [str(h).strip() for h in rows[0]]
    need = ["Level", "ISCO 08 Code", "Title EN", "Definition", "Tasks include"]
    for n in need:
        if n not in head:
            sys.exit("STOP: column missing in the ISCO file: " + n)
    ix = {n: head.index(n) for n in need}
    out = []
    for r in rows[1:]:
        if r is None or r[ix["ISCO 08 Code"]] is None:
            continue
        code = str(r[ix["ISCO 08 Code"]]).strip()
        level = int(str(r[ix["Level"]]).strip())
        out.append({
            "code": code,
            "level": level,
            "major": code[0],
            "title": r[ix["Title EN"]] or "",
            "definition": r[ix["Definition"]] or "",
            "tasks": r[ix["Tasks include"]] or "",
        })
    return out


def pattern(word):
    # whole word, case-insensitive; a hyphen in a list word also matches a space
    w = re.escape(word).replace(r"\-", r"[-\s]")
    return re.compile(r"(?<![A-Za-z])" + w + r"(?![A-Za-z])", re.IGNORECASE)


def classify(n, s):
    if n > 7:
        return "full"
    if n == 7:
        return "full" if s["seven_is"] == "full" else "partial"
    if n > 3:
        return "partial"
    if n == 3:
        return "partial" if s["three_is"] == "partial" else "none"
    return "none"


def run(xlsx, article_txt, s):
    words = read_word_list(article_txt)
    pats = [(w, pattern(w)) for w in words]
    rows = read_isco(xlsx)
    if s["unit"] == "unit_only":
        rows = [r for r in rows if r["level"] == 4]
    res = []
    for r in rows:
        txt = r["tasks"] if s["text"] == "tasks" else r["definition"] + " " + r["tasks"]
        txt = " ".join(str(txt).split())
        hits = {w: len(p.findall(txt)) for w, p in pats}
        n = sum(1 for v in hits.values() if v) if s["count"] == "distinct" else sum(hits.values())
        res.append({"code": r["code"], "level": r["level"], "major": r["major"], "n_words": n,
                    "class": classify(n, s), "words": " ".join(w for w, v in hits.items() if v)})
    return words, rows, res


def write_tsv(path, recs, cols):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(recs)

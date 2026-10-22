#!/usr/bin/env python3
"""
resume_stats.py - the parser's view of a resume plus the numbers a reviewer needs.

Usage:
    python resume_stats.py resume.pdf
    python resume_stats.py resume.docx      (converts nothing; reads paragraphs directly)
    python resume_stats.py resume.txt

Prints:
  1. Parser view: the first lines in the order a text extractor sees them.
     If a title is separated from its dates or two columns interleave, the ATS
     sees the same mess.
  2. Structure: page count, word count, sections found and their order.
  3. Bullets: count, share with a number, length, repeated opening verbs.
  4. Language: buzzwords and weak openers found.
  5. Dates: formats used, date ranges, gaps over 3 months between roles.
  6. Skills claimed in a skills line but never mentioned in any bullet.

These are inputs to judgment, not verdicts. Standard library plus poppler
(pdftotext, pdfinfo) for PDFs.
"""
import re
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
GLYPHS = "•●▪◦‣∙\uf0b7\uf0a7\uf076\uf0d8"
MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
MONTH_RE = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
RANGE_RE = re.compile(
    rf"{MONTH_RE}\s+((?:19|20)\d{{2}})\s*[–—-]\s*(?:{MONTH_RE}\s+((?:19|20)\d{{2}})|(Present|Current|Now))",
    re.I)
HEADINGS = ["education", "experience", "work experience", "professional experience", "skills",
            "technical skills", "projects", "summary", "objective", "profile", "certifications",
            "achievements", "awards", "publications", "leadership", "activities", "interests",
            "declaration", "languages", "coursework", "relevant coursework", "research"]
BUZZ = ["leverag", "utiliz", "synerg", "spearhead", "orchestrat", "revolutioniz", "cutting-edge",
        "cutting edge", "passionate", "results-driven", "detail-oriented", "team player", "dynamic",
        "robust", "seamless", "innovative", "world-class", "best-in-class", "various", "numerous",
        "successfully", "hardworking", "self-starter", "go-getter", "impactful", "state-of-the-art"]
WEAK = ["responsible for", "helped", "assisted", "worked on", "handled", "participated in",
        "involved in", "tasked with"]


def read(path):
    ext = path.suffix.lower()
    meta = {}
    if ext == ".pdf":
        raw = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True).stdout
        layout = subprocess.run(["pdftotext", "-layout", str(path), "-"],
                                capture_output=True, text=True).stdout
        info = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True).stdout
        m = re.search(r"Pages:\s+(\d+)", info)
        meta["pages"] = int(m.group(1)) if m else "?"
        lines = [l.strip() for l in raw.splitlines() if l.strip() and l.strip() not in GLYPHS]
        bullets, cur = [], None
        for l in layout.splitlines():
            st = l.strip()
            if st[:1] and st[0] in GLYPHS:
                if cur:
                    bullets.append(cur)
                cur = st[1:].strip()
            elif cur and st and l[:1].isspace():
                cur += " " + st
            else:
                if cur:
                    bullets.append(cur)
                cur = None
        if cur:
            bullets.append(cur)
        meta["extractable"] = len(raw.strip()) > 200
        return lines, bullets, meta
    if ext == ".docx":
        with zipfile.ZipFile(path) as z:
            root = ET.fromstring(z.read("word/document.xml"))
        lines, bullets = [], []
        for p in root.iter(W + "p"):
            t = "".join(x.text or "" for x in p.iter(W + "t")).strip()
            if not t:
                continue
            lines.append(t)
            ppr = p.find(W + "pPr")
            lst = ppr is not None and ppr.find(W + "numPr") is not None
            if ppr is not None and not lst:
                ps = ppr.find(W + "pStyle")
                lst = ps is not None and "list" in (ps.get(W + "val") or "").lower()
            if lst:
                bullets.append(t)
            elif t[0] in GLYPHS + "-*":
                bullets.append(t[1:].strip())
        meta["pages"] = "n/a (convert to PDF for page count)"
        meta["extractable"] = True
        return lines, bullets, meta
    lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    bullets = [l[1:].strip() for l in lines if l[0] in GLYPHS + "-*" and len(l) > 2]
    meta["pages"] = "n/a (text input)"
    meta["extractable"] = True
    return lines, bullets, meta


def months(mon, yr):
    return int(yr) * 12 + MONTHS[mon[:3].lower()]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    lines, bullets, meta = read(path)
    text = "\n".join(lines)
    words = len(text.split())

    print(f"=== {path.name} ===")
    print(f"Pages: {meta['pages']} | Words: {words} | Extractable text: "
          f"{'yes' if meta['extractable'] else 'NO - image-based, invisible to ATS search'}\n")

    print("--- 1. Parser view (first 15 lines, extraction order) ---")
    for l in lines[:15]:
        print("  " + l[:110])
    print()

    print("--- 2. Sections (in order found) ---")
    found = [l for l in lines if l.lower().rstrip(":") in HEADINGS]
    print("  " + (" -> ".join(found) if found else "none detected (non-standard headings?)"))
    print()

    print("--- 3. Bullets ---")
    if bullets:
        n = len(bullets)
        with_num = sum(1 for b in bullets if re.search(r"\d", b))
        lens = [len(b.split()) for b in bullets]
        print(f"  Count: {n} | With a number: {with_num}/{n} ({100 * with_num // n}%)")
        print(f"  Words per bullet: avg {sum(lens) / n:.0f}, max {max(lens)} "
              f"| Over 35 words (likely 3+ lines): {sum(1 for x in lens if x > 35)}")
        openers = Counter(re.split(r"\W+", b, maxsplit=1)[0].lower() for b in bullets if b)
        rep = [f"{w} x{c}" for w, c in openers.most_common() if c >= 2]
        print(f"  Distinct opening verbs: {len(openers)} | Repeated: {', '.join(rep) or 'none'}")
        periods = sum(1 for b in bullets if b.rstrip().endswith("."))
        if 0 < periods < n:
            print(f"  Inconsistent end punctuation: {periods} of {n} end with a period")
        elif periods == n:
            print("  All bullets end with a period (convention is none)")
    else:
        print("  No bullets detected")
    print()

    print("--- 4. Language ---")
    low = text.lower()
    buzz = Counter()
    for b in BUZZ:
        c = len(re.findall(rf"\b{re.escape(b)}", low))
        if c:
            buzz[b] = c
    weak = Counter()
    for b in bullets:
        for w in WEAK:
            if b.lower().startswith(w):
                weak[w] += 1
    print(f"  Buzzwords: {', '.join(f'{k} x{v}' for k, v in buzz.most_common()) or 'none'}")
    print(f"  Weak openers: {', '.join(f'{k} x{v}' for k, v in weak.items()) or 'none'}")
    print()

    print("--- 5. Dates ---")
    ranges = []
    for m in RANGE_RE.finditer(text):
        start = months(m.group(1), m.group(2))
        if m.group(5):
            t = date.today()
            end = t.year * 12 + t.month
        else:
            end = months(m.group(3), m.group(4))
        ranges.append((start, end, m.group(0)))
    fmts = set()
    if re.search(r"\b(January|February|March|April|August|September|October|November|December)\b", text):
        fmts.add("full month names")
    if re.search(r"\b(Jan|Feb|Mar|Apr|Aug|Sep|Sept|Oct|Nov|Dec)\b", text):
        fmts.add("abbreviated months")
    if re.search(r"\b\d{1,2}/(?:19|20)\d{2}\b", text):
        fmts.add("numeric (MM/YYYY)")
    if re.search(r"[‘'’]\d{2}\b", text):
        fmts.add("abbreviated years ('23)")
    print(f"  Formats used: {', '.join(sorted(fmts)) or 'none detected'}"
          f"{'  <- inconsistent' if len(fmts) > 1 else ''}")
    for r in ranges:
        print(f"  Range: {r[2]}")
    if len(ranges) >= 2:
        srt = sorted(ranges, key=lambda r: r[0])
        latest_end = srt[0][1]
        for s, e, label in srt[1:]:
            if s - latest_end > 3:
                print(f"  Gap of {s - latest_end} months before: {label}")
            latest_end = max(latest_end, e)
    print()

    print("--- 6. Skills claimed but not shown in any bullet ---")
    bullet_text = " ".join(bullets).lower()
    skill_lines = [l for l in lines if re.match(r"^[A-Za-z][\w &/+-]{1,30}:\s*\S", l) and l.count(",") >= 2]
    missing = []
    for l in skill_lines:
        for tok in l.split(":", 1)[1].split(","):
            tok = re.sub(r"\(.*?\)", "", tok).strip()
            if 1 < len(tok) < 30 and tok.lower() not in bullet_text:
                missing.append(tok)
    if not skill_lines:
        print("  No 'Category: a, b, c' skills lines found")
    else:
        print("  " + (", ".join(missing) if missing else "none - every listed skill appears in a bullet"))
        if missing:
            print("  (Not always wrong, but each is a claim with no evidence; a hiring manager may probe it)")


if __name__ == "__main__":
    main()

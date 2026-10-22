#!/usr/bin/env python3
"""
lint_resume.py - mechanical checks for a resume file.

Usage:
    python lint_resume.py resume.docx
    python lint_resume.py resume.pdf --pages 1
    python lint_resume.py resume.txt

.docx gives the most precise bullet checks (exact paragraphs) plus layout
checks (margins, page size, headers, tables, text boxes, images, font sizes).
.pdf adds text-extractability and page-count checks; bullet boundaries are
reconstructed heuristically, so treat PDF bullet findings as advisory.

Severity:
    ERROR  - violates a hard rule; fix before delivery
    WARN   - usually wrong; judge in context (e.g. "I" inside a product name)
    INFO   - worth a look

Exit code 1 if any ERROR, else 0. Standard library only, plus the poppler
tools pdftotext and pdfinfo for PDFs.
"""
import argparse
import re
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
BULLET_GLYPHS = "•●▪◦‣∙·*-–"

MONTH = r"(?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.?"
YEAR = r"(?:19|20)\d{2}"
DATE = rf"(?:{MONTH}\s+{YEAR}|{YEAR})"

findings = []  # (severity, category, message)


def add(sev, cat, msg):
    findings.append((sev, cat, msg))


def clip(s, n=90):
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1] + "…"


# ---------------------------------------------------------------- extraction

def extract_docx(path):
    """Return (lines, bullets) from a .docx and run layout checks."""
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        root = ET.fromstring(z.read("word/document.xml"))
        header_text = ""
        for n in names:
            if re.match(r"word/(header|footer)\d*\.xml", n):
                h = ET.fromstring(z.read(n))
                header_text += "".join(t.text or "" for t in h.iter(W + "t"))
    body = root.find(W + "body")

    if header_text.strip():
        add("ERROR", "layout", f"Text in header/footer (ATS may skip it): '{clip(header_text, 60)}'")
    if root.find(f".//{W}txbxContent") is not None:
        add("ERROR", "layout", "Text box found; content inside text boxes is often invisible to ATS")
    if root.find(f".//{W}drawing") is not None or root.find(f".//{W}pict") is not None:
        add("WARN", "layout", "Image or drawing found; resumes should have no graphics")
    if root.find(f".//{W}tbl") is not None:
        add("WARN", "layout", "Table found; layout tables can scramble ATS reading order")

    sect = body.find(W + "sectPr")
    if sect is not None:
        pg = sect.find(W + "pgSz")
        if pg is not None:
            w = int(pg.get(W + "w", 0))
            size = "Letter" if abs(w - 12240) < 60 else "A4" if abs(w - 11906) < 60 else f"custom ({w} twips wide)"
            add("INFO", "layout", f"Page size: {size} (Letter for US/Canada, A4 elsewhere)")
        mar = sect.find(W + "pgMar")
        if mar is not None:
            for side in ("top", "bottom", "left", "right"):
                v = int(mar.get(W + side, 1080)) / 1440
                if v < 0.6 - 1e-6 or v > 1.0 + 1e-6:
                    add("WARN", "layout", f"{side} margin {v:.2f} in is outside 0.6–1.0 in (0.75 recommended)")

    small = set()
    for sz in root.iter(W + "sz"):
        half = int(sz.get(W + "val", 21))
        if half < 19:
            small.add(half / 2)
    if small:
        add("WARN", "layout", f"Font sizes below 9.5 pt found: {sorted(small)} pt (10 pt floor; 9.5 only for tech lines)")

    lines, bullets = [], []
    for p in body.iter(W + "p"):
        text = "".join(t.text or "" for t in p.iter(W + "t")).strip()
        if not text:
            continue
        lines.append(text)
        ppr = p.find(W + "pPr")
        is_list = ppr is not None and ppr.find(W + "numPr") is not None
        if ppr is not None and not is_list:  # list defined on the paragraph style
            ps = ppr.find(W + "pStyle")
            is_list = ps is not None and "list" in (ps.get(W + "val") or "").lower()
        if is_list:
            bullets.append(text)
        elif text[0] in BULLET_GLYPHS and len(text) > 2 and text[1] == " ":
            bullets.append(text[1:].strip())
            add("INFO", "layout", f"Typed bullet glyph instead of a real list: '{clip(text, 50)}'")
    return lines, bullets


def extract_pdf(path, expected_pages):
    try:
        text = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True, check=True).stdout
    except (FileNotFoundError, subprocess.CalledProcessError) as e:
        add("ERROR", "pdf", f"pdftotext failed: {e}")
        return [], []
    if len(text.strip()) < 200:
        add("ERROR", "pdf", "Almost no extractable text; the PDF may be an image. ATS cannot parse it")
    else:
        add("INFO", "pdf", f"Text is extractable ({len(text.split())} words)")
    try:
        info = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, check=True).stdout
        m = re.search(r"Pages:\s+(\d+)", info)
        pages = int(m.group(1)) if m else None
        if pages is not None:
            if expected_pages and pages != expected_pages:
                add("ERROR", "pdf", f"Page count is {pages}, expected {expected_pages}")
            else:
                add("INFO", "pdf", f"Page count: {pages}")
        m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info)
        if m:
            w = float(m.group(1))
            size = "Letter" if abs(w - 612) < 3 else "A4" if abs(w - 595) < 3 else f"{w:.0f} pt wide"
            add("INFO", "pdf", f"Page size: {size}")
    except (FileNotFoundError, subprocess.CalledProcessError):
        add("WARN", "pdf", "pdfinfo unavailable; page count not checked")

    # Layout mode keeps each bullet glyph on the same line as its text and
    # indents wrapped continuation lines, which makes bullet boundaries reliable.
    try:
        layout = subprocess.run(["pdftotext", "-layout", str(path), "-"],
                                capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        layout = text
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    glyphs = "•●▪◦‣∙\uf0b7\uf0a7\uf076\uf0d8"  # incl. Symbol/Wingdings private-use bullets
    bullets, cur = [], None
    for l in layout.splitlines():
        st = l.strip()
        if st[:1] and st[0] in glyphs:
            if cur:
                bullets.append(cur)
            cur = st[1:].strip()
        elif cur and st and l[:1].isspace():
            cur += " " + st  # indented continuation of a wrapped bullet
        else:
            if cur:
                bullets.append(cur)
            cur = None
    if cur:
        bullets.append(cur)
    return lines, bullets


# ---------------------------------------------------------------- checks

WEAK_OPENERS = ["responsible for", "helped", "assisted", "worked on", "handled",
                "participated in", "was involved in", "involved in", "tasked with"]
INFLATED = ["amplif", "conceptualiz", "crafted", "elevat", "employed", "engaged",
            "engineered", "enhanc", "ensur", "foster", "headed", "honed", "innovat",
            "leverag", "master", "orchestrat", "perfect", "pioneer", "revolutioniz",
            "spearhead", "transform", "utiliz", "synerg"]
FLUFF = ["successfully", "various", "etc", "passionate", "excellent", "innovative",
         "strategically", "fast learner", "team player", "hard-working", "hardworking",
         "detail-oriented", "results-driven", "go-getter", "self-starter"]
SPELLED = r"\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|fifty|hundred)\b"


def check_bullets(bullets):
    if not bullets:
        add("WARN", "bullets", "No bullets detected")
        return
    first_words = Counter()
    for b in bullets:
        low = b.lower()
        if b.rstrip().endswith(".") and not b.rstrip().endswith("..."):
            add("ERROR", "bullets", f"Ends with a period: '{clip(b)}'")
        for w in WEAK_OPENERS:
            if low.startswith(w):
                add("ERROR", "bullets", f"Weak opener '{w}': '{clip(b)}'")
        if re.search(r"\bI\b(?![/-])", b) or re.search(r"\b(me|my|we|our|us)\b", b):
            add("WARN", "bullets", f"Personal pronoun: '{clip(b)}'")
        for stem in INFLATED:
            if re.search(rf"\b{stem}\w*", low):
                add("WARN", "wording", f"Inflated verb '{stem}…': '{clip(b)}'")
        for f in FLUFF:
            if re.search(rf"\b{re.escape(f)}\b", low):
                add("WARN", "wording", f"Filler '{f}': '{clip(b)}'")
        if re.search(SPELLED, low):
            add("WARN", "wording", f"Spelled-out number (use digits): '{clip(b)}'")
        if len(b) > 230:
            add("WARN", "bullets", f"Likely 3+ lines ({len(b)} chars); split it: '{clip(b)}'")
        if "[" in b and "]" in b:
            add("INFO", "bullets", f"Placeholder present; list it for the user: '{clip(b)}'")
        fw = re.split(r"\W+", b.strip(), maxsplit=1)[0].lower()
        if fw:
            first_words[fw] += 1
    for w, n in first_words.items():
        if n >= 3:
            add("WARN", "wording", f"Opening verb '{w}' used {n} times; vary it")


def check_text(lines):
    text = "\n".join(lines)
    for m in re.finditer(rf"{DATE}\s*[-—]\s*(?:{DATE}|Present|Current|Now)", text):
        add("ERROR", "dates", f"Hyphen or em dash in date range; use ' – ': '{m.group(0)}'")
    for m in re.finditer(rf"{DATE}–(?:{DATE}|Present)|{DATE}\s–(?=\S)|{DATE}–\s", text):
        add("ERROR", "dates", f"En dash needs a space on both sides: '{m.group(0)}'")
    for m in re.finditer(r"[–-]\s*(Current|Now|Ongoing|Till date|To date)\b", text, re.I):
        add("ERROR", "dates", f"Use 'Present', not '{m.group(1)}'")
    for m in re.finditer(rf"\b(Spring|Summer|Fall|Autumn|Winter)\s+{YEAR}", text):
        add("WARN", "dates", f"Season instead of month: '{m.group(0)}'")
    for m in re.finditer(r"[‘'’]\d{2}\b", text):
        add("WARN", "dates", f"Abbreviated year: '{m.group(0)}'")
    for m in re.finditer(rf"\b\d{{1,2}}/{YEAR}\b", text):
        add("WARN", "dates", f"Numeric date; use month name: '{m.group(0)}'")
    for m in re.finditer(r"\b(Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec)\.\s", text):
        add("WARN", "dates", f"No period after month abbreviation: '{m.group(0).strip()}'")

    if re.search(r"references\s+(are\s+)?available", text, re.I):
        add("ERROR", "content", "'References available upon request' wastes space")
    if re.search(r"microsoft office|ms office", text, re.I):
        add("WARN", "content", "Microsoft Office is assumed; remove it")
    if re.search(r"https?://|www\.", text):
        add("WARN", "contact", "Strip 'https://' and 'www.' from displayed URLs")
    if re.search(r"^\s*(e-?mail|phone|mobile|github|linkedin|portfolio)\s*:", text, re.I | re.M):
        add("WARN", "contact", "Drop labels like 'Email:' from the contact line")
    if re.search(r"\b(date of birth|DOB|marital status|father'?s name|nationality|religion)\b", text, re.I):
        add("ERROR", "contact", "Personal data (DOB, marital status, parents, religion) should be removed")
    if re.search(r"^\s*declaration\s*$", text, re.I | re.M):
        add("ERROR", "content", "Remove the 'Declaration' block")

    heads = {l.strip().lower() for l in lines if len(l) < 40}
    if not any("experience" in h for h in heads) and not any("projects" == h for h in heads):
        add("WARN", "structure", "No Experience or Projects heading found")
    if not any("education" in h for h in heads):
        add("WARN", "structure", "No Education heading found")
    if heads & {"summary", "objective", "profile", "professional summary", "career objective"}:
        add("INFO", "structure", "Summary/objective present; keep only for senior roles or career changers")
    creative = heads & {"toolbox", "what i know", "career journey", "things i've built",
                        "academic background", "employment history", "job history"}
    for h in creative:
        add("WARN", "structure", f"Non-standard heading '{h}'; use Skills, Experience, Projects, Education")


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Lint a resume (.docx, .pdf, .txt, .md)")
    ap.add_argument("file")
    ap.add_argument("--pages", type=int, default=None, help="expected page count (PDF)")
    args = ap.parse_args()
    path = Path(args.file)
    if not path.exists():
        sys.exit(f"File not found: {path}")

    ext = path.suffix.lower()
    if ext == ".docx":
        lines, bullets = extract_docx(path)
    elif ext == ".pdf":
        lines, bullets = extract_pdf(path, args.pages)
    else:
        lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
        bullets = [l.lstrip(BULLET_GLYPHS).strip() for l in lines
                   if l[:1] in BULLET_GLYPHS and len(l) > 2 and l[1] == " "]

    check_bullets(bullets)
    check_text(lines)

    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    findings.sort(key=lambda f: (order[f[0]], f[1]))
    counts = Counter(f[0] for f in findings)
    print(f"Resume lint: {path.name}  |  {len(bullets)} bullets  |  "
          f"{counts['ERROR']} errors, {counts['WARN']} warnings, {counts['INFO']} info\n")
    for sev, cat, msg in findings:
        print(f"[{sev:5}] {cat:9} {msg}")
    if not findings:
        print("No issues found.")
    sys.exit(1 if counts["ERROR"] else 0)


if __name__ == "__main__":
    main()

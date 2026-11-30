#!/usr/bin/env python3
"""
export_report.py — the standard PDF and Word versions of a run's REPORT.md.

Usage
  python3 tools/export_report.py --run research/<TICKER>/<date> [--preview DIR] [--formats pdf,docx]

Writes, in the run folder:
  "<Company> (<TICKER>) Equity Research Report <date>.pdf"   house-styled HTML printed by headless Chrome
  "<Company> (<TICKER>) Equity Research Report <date>.docx"  pandoc with the house Word template
  calc/export.json   (calc "Report export"): SHA-256 of REPORT.md and every embedded image at export
                     time, the outputs' SHA-256, size, PDF page count and DOCX image count. The
                     validator (S21) uses it to catch an export that no longer matches the report.

Rules
- It converts REPORT.md as written. It never edits text, numbers or charts: fix the markdown, then
  re-export.
- Markdown dialect: pandoc markdown with hard line breaks (the metadata block keeps one field
  per line) and WITHOUT $-math, sub/superscript, so "$64.32 … $100.50" and "~16%" stay literal.
- --preview DIR renders the PDF pages to PNG with macOS PDFKit (tools/assets/pdf2png.swift) for
  the mandatory visual check.
Needs: pandoc, Google Chrome (or Chromium/Brave) for the PDF. No LibreOffice or Word needed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
CSS = os.path.join(ASSETS, "report.css")
REFERENCE = os.path.join(ASSETS, "reference.docx")
FROM = ("markdown+hard_line_breaks+pipe_tables+lists_without_preceding_blankline"
        "-tex_math_dollars-tex_math_single_backslash-subscript-superscript")
BROWSERS = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium",
            "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
            "google-chrome", "chromium", "chromium-browser"]


class ExportError(RuntimeError):
    pass


FILE_REF = r"(?:calc|01_data|06_model)/[\w*/.-]+\.\w+|(?:0\d|1\d)_[a-z_]+\.md(?: §\d+)?|REPORT\.md"
E_REF = r"(?:\[E\d+\])+"


def _evidence(run: str) -> dict:
    import csv
    p = os.path.join(run, "04_evidence_log.csv")
    if not os.path.exists(p):
        return {}
    return {r["id"].strip(): r for r in csv.DictReader(open(p, encoding="utf-8"))}


def reader_markdown(run: str, md: str) -> str:
    """REPORT.md as the reader sees it: evidence ids and workings files become numbered footnotes
    (pandoc inline notes), so the text reads cleanly while every reference stays in the document.
    REPORT.md itself is unchanged and remains the record."""
    ev = _evidence(run)

    def e_note(ids):
        parts = []
        for i in ids:
            r = ev.get(i, {})
            src = re.sub(r"\s+", " ", r.get("source", "")).strip()
            loc = re.sub(r"\s+", " ", r.get("location", "")).strip()
            loc = loc if len(loc) <= 160 else loc[:157] + "…"
            parts.append(f"{i}: {src}" + (f", {loc}" if loc else "") + (f" (accessed {r['date_accessed']})"
                                                                         if r.get("date_accessed") else ""))
        txt = "; ".join(parts).replace("[", "(").replace("]", ")")
        return hold(f"^[Evidence log {txt}.]")

    notes = []

    def hold(note):                       # park finished notes so later passes never rewrite them
        notes.append(note)
        return f"\x00{len(notes) - 1}\x00"

    def f_note(files):
        return hold("^[Workings: " + "; ".join(files) + " (run folder).]")

    out = []
    for ln in md.split("\n"):
        if ln.startswith("#") or ln.startswith("<!--") or ln.startswith("!["):
            out.append(ln)
            continue
        if ln.startswith("Source:") and "Takeaway:" in ln:          # exhibit caption line
            src, tk = ln.split("Takeaway:", 1)
            files = re.findall(FILE_REF, src)
            rest = re.sub(FILE_REF, "", src[len("Source:"):])
            rest = re.sub(r"\(\s*[;,]?\s*\)|^[\s.;,]+|[\s.;,]+$", "", rest)
            rest = re.sub(r"\s*[;,]\s*(?=[;,)])", "", rest)
            note = f_note(files) if files else ""
            out.append((f"Source: {rest}. " if rest else "") + "Takeaway: " + tk.strip() + note)
            continue

        def paren(m):
            inner = m.group(1)
            files = re.findall(FILE_REF, inner)
            rest = re.sub(FILE_REF, "", inner)
            rest = re.sub(r"(?:^|[;,])\s*(?=[;,]|$)", "", rest).strip(" ;,")
            return (f" ({rest})" if rest else "") + f_note(files)
        ln = re.sub(r"\s*\(([^()]*(?:" + FILE_REF + r")[^()]*)\)", paren, ln)
        ln = re.sub(r"\s*" + E_REF, lambda m: e_note(re.findall(r"E\d+", m.group(0))), ln)
        ln = re.sub(r"(?<![\w/])(" + FILE_REF + r")", lambda m: f_note([m.group(1)]), ln)
        if re.fullmatch(r"\s*(?:\x00\d+\x00\s*)+", ln) and out:
            j = len(out) - 1                          # a line that is only a note joins the paragraph above
            while j > 0 and not out[j].strip():
                j -= 1
            out[j] = out[j].rstrip() + ln.strip()
            del out[j + 1:]
            continue
        out.append(ln)
    text = "\n".join(out)
    return re.sub(r"\x00(\d+)\x00", lambda m: notes[int(m.group(1))], text)


def _sha(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _pandoc() -> str:
    p = shutil.which("pandoc")
    if not p:
        raise ExportError("pandoc not found on PATH")
    return p


def _browser() -> str:
    for b in BROWSERS:
        if os.path.isabs(b) and os.path.exists(b):
            return b
        if not os.path.isabs(b) and shutil.which(b):
            return shutil.which(b)
    raise ExportError("no Chrome/Chromium/Brave found for PDF printing")


# --------------------------------------------------------------------------- #
# Word template: pandoc's default reference.docx restyled to the house style
# --------------------------------------------------------------------------- #
def _restyle(styles: str) -> str:
    font = '<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial" />'
    styles = re.sub(r'<w:rFonts w:asciiTheme="minorHAnsi"[^/]*/>', font, styles)
    styles = re.sub(r'<w:rFonts w:asciiTheme="majorHAnsi"[^/]*/>', font, styles)
    # document defaults: 10.5 pt body, 6 pt after
    styles = re.sub(r'(<w:rPrDefault>.*?<w:sz w:val=")24(" />\s*<w:szCs w:val=")24', r'\g<1>21\g<2>21', styles,
                    flags=re.S)
    styles = re.sub(r'(<w:pPrDefault>\s*<w:pPr>\s*<w:spacing w:after=")200', r'\g<1>120', styles)

    def style(sid, fn):
        nonlocal styles
        m = re.search(rf'<w:style [^>]*w:styleId="{sid}".*?</w:style>', styles, re.S)
        if m:
            styles = styles[:m.start()] + fn(m.group(0)) + styles[m.end():]

    def heading(size, before, after, color):
        def f(x):
            x = re.sub(r'<w:color [^/]*/>', f'<w:color w:val="{color}" />', x)
            x = re.sub(r'<w:sz w:val="\d+" />', f'<w:sz w:val="{size}" />', x)
            x = re.sub(r'<w:szCs w:val="\d+" />', f'<w:szCs w:val="{size}" />', x)
            return re.sub(r'<w:spacing [^/]*/>', f'<w:spacing w:before="{before}" w:after="{after}" />', x)
        return f
    style("Heading1", heading(30, 360, 120, "0B0B0B"))
    style("Heading2", heading(25, 280, 80, "0B0B0B"))
    style("Heading3", heading(21, 200, 60, "0B0B0B"))
    style("Heading4", heading(20, 160, 40, "52514E"))
    style("Title", lambda x: re.sub(r'<w:jc w:val="center" />', '<w:jc w:val="left" />',
                                    re.sub(r'<w:color [^/]*/>', '<w:color w:val="0B0B0B" />', x)))
    style("BodyText", lambda x: re.sub(r'<w:spacing [^/]*/>', '<w:spacing w:before="0" w:after="120" />', x))
    style("FirstParagraph", lambda x: x)
    style("Compact", lambda x: re.sub(r'<w:spacing [^/]*/>', '<w:spacing w:before="20" w:after="20" />', x))

    def table(x):
        borders = ('<w:tblBorders><w:top w:val="single" w:sz="6" w:space="0" w:color="C3C2B7"/>'
                   '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="C3C2B7"/>'
                   '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="E1E0D9"/></w:tblBorders>')
        x = x.replace('<w:tblInd w:w="0" w:type="dxa" />', '<w:tblInd w:w="0" w:type="dxa" />' + borders, 1)
        x = x.replace('</w:tblPr>', '</w:tblPr><w:rPr><w:sz w:val="17" /><w:szCs w:val="17" /></w:rPr>', 1)
        # header row: bold on a light wash
        return re.sub(r'(<w:tblStylePr w:type="firstRow">.*?<w:tcPr>)',
                      r'\1<w:shd w:val="clear" w:color="auto" w:fill="F0EFEC" />', x, count=1, flags=re.S)
    style("Table", table)
    return styles


def ensure_reference(rebuild: bool = False) -> str:
    if os.path.exists(REFERENCE) and not rebuild:
        return REFERENCE
    os.makedirs(ASSETS, exist_ok=True)
    tmp = tempfile.mkdtemp()
    base = os.path.join(tmp, "default.docx")
    subprocess.run([_pandoc(), "-o", base, "--print-default-data-file", "reference.docx"], check=True)
    zin = zipfile.ZipFile(base)
    out = REFERENCE + ".tmp"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                data = _restyle(data.decode("utf-8")).encode("utf-8")
            elif item.filename == "word/document.xml":
                # US Letter, 0.75 in margins
                data = data.decode("utf-8").replace(
                    "<w:sectPr />", '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1080" '
                    'w:right="1080" w:bottom="1080" w:left="1080" w:header="720" w:footer="720" w:gutter="0"/>'
                    '</w:sectPr>').encode("utf-8")
            zout.writestr(item, data)
    os.replace(out, REFERENCE)
    shutil.rmtree(tmp)
    return REFERENCE


# --------------------------------------------------------------------------- #
# export
# --------------------------------------------------------------------------- #
_NUM = re.compile(r"^[\s*(~≈<>+\-−–—$€£%]*(n/a|nil|—|–|-|\d[\d,.]*\s*(%|x|bn|m|pts?|pp|bps)?)"
                  r"[\s\w%$().,/+\-−–ªᵃ*]*$", re.I)


def _cell_text(c: str) -> str:
    return re.sub(r"<[^>]+>", "", c).strip()


def _align_table(t: str) -> str:
    """Right-align a column only when most of its body cells are numeric; text columns stay left."""
    rows = re.findall(r"<tr[^>]*>.*?</tr>", t, flags=re.S)
    body = [re.findall(r"<td[^>]*>.*?</td>", r, flags=re.S) for r in rows]
    body = [b for b in body if b]
    ncol = max((len(b) for b in body), default=0)
    numeric = []
    for j in range(ncol):
        vals = [_cell_text(b[j]) for b in body if j < len(b) and _cell_text(b[j])]
        hits = [v for v in vals if len(v) <= 40 and _NUM.match(v)]
        numeric.append(j > 0 and vals and len(hits) / len(vals) >= 0.6)

    def fix_row(r):
        k = [-1]

        cells = re.findall(r"<(?:td|th)[^>]*>(.*?)</(?:td|th)>", r, flags=re.S)

        def cell(m):
            k[0] += 1
            tag = m.group(1)
            txt = _cell_text(cells[k[0]]) if k[0] < len(cells) else ""
            al = "right" if (k[0] < len(numeric) and numeric[k[0]]
                             and (tag == "th" or len(txt) <= 40 or _NUM.match(txt))) else "left"
            attrs = re.sub(r'\s*style="[^"]*"', "", m.group(2))
            return f'<{tag}{attrs} style="text-align:{al}">'
        return re.sub(r"<(td|th)([^>]*)>", cell, r)
    return re.sub(r"<tr[^>]*>.*?</tr>", lambda m: fix_row(m.group(0)), t, flags=re.S)


def _names(run: str, md: str) -> tuple[str, str, str]:
    ticker = os.path.basename(os.path.dirname(os.path.abspath(run))).upper()
    date = os.path.basename(os.path.abspath(run))
    h1 = re.search(r"(?m)^#\s+(.+)$", md)
    company = ticker
    if h1:
        m = re.match(r"\s*(.+?)\s*\(", h1.group(1))
        company = m.group(1) if m else ticker
    company = re.sub(r"[/\\:*?\"<>|]", "", company)
    return company, ticker, date


def _images(md: str) -> list[str]:
    return re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", md)


def _pdf_pages(path: str) -> int:
    data = open(path, "rb").read()
    return len(re.findall(rb"/Type\s*/Page(?![s\w])", data))


def export(run: str, formats=("pdf", "docx"), preview: str | None = None) -> dict:
    rp = os.path.join(run, "REPORT.md")
    if not os.path.exists(rp):
        raise ExportError(f"missing {rp}")
    md = open(rp, encoding="utf-8").read()
    company, ticker, date = _names(run, md)
    imgs = _images(md)
    missing = [i for i in imgs if not os.path.exists(os.path.join(run, i))]
    if missing:
        raise ExportError(f"embedded images missing: {missing}")
    base = f"{company} ({ticker}) Equity Research Report {date}"
    title = re.search(r"(?m)^#\s+(.+)$", md)
    title = title.group(1) if title else base
    outputs = []
    pandoc = _pandoc()
    src_dir = tempfile.mkdtemp()
    src = os.path.join(src_dir, "REPORT.reader.md")
    open(src, "w", encoding="utf-8").write(reader_markdown(run, md))
    if "pdf" in formats:
        tmp = tempfile.mkdtemp()
        html = os.path.join(tmp, "report.html")
        footer = os.path.join(tmp, "footer.css")
        label = f"{company} ({ticker}) · Equity research · {date}".replace('"', "'")
        open(footer, "w").write(
            "@page { @bottom-left { content: \"%s\"; font: 7pt system-ui, -apple-system, Arial, sans-serif;"
            " color: #898781; } @bottom-right { content: \"Page \" counter(page) \" of \" counter(pages);"
            " font: 7pt system-ui, -apple-system, Arial, sans-serif; color: #898781; } }" % label)
        subprocess.run([pandoc, "-f", FROM, "-t", "html5", "--standalone", "--self-contained",
                        "--resource-path", os.path.abspath(run), "--css", CSS, "--css", footer,
                        "--metadata", f"pagetitle={title}", "-o", html, src], check=True, capture_output=True)
        h = open(html, encoding="utf-8").read()
        h = re.sub(r"<table[^>]*>.*?</table>", lambda m: _align_table(m.group(0)), h, flags=re.S)
        open(html, "w", encoding="utf-8").write(h)
        pdf = os.path.join(run, base + ".pdf")
        if os.path.exists(pdf):
            os.remove(pdf)
        r = subprocess.run([_browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                            "--print-to-pdf-no-header", "--no-first-run", "--no-default-browser-check",
                            f"--user-data-dir={os.path.join(tmp, 'profile')}", f"--print-to-pdf={pdf}",
                            "file://" + html], capture_output=True, text=True, timeout=180)
        if not os.path.exists(pdf):
            raise ExportError(f"PDF not written: {r.stderr[-600:]}")
        shutil.rmtree(tmp, ignore_errors=True)
        outputs.append({"format": "pdf", "file": os.path.basename(pdf), "sha256": _sha(pdf),
                        "bytes": os.path.getsize(pdf), "pages": _pdf_pages(pdf)})
        if preview:
            subprocess.run(["swift", os.path.join(ASSETS, "pdf2png.swift"), pdf, preview, "1.3"], check=True)
    if "docx" in formats:
        ref = ensure_reference()
        docx = os.path.join(run, base + ".docx")
        subprocess.run([pandoc, "-f", FROM, "-t", "docx", "--reference-doc", ref, "--dpi", "200",
                        "--resource-path", os.path.abspath(run), "--metadata", "lang=en-US", "-o", docx, src], check=True, capture_output=True)
        z = zipfile.ZipFile(docx)
        media = [n for n in z.namelist() if n.startswith("word/media/")]
        bad = z.testzip()
        if bad:
            raise ExportError(f"corrupt entry in docx: {bad}")
        # Structural round trip: the docx must keep every heading, table and image of the source.
        rt = subprocess.run([pandoc, "-f", "docx", "-t", "markdown", docx], capture_output=True, text=True,
                            check=True).stdout
        doc_xml = z.read("word/document.xml").decode("utf-8")
        want = {"headings": len(re.findall(r"(?m)^#{1,4}\s", md)),
                "tables": len(re.findall(r"(?m)^\|[-: |]+\|\s*$", md)),       # markdown table separator rows
                "images": len(imgs)}
        got = {"headings": len(re.findall(r"(?m)^#{1,4}\s", rt)),
               "tables": len(re.findall(r"<w:tbl>", doc_xml)),
               "images": len(media)}
        if got != want:
            raise ExportError(f"Word round trip lost content: expected {want}, found {got}")
        outputs.append({"format": "docx", "file": os.path.basename(docx), "sha256": _sha(docx),
                        "bytes": os.path.getsize(docx), "images": len(media), "roundtrip": got})
    return {"report_sha256": _sha(rp),
            "images": [{"path": i, "sha256": _sha(os.path.join(run, i))} for i in imgs],
            "outputs": outputs,
            "exported_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "tools": {"pandoc": subprocess.run([pandoc, "--version"], capture_output=True, text=True)
                      .stdout.splitlines()[0]}}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run", required=True)
    p.add_argument("--formats", default="pdf,docx")
    p.add_argument("--preview", help="render the PDF pages to PNG in this folder")
    p.add_argument("--rebuild-reference", action="store_true", help="regenerate tools/assets/reference.docx")
    x = p.parse_args(argv)
    try:
        if x.rebuild_reference:
            ensure_reference(rebuild=True)
        res = export(x.run, tuple(f.strip() for f in x.formats.split(",")), x.preview)
    except (ExportError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
        err = getattr(e, "stderr", None)
        print(f"EXPORT ERROR: {e}" + (f"\n{err[-800:] if isinstance(err, str) else err}" if err else ""),
              file=sys.stderr)
        return 2
    path = os.path.join(x.run, "calc", "export.json")
    json.dump({"calc": "Report export", "result": res}, open(path, "w"), indent=2)
    for o in res["outputs"]:
        extra = f"{o['pages']} pages" if o["format"] == "pdf" else f"{o['images']} images"
        print(f"wrote {o['file']}  ({o['bytes'] / 1024:,.0f} KB, {extra})")
    print(f"saved -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
assemble_report.py — fills a drafted REPORT.md with the generated tables, so tables are pasted by
tool and never retyped.

Usage
  python3 tools/assemble_report.py --run <run> --draft <draft.md> [--statements <md>]

Placeholders (each on its own line) are replaced with the matching table from calc/report_tables.md:
  @@SEG@@ segment forecasts · @@FIN@@ financial summary · @@QTR@@ quarterly estimates
  @@DCF@@ DCF sensitivity · @@GRID@@ EPS x multiple grid
  @@STMTS@@ the three statements from calc/statements.md (or --statements), dropping rows that are
            zero in every year
Writes <run>/REPORT.md.
"""
import argparse, os, re, sys

KEYS = {"@@SEG@@": "Segment forecasts", "@@FIN@@": "Financial summary", "@@QTR@@": "Quarterly estimates",
        "@@DCF@@": "DCF value per share", "@@GRID@@": "Value per share: EPS"}


def blocks(md):
    out, cur, name = {}, [], None
    for ln in md.splitlines():
        if ln.startswith("### "):
            if name:
                out[name] = "\n".join(cur).strip()
            name, cur = ln[4:], []
        elif name:
            cur.append(ln)
    if name:
        out[name] = "\n".join(cur).strip()
    return out


def statements(md):
    keep = []
    for ln in md.splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")] if ln.startswith("|") else []
        nums = cells[1:]
        if nums and all(re.fullmatch(r"-?0(\.0+)?", c) for c in nums):
            continue                                   # a row that is zero in every year
        keep.append(ln)
    return "\n".join(keep).strip()


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run", required=True); p.add_argument("--draft", required=True)
    p.add_argument("--statements")
    x = p.parse_args(argv)
    d = open(x.draft, encoding="utf-8").read()
    t = blocks(open(os.path.join(x.run, "calc", "report_tables.md"), encoding="utf-8").read())
    for ph, key in KEYS.items():
        if ph in d:
            name = next((k for k in t if k.startswith(key)), None)
            if not name:
                sys.exit(f"no table '{key}' in calc/report_tables.md")
            d = d.replace(ph, t[name])
    if "@@STMTS@@" in d:
        src = x.statements or os.path.join(x.run, "calc", "statements.md")
        d = d.replace("@@STMTS@@", statements(open(src, encoding="utf-8").read()))
    left = re.findall(r"@@\w+@@", d)
    if left:
        sys.exit(f"unfilled placeholders: {left}")
    open(os.path.join(x.run, "REPORT.md"), "w", encoding="utf-8").write(d)
    print(f"wrote {os.path.join(x.run, 'REPORT.md')}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""States Quick Reference Guide for chosen states/provinces.

Usage:
  python3 generate_quickref.py MI OH IN --out /path/to/folder [--name FILE_NAME]

Writes <name>.md and <name>.pdf (default name: States_Quick_Reference_Guide_<codes>).
One state per page, no cover page. Run only when asked.
"""
import argparse, html, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def sections(text):
    out, cur, buf = {}, None, []
    for line in text.split("\n"):
        if line.startswith("## "):
            if cur is not None:
                out[cur] = buf
            cur, buf = line[3:].strip(), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = buf
    return out

def clean(line):
    line = re.sub(r"\s*_\[Last confirmed:[^\]]*\]_", "", line)
    line = re.sub(r"\s*\((blocked to [^)]*)\)", "", line)
    line = re.sub(r";?\s*local: \S+", "", line)
    return line.strip()

def guide_data(lines):
    """Parse '## Quick reference guide data'."""
    data, key = {}, None
    for l in lines:
        m = re.match(r"- ([A-Za-z ]+):\s*$", l)
        if m:
            key = m.group(1).strip(); data[key] = []; continue
        if key is None:
            continue
        if key == "Escorts table":
            if l.startswith("|") and not re.match(r"\|\s*-", l):
                cells = [c.strip() for c in l.strip().strip("|").split("|")]
                if cells[0] != "ESCORTS":
                    data[key].append(cells)
        elif l.startswith("  - "):
            data[key].append(l[4:].strip())
    return data

def subsection(lines, head):
    out, on = [], False
    for l in lines:
        if l.startswith("### "):
            on = l[4:].strip().lower().startswith(head.lower()); continue
        if on and l.strip():
            out.append(clean(l))
    return out

def before_sub(lines):
    out = []
    for l in lines:
        if l.startswith("### "):
            break
        if l.strip():
            out.append(clean(l))
    return out

def urls(lines):
    res = []
    for l in lines:
        res += [u.rstrip(".") for u in re.findall(r"https?://[^\s;,)]+", l)]
    return res

def strip_bullet(l):
    return re.sub(r"^-\s*", "", l).strip()

def join(items, sep=" "):
    items = [strip_bullet(x) for x in items if strip_bullet(x)]
    return sep.join(items) if items else "verify"

def build_state(code):
    text = read(os.path.join(HERE, code + ".md"))
    sec = sections(text)
    m = re.search(r"Page last checked:\s*(\S+)", text)
    nm = re.match(r"#\s*\S+\s*-\s*(.+)", text.strip().split("\n")[0])
    name = nm.group(1).strip() if nm else code
    checked = m.group(1) if m else "verify"
    g = guide_data(sec.get("Quick reference guide data", []))

    prov_lines = before_sub(sec.get("Permit provisions and general conditions", []))
    prov = []
    for l in [x for x in prov_lines if not strip_bullet(x).lower().startswith("alternate")]:
        u = urls([l])
        label = re.split(r":\s*https?://", strip_bullet(l))[0]
        prov.append(label + (" " + u[0] if u else ""))
    provision = " · ".join(prov) if prov else "verify"

    if g:
        permit = join(g.get("Permit", []))
        travel_items = [strip_bullet(x) for x in g.get("Travel time", [])]
        holidays = join(g.get("Holidays", []))
        curfews = join(g.get("Curfews", []))
        toll = join(g.get("Toll", []))
        rows = g.get("Escorts table", [])
        notes_esc = g.get("Escort notes", [])
        flags = join(g.get("Flags", []))
        notes = join(g.get("Notes", []))
        frost = join(g.get("Frost", []))
        sources = join(g.get("Sources", []), " ")
    else:
        # fallback: build what the other sections hold
        office = before_sub(sec.get("Permit office", []))
        permit = "verify. " + (strip_bullet(office[0]) if office else "")
        travel_items = [strip_bullet(x) for x in (subsection(sec.get("Travel hours, weekends, holidays and curfews", []), "Travel hours: summary") or before_sub(sec.get("Travel hours, weekends, holidays and curfews", [])))]
        holidays = join([re.sub(r"^Holidays:\s*", "", strip_bullet(x)) for x in before_sub(sec.get("Holiday restrictions", [])) if "permit's own" not in x and not strip_bullet(x).startswith("Source")])
        curfews, toll, flags, notes = "verify", "verify", "verify", "verify"
        esc = subsection(sec.get("Escorts, pilot cars and police escort", []), "Escorts: triggers")
        rows = []
        hp = [strip_bullet(x) for x in esc if x.startswith("- High pole")]
        notes_esc = hp + ["Escort details: verify."]
        frost = join(subsection(sec.get("Seasonal / frost law restrictions", []), "Seasonal / frost laws"))
        sources = " · ".join(urls(prov_lines)[:2]) or "verify"

    if len(travel_items) > 1:
        travel = "\n\n" + "\n".join("  - " + t for t in travel_items)
    else:
        travel = travel_items[0] if travel_items else "verify"

    if not rows:
        rows = [[r, "verify", "verify"] for r in ("Length", "Width", "Height", "Weight")]
    escort_rows = "\n".join("| " + " | ".join(r) + " |" for r in rows)
    escort_notes = "\n".join("- " + strip_bullet(x) for x in notes_esc) if notes_esc else "- verify"

    tpl = read(os.path.join(HERE, "PRINT_TEMPLATE.md"))
    body = tpl.split("\n---\n", 1)[1]
    vals = {
        "{NAME}": name.upper(), "{CODE}": code,
        "{PROVISION}": provision, "{PERMIT}": permit, "{TRAVEL}": travel,
        "{HOLIDAYS}": holidays, "{CURFEWS}": curfews, "{TOLL}": toll,
        "{ESCORT_ROWS}": escort_rows, "{ESCORT_NOTES}": escort_notes,
        "{FLAGS}": flags, "{NOTES}": notes, "{FROST}": frost, "{SOURCES}": sources,
        "{LAST_CHECKED}": checked,
    }
    for k, v in vals.items():
        body = body.replace(k, v)
    # blank line after table before notes
    lines, out = body.strip().split("\n"), []
    for i, l in enumerate(lines):
        out.append(l)
        if l.startswith("|") and i + 1 < len(lines) and lines[i+1].strip() and not lines[i+1].startswith("|"):
            out.append("")
    return "\n".join(out) + "\n"

CSS = """
@page { size: %(w)s %(h)s; margin: 0.32in 0.34in 0.3in 0.34in; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: %(fs).2fpt; line-height: 1.3; color: #111; }
.state { page-break-after: always; }
.state:last-child { page-break-after: auto; }
h1 { font-size: %(h1).1fpt; margin: 0 0 6pt 0; padding: 4pt 6pt; background: #1f3864; color: #fff; letter-spacing: 0.3pt; }
p { margin: 2.5pt 0; }
ul { margin: 1pt 0 2pt 0; padding-left: 14pt; }
li { margin: 0.5pt 0; }
table { border-collapse: collapse; width: 100%%; margin: 5pt 0 3pt 0; font-size: %(tb).2fpt; }
th, td { border: 1px solid #666; padding: 2pt 4pt; text-align: left; vertical-align: top; }
th { background: #ffd966; text-align: center; font-weight: bold; }
td:first-child { font-weight: bold; width: 14%%; }
hr { border: none; border-top: 1px solid #999; margin: 5pt 0 2pt 0; }
a { color: #1a4fa0; text-decoration: underline; word-break: break-all; }
"""

def render(states_md, out_pdf, fs, size):
    import markdown
    w, h = size
    parts = ['<div class="state">' + markdown.markdown(md, extensions=["tables"]) + "</div>" for md in states_md]
    css = CSS % {"w": w, "h": h, "fs": fs, "h1": fs + 3.5, "tb": fs - 0.3}
    doc = "<!doctype html><html><head><meta charset='utf-8'><style>" + css + "</style></head><body>" + "".join(parts) + "</body></html>"
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        sys.exit("No Chrome/Chromium found for PDF output.")
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "q.html")
        with open(src, "w", encoding="utf-8") as f:
            f.write(doc)
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        "--print-to-pdf=" + out_pdf, "file://" + src],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    info = subprocess.run(["pdfinfo", out_pdf], capture_output=True, text=True).stdout
    m = re.search(r"Pages:\s+(\d+)", info)
    return int(m.group(1)) if m else -1

def main():
    ap = argparse.ArgumentParser(description="States Quick Reference Guide for chosen states/provinces.")
    ap.add_argument("states", nargs="+", help="State/province codes, e.g. MI OH IN")
    ap.add_argument("--out", required=True, help="Folder to write the .md and .pdf")
    ap.add_argument("--name", help="Output file name without extension")
    a = ap.parse_args()
    codes = [s.upper() for s in a.states]
    missing = [c for c in codes if not os.path.exists(os.path.join(HERE, c + ".md"))]
    if missing:
        sys.exit("No state file for: " + ", ".join(missing))
    built = [build_state(c) for c in codes]
    os.makedirs(a.out, exist_ok=True)
    name = a.name or "States_Quick_Reference_Guide_" + "_".join(codes)
    md_path = os.path.join(a.out, name + ".md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n<div style='page-break-after: always'></div>\n\n".join(built))
    pdf_path = os.path.join(a.out, name + ".pdf")
    n = len(codes)
    used = None
    for size in (("5.5in", "8.5in"), ("8.5in", "11in")):
        fs = 9.0
        while fs >= 6.5:
            pages = render(built, pdf_path, fs, size)
            if pages == n:
                used = (size, fs, pages); break
            fs -= 0.25
        if used:
            break
    print(md_path)
    print(pdf_path)
    if used:
        print("pages=%d size=%s font=%.2fpt" % (used[2], "x".join(used[0]), used[1]))
    else:
        print("WARNING: could not fit one state per page; PDF has %d pages for %d states" % (pages, n))

if __name__ == "__main__":
    main()

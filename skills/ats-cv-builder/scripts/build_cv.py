#!/usr/bin/env python3
"""Build ATS-friendly CV PDFs from JSON files with headless Chrome.

Standard library only. Each JSON file becomes <file_name>.html and <file_name>.pdf.

    python3 build_cv.py cv_tr.json cv_en.json --out out/ --check

See ../SKILL.md for the JSON schema and the writing rules.
"""
import argparse
import base64
import html
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]

CSS = """
@page { size: __PAGE__; margin: 13mm 15mm; }
* { box-sizing: border-box; }
body { font-family: Arial, Helvetica, "Liberation Sans", sans-serif; font-size: 9.6pt;
       line-height: 1.32; color: #111; margin: 0; }
.head { display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; }
.head img { width: 28mm; height: 35mm; object-fit: cover; }
h1 { font-size: 20pt; margin: 0 0 2px 0; letter-spacing: .3px; }
.headline { font-size: 11pt; font-weight: bold; color: __ACCENT__; margin-bottom: 4px; }
.contact { font-size: 9.2pt; color: #222; }
h2 { font-size: 10.4pt; text-transform: uppercase; letter-spacing: .6px; color: __ACCENT__;
     border-bottom: 1px solid __ACCENT__; margin: 11px 0 5px 0; padding-bottom: 1px; break-after: avoid; }
p { margin: 0 0 3px 0; }
ul { margin: 2px 0 0 0; padding-left: 15px; }
li { margin: 1px 0; break-inside: avoid; }
.entry { margin-bottom: 7px; }
.row { display: flex; justify-content: space-between; gap: 12px; break-after: avoid; }
.row .t { font-weight: bold; }
.row .d { white-space: nowrap; font-weight: bold; color: #333; }
.org { font-style: italic; color: #333; break-after: avoid; }
"""


def find_chrome():
    if os.environ.get("CHROME_PATH"):
        return os.environ["CHROME_PATH"]
    for c in CHROME_CANDIDATES:
        if os.path.isabs(c) and os.path.exists(c):
            return c
        if not os.path.isabs(c) and shutil.which(c):
            return shutil.which(c)
    sys.exit("Chrome, Chromium or Edge not found. Set CHROME_PATH to the browser binary.")


def inline(text):
    """Escape text; **bold** becomes <b>bold</b>."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(str(text)))


def entry(e):
    h = '<div class="entry"><div class="row">'
    h += f'<span class="t">{inline(e.get("title", ""))}</span><span class="d">{inline(e.get("date", ""))}</span></div>'
    if e.get("org"):
        h += f'<div class="org">{inline(e["org"])}</div>'
    for n in e.get("notes", []):
        h += f"<div>{inline(n)}</div>"
    if e.get("intro"):
        h += f'<p>{inline(e["intro"])}</p>'
    if e.get("bullets"):
        h += "<ul>" + "".join(f"<li>{inline(b)}</li>" for b in e["bullets"]) + "</ul>"
    return h + "</div>"


def section(s):
    kind = s.get("type", "text")
    if kind == "text":
        body = "".join(f"<p>{inline(t)}</p>" for t in (s["text"] if isinstance(s["text"], list) else [s["text"]]))
    elif kind == "inline":
        body = f'<p>{" · ".join(inline(i) for i in s["items"])}</p>'
    elif kind == "list":
        body = "<ul>" + "".join(f"<li>{inline(i)}</li>" for i in s["items"]) + "</ul>"
    elif kind == "entries":
        body = "".join(entry(e) for e in s["items"])
    elif kind == "kv":
        body = "".join(f"<p><b>{inline(k)}:</b> {inline(v)}</p>" for k, v in s["items"])
    else:
        raise ValueError(f"unknown section type: {kind}")
    if s.get("after"):  # optional extra line, e.g. a tools line under core skills
        body += "".join(f"<p>{inline(t)}</p>" for t in s["after"])
    return f'<h2>{inline(s["title"])}</h2>{body}'


def photo_tag(cv, base_dir):
    if not cv.get("photo"):
        return ""
    p = (base_dir / cv["photo"]).resolve()
    mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
    data = base64.b64encode(p.read_bytes()).decode()
    return f'<img src="data:{mime};base64,{data}" alt="">'


def render(cv, base_dir):
    head = f'<h1>{inline(cv["name"])}</h1>'
    if cv.get("headline"):
        head += f'<div class="headline">{inline(cv["headline"])}</div>'
    head += '<div class="contact">' + " | ".join(inline(c) for c in cv.get("contact", [])) + "</div>"
    if cv.get("personal"):
        head += f'<div class="contact">{inline(cv["personal"])}</div>'
    body = f'<div class="head"><div>{head}</div>{photo_tag(cv, base_dir)}</div>'
    body += "".join(section(s) for s in cv["sections"])
    css = CSS.replace("__PAGE__", cv.get("page_size", "A4")).replace("__ACCENT__", cv.get("accent", "#1f3a5f"))
    title = cv.get("doc_title", cv["name"])
    # lang matters: with lang="tr" Chrome upper-cases i as İ in the headings.
    return (f'<!DOCTYPE html><html lang="{cv.get("lang", "en")}"><head><meta charset="utf-8">'
            f'<title>{inline(title)}</title><meta name="author" content="{inline(cv["name"])}">'
            f"<style>{css}</style></head><body>{body}</body></html>")


def page_count(pdf):
    return len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", pdf.read_bytes()))


def pdf_text(pdf):
    try:
        from pypdf import PdfReader  # optional
        return "\n".join(p.extract_text() or "" for p in PdfReader(str(pdf)).pages)
    except ImportError:
        pass
    if shutil.which("pdftotext"):
        r = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
    return None


def norm(s):
    s = unicodedata.normalize("NFC", s).casefold().replace("\u0307", "").replace("ı", "i")
    return re.sub(r"\s+", " ", s)


def check(cv, pdf, max_pages):
    ok = True
    n = page_count(pdf)
    print(f"  pages: {n}" + ("" if n <= max_pages else f"  <-- more than {max_pages}"))
    ok &= n <= max_pages
    text = pdf_text(pdf)
    if text is None:
        print("  text check skipped (install pypdf or poppler's pdftotext to enable it)")
        return ok
    t = norm(text)
    missing = [x for x in [cv["name"]] + [s["title"] for s in cv["sections"]] if norm(x) not in t]
    print("  text layer: " + ("name and all headings found" if not missing else f"MISSING {missing}"))
    return ok and not missing


def main():
    ap = argparse.ArgumentParser(description="Build ATS-friendly CV PDFs from JSON.")
    ap.add_argument("inputs", nargs="+", help="CV JSON files")
    ap.add_argument("--out", default="out", help="output folder (default: out)")
    ap.add_argument("--html-only", action="store_true", help="write HTML, skip PDF")
    ap.add_argument("--check", action="store_true", help="check page count and the PDF text layer")
    ap.add_argument("--max-pages", type=int, default=2)
    a = ap.parse_args()

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    chrome = None if a.html_only else find_chrome()
    all_ok = True
    for src in a.inputs:
        src = Path(src)
        cv = json.loads(src.read_text(encoding="utf-8"))
        base = cv.get("file_name") or src.stem
        hp = (out / f"{base}.html").resolve()
        hp.write_text(render(cv, src.parent), encoding="utf-8")
        if a.html_only:
            print(hp)
            continue
        pdf = (out / f"{base}.pdf").resolve()
        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", hp.as_uri()],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        print(pdf)
        if a.check:
            all_ok &= check(cv, pdf, a.max_pages)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

"""Typeset the public syllabi in _build/syllabi/src/ into static/files/syllabi/.

The markdown in src/ is the public text (made by make_public_kgu.py and
make_public_bilkent.py, or written by hand for the SNU courses). This script
only lays it out, with the same look as the Kyonggi course syllabi.

    python _build/syllabi/build_pdfs.py            # all
    python _build/syllabi/build_pdfs.py <name>.md  # one
"""

import sys
from pathlib import Path

import markdown
from weasyprint import CSS, HTML

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
OUT = HERE.parent.parent / "static" / "files" / "syllabi"
OUT.mkdir(parents=True, exist_ok=True)

FONTS = '"Malgun Gothic", "맑은 고딕", "Microsoft YaHei", "Segoe UI Symbol", sans-serif'

CSS_TEXT = """
@page {
    size: A4;
    margin: 22mm 20mm 24mm 20mm;
    @bottom-center {
        content: counter(page) " / " counter(pages);
        font-family: FONTS;
        font-size: 9pt;
        color: #888;
    }
}
html, body { font-family: FONTS; font-size: 10.5pt; line-height: 1.55; color: #1a1a1a; }
body { padding: 0; margin: 0; }
body > p:first-of-type { font-size: 9.5pt; color: #555; margin: 0 0 8px 0; }
ul.instructor-info {
    list-style: none; padding: 14px 18px; margin: 0 0 22px 0;
    background: #f4f6fa; border-left: 3px solid #0d2a4d;
}
ul.instructor-info li { margin: 0 0 5px 0; padding: 0; font-size: 10pt; line-height: 1.4; }
ul.instructor-info li strong {
    display: inline-block; min-width: 6.2em; margin-right: 6px; color: #0d2a4d; font-weight: 600;
}
p { margin: 0.4em 0; }
strong { font-weight: 700; color: #0d2a4d; }
p > strong:only-child {
    display: inline-block; font-size: 12.5pt; color: #0d2a4d;
    border-left: 3px solid #0d2a4d; padding: 2px 0 2px 8px;
    margin-top: 14px; margin-bottom: 4px; page-break-after: avoid;
}
ul, ol { margin: 0.3em 0 0.6em 0; padding-left: 1.4em; }
li { margin-bottom: 0.25em; }
li > p { margin: 0.1em 0; }
li > ul, li > ol { margin-top: 0.15em; }
table { width: 100%; border-collapse: collapse; margin: 14px 0 4px 0; page-break-inside: avoid; }
table th {
    background: #0d2a4d; color: #fff; text-align: left; padding: 7px 10px;
    font-size: 11pt; font-weight: 700; border: none; page-break-after: avoid;
}
table td { padding: 7px 10px; border: 1px solid #d0d6e0; }
table tbody:empty, table tbody tr:empty, table tbody td:empty { display: none; }
em { color: #555; }
a { color: #0d2a4d; text-decoration: none; word-break: break-all; }
""".replace("FONTS", FONTS)


def build(md_path):
    text = md_path.read_text(encoding="utf-8")
    lang = "en" if "Instructor</strong>" in text else "ko"
    body = markdown.markdown(text, extensions=["tables", "sane_lists"], output_format="html5")
    title = next((l.strip("* ") for l in text.splitlines() if l.startswith("**") and l.endswith("**")), md_path.stem)
    html = f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title></head><body>{body}</body></html>'
    out = OUT / (md_path.stem + ".pdf")
    HTML(string=html, base_url=str(HERE)).write_pdf(str(out), stylesheets=[CSS(string=CSS_TEXT)])
    print(f"{out.name}  {out.stat().st_size / 1024:.0f} KB  [{title}]")


if __name__ == "__main__":
    names = sys.argv[1:]
    paths = [SRC / n for n in names] if names else sorted(SRC.glob("*.md"))
    for p in paths:
        build(p)

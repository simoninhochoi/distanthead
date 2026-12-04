"""Make the public versions of the two Bilkent syllabi (Fall 2023, Spring 2024).

Reads the final .docx files from Google Drive (G:), turns paragraphs and the
weekly schedule tables into markdown, then strips contact details, office,
rooms, meeting times, calendar dates and operational notes (make-up classes,
spare hours, holidays). Every edit must hit exactly, so a changed source fails
loudly instead of leaking text.

    python _build/syllabi/make_public_bilkent.py
"""

import re
import sys
from pathlib import Path

import docx
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding="utf-8")

DRIVE = Path(r"G:\내 드라이브\Teachings")
OUT = Path(__file__).resolve().parent / "src"
OUT.mkdir(exist_ok=True)

GRAD = "\uf075"   # Wingdings black diamond: extra reading for graduate students
NOTE = "\uf06c"   # Wingdings filled circle: notes on deadlines and class meetings


def must(text, old, new, count=1):
    n = text.count(old)
    if n != count:
        raise SystemExit(f"expected {count} hit(s), found {n}: {old[:80]!r}")
    return text.replace(old, new)


def bullet_map(d):
    numxml = d.part.numbering_part.element
    absmap = {}
    for a in numxml.findall(qn("w:abstractNum")):
        lv = {}
        for l in a.findall(qn("w:lvl")):
            t = l.find(qn("w:lvlText"))
            lv[l.get(qn("w:ilvl"))] = t.get(qn("w:val")) if t is not None else ""
        absmap[a.get(qn("w:abstractNumId"))] = lv
    nummap = {n.get(qn("w:numId")): n.find(qn("w:abstractNumId")).get(qn("w:val"))
              for n in numxml.findall(qn("w:num"))}

    def sym(p):
        pPr = p._p.pPr
        if pPr is None or pPr.numPr is None or pPr.numPr.numId is None:
            return None
        il = pPr.numPr.ilvl.val if pPr.numPr.ilvl is not None else 0
        return absmap.get(nummap.get(str(pPr.numPr.numId.val)), {}).get(str(il), "?")
    return sym


def para_md(p, sym):
    text = p.text.strip()
    if not text:
        return ""
    runs = [r for r in p.runs if r.text.strip()]
    s = sym(p)
    if s is not None:
        return "* " + text
    if runs and all(r.bold for r in runs):
        return f"**{text}**"
    return text


def body_md(d, sym):
    """Paragraphs and tables in document order."""
    out = []
    tables = iter(d.tables)
    body = d.element.body
    for child in body.iterchildren():
        if child.tag == qn("w:p"):
            p = docx.text.paragraph.Paragraph(child, d)
            out.append(para_md(p, sym))
        elif child.tag == qn("w:tbl"):
            t = next(tables)
            out.append(table_md(t, sym))
    md = "\n\n".join(x for x in out if x)
    return md


def table_md(t, sym):
    if len(t.columns) != 1:
        return "<<TABLE>>"          # the weekly work-plan grid; dropped below
    cell = t.rows[0].cells[0]
    lines = []
    for i, p in enumerate(cell.paragraphs):
        text = p.text.strip()
        if not text:
            continue
        s = sym(p)
        if not lines:
            lines.append(f"| {text} |\n| :--- |\n")
        elif s == GRAD:
            lines.append(f"* ◆ {text}")
        elif s == NOTE:
            lines.append(f"* *{text}*")
        elif s is None and lines and lines[-1].startswith("* ") and text.startswith("http"):
            lines[-1] += " " + text
        else:
            lines.append(f"* {text}")
    return "\n".join(lines)


def strip_week_dates(md):
    # "| Week 2, Feb 7, 9. What is theory? |" -> "| Week 2. What is theory? |"
    months = "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec"
    return re.sub(rf"\| Week (\d+), (?:(?:{months}) \d+, )*(?:(?:{months}) )?\d+\.\s+",
                  r"| Week \1. ", md)


HEADER_EN = """{term}

<ul class="instructor-info">
<li><strong>Instructor</strong> Inho Choi</li>
<li><strong>Affiliation</strong> Department of International Relations, Bilkent University</li>
</ul>
"""


def ir_theory():
    d = docx.Document(DRIVE / "IR Theory_Bilkent" / "2024 Spring IR Theory - Syllabus.docx")
    md = body_md(d, bullet_map(d))
    md = re.sub(r"\A.*?Time & location:[^\n]*\n+", "", md, flags=re.S)
    md = HEADER_EN.format(term="Spring 2024 · IR 335") + "\n" + md
    md = strip_week_dates(md)
    md = must(md, "For example, on Feb 7, there will be a quiz on Week 2’s reading assignment. ",
              "For example, in Week 3 there will be a quiz on Week 2’s reading assignment. ")
    md = must(md, "The same quizzes from Week 9 to Week 16(except the Ramadan week).",
              "The same quizzes from Week 9 to Week 16 (except the holiday week).")
    md = must(md, " Attendance will be checked from February 2nd to the last class.",
              " Attendance will be checked from the first week to the last class.")
    md = must(md, "by February 4th and put a place-holder post", "by the end of Week 1 and put a place-holder post")
    md = must(md, " (Instructor out of town, make-up class on April 15, 5:30-7:00pm, the same classroom)", "")
    md = must(md, " (Mar 8 Spring break)", "")
    md = must(md, " (May 1 Labor Day holiday)", "")
    md = must(md, "| Week 11. Ramadan holiday |", "| Week 11. Holiday (no class) |")
    md = must(md, "Choi, Inho and Minju Kwon. 2024. “Ontological Complexity of Interpolity Orders: "
                  "The Encounter between Chosŏn and Tibet in Qing.” European Journal of International "
                  "Relations, OnlineFirst.",
              "Choi, Inho and Minju Kwon. 2025. “Ontological Complexity of Interpolity Orders: "
              "The Encounter between Chosŏn and Tibet in Qing.” European Journal of International "
              "Relations 31(1): 28–52.")
    return md


def eago():
    d = docx.Document(DRIVE / "East Asia and Global Order_Bilkent" / "2. IR Choi course - Syllabus.docx")
    md = body_md(d, bullet_map(d))
    md = re.sub(r"\A.*?Time & location:[^\n]*\n+", "", md, flags=re.S)
    md = HEADER_EN.format(term="Fall 2023 · IR 4146/5146") + "\n" + md
    md = strip_week_dates(md)
    # Deadlines: calendar dates -> weeks.
    for old, new in [("Due October 13th", "Due in Week 5"), ("Due November 3rd", "Due in Week 8"),
                     ("Due December 1st", "Due in Week 12"), ("due December 29th", "due after the last week")]:
        md = must(md, old, new, 2)
    # Spare hour, make-up meetings and the work-plan grid.
    md, n = re.subn(r"\n\nOur spare hour is the second hour of Friday[^\n]*\n\n"
                    r"I will use the spare hour on[^\n]*", "", md)
    assert n == 1, "spare-hour lines not found"
    md = re.sub(r"\n\nThe following table is a sample weekly work schedule.*?<<TABLE>>", "", md, flags=re.S)
    md = re.sub(r"\n\* \*This week will also cover the first part of[^\n]*\*", "", md)
    md = re.sub(r"\n\* \*Nov \d+(st|th) is also a two-hour class\.[^\n]*\*", "", md)
    md = must(md, "* *The final assignment topic selection due by October 13th*",
              "* *The final assignment topic selection due this week*")
    md = re.sub(r"\* \*Submit the review paper proposal\s*\(for undergraduates\)\s*and the summary of the "
                r"research proposal\s*\(for graduates\) with anticipated bibliography by November 3rd\.\*",
                "* *Submit the review paper proposal (for undergraduates) and the summary of the research "
                "proposal (for graduates) with anticipated bibliography this week.*", md)
    md = must(md, "* *Submit the introduction of the final assignment by December 1st.*",
              "* *Submit the introduction of the final assignment this week.*")
    md = must(md, "* *Submit the final assignments by December 29th*",
              "* *Submit the final assignments after the last week.*")
    md = must(md, "(Black diamonds indicate extra required readings for graduate students)",
              "*(◆ marks extra required readings for graduate students.)*")
    return md


JOBS = {
    "2024-spring-bilkent-ir-theory.md": ir_theory,
    "2023-fall-bilkent-east-asia-global-order.md": eago,
}

if __name__ == "__main__":
    for name, fn in JOBS.items():
        md = fn()
        for bad in ("@", "Office:", "Office Hour:", "A303", "A227", "A329", "<<TABLE>>",
                    "spare hour", "make-up", "Ramadan"):
            if bad in md:
                raise SystemExit(f"{name}: leftover {bad!r}")
        (OUT / name).write_text(md + "\n", encoding="utf-8")
        print("wrote", name, len(md))

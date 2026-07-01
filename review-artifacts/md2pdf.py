#!/usr/bin/env python3
"""Render the PJ1 agreement Markdown into a premium, consulting-grade PDF."""
import html
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak, Flowable,
)

SRC = r"C:\Users\tjfal\OneDrive\Desktop\Flight\PJ1-AI-DEVELOPER-AGREEMENT.md"
OUT = r"C:\Users\tjfal\OneDrive\Desktop\Flight\PJ1-AI-DEVELOPER-AGREEMENT.pdf"

# Cover metadata
TITLE = "AI Software Development, Integration & Growth-Partnership Agreement"
AGREEMENT_NO = "PJ1-2026-7341"
DATED = "June 8, 2026"
CLIENT = "Doug Cohen"
DEVELOPER = "Mukesh Thakur"

# Palette
NAVY = colors.HexColor("#0B1F3A")
NAVY2 = colors.HexColor("#13314F")
GOLD = colors.HexColor("#B08D3E")
INK = colors.HexColor("#1A1A1A")
MUTE = colors.HexColor("#6B7280")
HAIR = colors.HexColor("#D7DCE5")
LIGHTROW = colors.HexColor("#F4F6FA")

PAGE_W, PAGE_H = letter
LM = RM = 0.95 * inch

ss = getSampleStyleSheet()
def style(name, **kw):
    ss.add(ParagraphStyle(name, parent=ss["Normal"], **kw))

# Body styles
style("H1", fontName="Helvetica-Bold", fontSize=11.5, textColor=NAVY,
      spaceBefore=13, spaceAfter=4, leading=14)
style("H2", fontName="Helvetica-Bold", fontSize=10, textColor=NAVY2,
      spaceBefore=7, spaceAfter=2, leading=12.5)
style("Body", fontName="Helvetica", fontSize=9.4, textColor=INK,
      leading=13.4, alignment=TA_JUSTIFY, spaceAfter=4)
style("PJBullet", fontName="Helvetica", fontSize=9.4, textColor=INK,
      leading=13.4, leftIndent=15, bulletIndent=5, spaceAfter=2)
style("Quote", fontName="Helvetica", fontSize=9.2, textColor=colors.HexColor("#4A4A4A"),
      leading=13, leftIndent=10, rightIndent=10, backColor=colors.HexColor("#FBF7EC"),
      borderColor=GOLD, borderWidth=0, borderPadding=7, spaceBefore=4, spaceAfter=8)
style("Cell", fontName="Helvetica", fontSize=8.3, textColor=INK, leading=10.8)
style("CellH", fontName="Helvetica-Bold", fontSize=8.3, textColor=colors.white, leading=10.8)
# Cover styles
style("CoKicker", fontName="Helvetica", fontSize=9, textColor=GOLD, alignment=TA_CENTER, leading=14)
style("CoMark", fontName="Helvetica-Bold", fontSize=15, textColor=NAVY, alignment=TA_CENTER, leading=20)
style("CoTitle", fontName="Helvetica-Bold", fontSize=22, textColor=NAVY, alignment=TA_CENTER, leading=27)
style("CoMeta", fontName="Helvetica", fontSize=10, textColor=MUTE, alignment=TA_CENTER, leading=16)
style("CoBetween", fontName="Helvetica", fontSize=9, textColor=GOLD, alignment=TA_CENTER, leading=16)
style("CoParty", fontName="Helvetica-Bold", fontSize=14, textColor=NAVY, alignment=TA_CENTER, leading=18)
style("CoRole", fontName="Helvetica", fontSize=9, textColor=MUTE, alignment=TA_CENTER, leading=13)
style("CoAnd", fontName="Helvetica-Oblique", fontSize=10, textColor=MUTE, alignment=TA_CENTER, leading=16)


def sp(s):  # letter-spaced display text
    return "&#160;".join(list(s)).replace("&#160; &#160;", "&#160;&#160;&#160;")


def inline(text):
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    text = re.sub(r"`(.+?)`", r'<font face="Courier" size="8.5">\1</font>', text)
    return text


FIELD_RE = r"\[\[FIELD:([^|]+)\|(\d+)(?:\|([^\]]*))?\]\]"


class FieldLine(Flowable):
    def __init__(self, name, width, height=15, tooltip=""):
        Flowable.__init__(self)
        self.fname = name
        self.fw = float(width)
        self.fh = height
        self.tip = tooltip or name

    def wrap(self, aw, ah):
        return (self.fw, self.fh + 5)

    def draw(self):
        c = self.canv
        c.saveState()
        c.setStrokeColor(MUTE)
        c.setLineWidth(0.6)
        c.line(0, 1, self.fw, 1)
        c.acroForm.textfield(
            name=self.fname, tooltip=self.tip, relative=True,
            x=0, y=2, width=self.fw, height=self.fh,
            borderWidth=0, forceBorder=False,
            fillColor=colors.Color(0.93, 0.95, 0.99),
            fontName="Helvetica", fontSize=9.5, textColor=INK,
        )
        c.restoreState()


def rule(width="100%", color=GOLD, thick=1.0, sb=2, sa=8, align="CENTER"):
    return HRFlowable(width=width, thickness=thick, color=color, spaceBefore=sb,
                      spaceAfter=sa, hAlign=align)


def cover():
    s = [Spacer(1, 1.5 * inch),
         Paragraph(sp("A CHARTER JET ONE COMPANY"), ss["CoKicker"]),
         Spacer(1, 6),
         Paragraph(sp("PRIVATE JET ONE"), ss["CoMark"]),
         Spacer(1, 16),
         rule(width="22%", thick=1.2, sa=16),
         Paragraph(html.escape(TITLE), ss["CoTitle"]),
         rule(width="22%", thick=1.2, sb=14, sa=18),
         Spacer(1, 10),
         Paragraph(f"Agreement No. {AGREEMENT_NO}", ss["CoMeta"]),
         Paragraph(f"Dated {DATED}", ss["CoMeta"]),
         Spacer(1, 40),
         Paragraph(sp("BETWEEN"), ss["CoBetween"]),
         Spacer(1, 8),
         Paragraph(html.escape(CLIENT), ss["CoParty"]),
         Paragraph("Client &#183; Principal", ss["CoRole"]),
         Spacer(1, 8),
         Paragraph("and", ss["CoAnd"]),
         Spacer(1, 8),
         Paragraph(html.escape(DEVELOPER), ss["CoParty"]),
         Paragraph("Independent AI Developer", ss["CoRole"]),
         PageBreak()]
    return s


def make_table(rows):
    header = [Paragraph(inline(c), ss["CellH"]) for c in rows[0]]
    body = [[Paragraph(inline(c), ss["Cell"]) for c in r] for r in rows[1:]]
    data = [header] + body
    ncol = len(rows[0])
    avail = PAGE_W - LM - RM
    t = Table(data, colWidths=[avail / ncol] * ncol, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHTROW]),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HAIR),
        ("LINEBEFORE", (0, 0), (-1, -1), 0.4, HAIR),
        ("LINEAFTER", (0, 0), (-1, -1), 0.4, HAIR),
        ("BOX", (0, 0), (-1, -1), 0.6, NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def parse(md):
    story = []
    lines = md.split("\n")
    seen_title = False
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("|") and i + 1 < len(lines) and set(lines[i + 1].strip()) <= set("|-: "):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = [[c.strip() for c in b.strip("|").split("|")]
                    for bi, b in enumerate(block) if bi != 1]
            if rows:
                story += [Spacer(1, 4), make_table(rows), Spacer(1, 8)]
            continue
        fm = re.fullmatch(FIELD_RE, s)
        if fm:
            story.append(FieldLine(fm.group(1), int(fm.group(2)), tooltip=(fm.group(3) or "")))
            i += 1
            continue
        if not s:
            story.append(Spacer(1, 4))
        elif s.startswith("# "):
            if not seen_title:
                seen_title = True  # title shown on cover; skip in body
            else:
                story.append(Paragraph(inline(s[2:]), ss["H1"]))
        elif s.startswith("## "):
            story.append(Paragraph(inline(s[3:]), ss["H1"]))
            story.append(rule(width="100%", color=HAIR, thick=0.6, sb=1, sa=6, align="LEFT"))
        elif s.startswith("### "):
            story.append(Paragraph(inline(s[4:]), ss["H2"]))
        elif s.startswith("> "):
            story.append(Paragraph(inline(s[2:]), ss["Quote"]))
        elif s.startswith(("- ", "* ")):
            story.append(Paragraph(inline(s[2:]), ss["PJBullet"], bulletText="•"))
        elif set(s) == set("-") and len(s) >= 3:
            story.append(rule(width="100%", color=GOLD, thick=0.8, sb=3, sa=5))
        else:
            story.append(Paragraph(inline(s), ss["Body"]))
        i += 1
    return story


def on_cover(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(GOLD)
    canvas.setLineWidth(1.4)
    canvas.line(LM, PAGE_H - 0.75 * inch, PAGE_W - RM, PAGE_H - 0.75 * inch)
    canvas.setLineWidth(0.6)
    canvas.line(LM, 0.85 * inch, PAGE_W - RM, 0.85 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTE)
    canvas.drawCentredString(PAGE_W / 2, 0.62 * inch, "C O N F I D E N T I A L")
    canvas.restoreState()


def on_body(canvas, doc):
    canvas.saveState()
    y = PAGE_H - 0.6 * inch
    canvas.setFont("Helvetica-Bold", 7.5)
    canvas.setFillColor(NAVY)
    canvas.drawString(LM, y, "PRIVATE JET ONE")
    w = canvas.stringWidth("PRIVATE JET ONE", "Helvetica-Bold", 7.5)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTE)
    canvas.drawString(LM + w, y, "   ·   Development, Integration & Growth-Partnership Agreement")
    canvas.drawRightString(PAGE_W - RM, y, "C O N F I D E N T I A L")
    canvas.setStrokeColor(HAIR)
    canvas.setLineWidth(0.5)
    canvas.line(LM, y - 5, PAGE_W - RM, y - 5)
    # footer
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTE)
    canvas.drawString(LM, 0.55 * inch, f"Agreement No. {AGREEMENT_NO}")
    canvas.drawRightString(PAGE_W - RM, 0.55 * inch, f"Page {doc.page - 1}")
    canvas.setStrokeColor(HAIR)
    canvas.line(LM, 0.7 * inch, PAGE_W - RM, 0.7 * inch)
    canvas.restoreState()


def main():
    with open(SRC, encoding="utf-8") as f:
        md = f.read()
    doc = SimpleDocTemplate(OUT, pagesize=letter, title=TITLE, author="Private Jet One",
                            leftMargin=LM, rightMargin=RM, topMargin=0.95 * inch,
                            bottomMargin=0.9 * inch)
    doc.build(cover() + parse(md), onFirstPage=on_cover, onLaterPages=on_body)
    print("WROTE", OUT)


if __name__ == "__main__":
    main()

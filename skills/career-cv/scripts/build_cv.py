#!/usr/bin/env python3
"""Build an ATS-friendly, single-column CV PDF from a JSON file.

Usage:
    python3 build_cv.py cv_en.json CV_Name_EN.pdf [--max-pages 1]

The JSON format is documented in ../references/cv-json-format.md.
Exit code 2 if the PDF is longer than --max-pages (the PDF is still written).
"""
import argparse
import json
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (HRFlowable, KeepTogether, Paragraph,
                                SimpleDocTemplate, Spacer)

# Fonts that render Vietnamese diacritics and read like Arial/Calibri (ATS-safe).
FONT_CANDIDATES = [
    ("LiberationSans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
     "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
     "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"),
    ("Arial", "/System/Library/Fonts/Supplemental/Arial.ttf",
     "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
     "/System/Library/Fonts/Supplemental/Arial Italic.ttf"),
    ("Arial", "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf",
     "C:/Windows/Fonts/ariali.ttf"),
    ("Carlito", "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf",
     "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf",
     "/usr/share/fonts/truetype/crosextra/Carlito-Italic.ttf"),
    ("DejaVuSans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"),
]

VI_TEST = "ẮẰẲẴẶắằẳẵặỆệỮữỢợẪẫĐđ"

TITLES = {
    "en": {"summary": "SUMMARY", "experience": "WORK EXPERIENCE", "projects": "PROJECTS",
           "skills": "SKILLS", "education": "EDUCATION", "certifications": "CERTIFICATIONS",
           "awards": "AWARDS", "languages": "LANGUAGES", "present": "Present"},
    "vi": {"summary": "TÓM TẮT", "experience": "KINH NGHIỆM LÀM VIỆC", "projects": "DỰ ÁN",
           "skills": "KỸ NĂNG", "education": "HỌC VẤN", "certifications": "CHỨNG CHỈ",
           "awards": "GIẢI THƯỞNG", "languages": "NGOẠI NGỮ", "present": "Hiện tại"},
}


def register_font():
    for name, reg, bold, ital in FONT_CANDIDATES:
        if not (os.path.exists(reg) and os.path.exists(bold)):
            continue
        try:
            f = TTFont(name, reg)
            cmap = f.face.charToGlyph
            if any(ord(ch) not in cmap for ch in VI_TEST):
                continue
            pdfmetrics.registerFont(f)
            pdfmetrics.registerFont(TTFont(name + "-Bold", bold))
            pdfmetrics.registerFont(TTFont(name + "-Italic", ital if os.path.exists(ital) else reg))
            pdfmetrics.registerFontFamily(name, normal=name, bold=name + "-Bold",
                                          italic=name + "-Italic", boldItalic=name + "-Bold")
            return name
        except Exception:
            continue
    sys.exit("No TrueType font with Vietnamese glyphs found. Install Liberation Sans or DejaVu Sans.")


def t(s):
    return escape(str(s or "")).strip()


def build(data, out_path, max_pages):
    font = register_font()
    lang = data.get("lang", "en")
    titles = dict(TITLES.get(lang, TITLES["en"]))
    titles.update({k: v.upper() for k, v in (data.get("section_titles") or {}).items()})
    accent = colors.HexColor(data.get("accent_color", "#1F3864"))
    base = float(data.get("font_size", 10))

    st = {
        "name": ParagraphStyle("name", fontName=font + "-Bold", fontSize=base + 10, leading=base + 13,
                               textColor=accent, alignment=TA_LEFT),
        "headline": ParagraphStyle("headline", fontName=font, fontSize=base + 1.5, leading=base + 4),
        "contact": ParagraphStyle("contact", fontName=font, fontSize=base - 0.5, leading=base + 3),
        "h": ParagraphStyle("h", fontName=font + "-Bold", fontSize=base + 1, leading=base + 3,
                            textColor=accent, spaceBefore=7, spaceAfter=1),
        "role": ParagraphStyle("role", fontName=font + "-Bold", fontSize=base, leading=base + 3, spaceBefore=4),
        "meta": ParagraphStyle("meta", fontName=font + "-Italic", fontSize=base - 0.5, leading=base + 2.5),
        "body": ParagraphStyle("body", fontName=font, fontSize=base, leading=base + 3),
        "bullet": ParagraphStyle("bullet", fontName=font, fontSize=base, leading=base + 2.8,
                                 leftIndent=10, bulletIndent=1, spaceBefore=1),
    }

    story = []

    def section(key):
        story.append(Paragraph(titles[key], st["h"]))
        story.append(HRFlowable(width="100%", thickness=0.6, color=accent, spaceBefore=0, spaceAfter=3))

    def bullets(items):
        return [Paragraph(t(b), st["bullet"], bulletText="•") for b in items or [] if str(b).strip()]

    def dates(item):
        start, end = t(item.get("start")), t(item.get("end"))
        if end.lower() in ("present", "hiện tại", "current", ""):
            end = titles["present"] if start else ""
        return f"{start} – {end}" if start and end else (start or end)

    # Header
    story.append(Paragraph(t(data["name"]), st["name"]))
    if data.get("headline"):
        story.append(Paragraph(t(data["headline"]), st["headline"]))
    c = data.get("contact") or {}
    parts = []
    for key in ("phone", "email", "location", "linkedin", "github", "website"):
        val = str(c.get(key) or "").strip()
        if not val:
            continue
        if key == "email":
            parts.append(f'<link href="mailto:{t(val)}">{t(val)}</link>')
        elif key in ("linkedin", "github", "website"):
            href = val if val.startswith("http") else "https://" + val
            parts.append(f'<link href="{t(href)}">{t(val.replace("https://", "").replace("http://", ""))}</link>')
        else:
            parts.append(t(val))
    if parts:
        story.append(Paragraph(" | ".join(parts), st["contact"]))

    if data.get("summary"):
        section("summary")
        story.append(Paragraph(t(data["summary"]), st["body"]))

    if data.get("experience"):
        section("experience")
        for job in data["experience"]:
            head = t(job.get("title"))
            if job.get("company"):
                head += " | " + t(job["company"])
            meta = " | ".join(x for x in [dates(job), t(job.get("location")), t(job.get("type"))] if x)
            block = [Paragraph(head, st["role"])]
            if meta:
                block.append(Paragraph(meta, st["meta"]))
            if job.get("scope"):
                block.append(Paragraph(t(job["scope"]), st["body"]))
            bl = bullets(job.get("bullets"))
            story.append(KeepTogether(block + bl[:2]))
            story.extend(bl[2:])

    if data.get("projects"):
        section("projects")
        for p in data["projects"]:
            head = t(p.get("name"))
            meta = " | ".join(x for x in [t(p.get("context")), t(p.get("date"))] if x)
            block = [Paragraph(head, st["role"])]
            if meta:
                block.append(Paragraph(meta, st["meta"]))
            if p.get("link"):
                link = str(p["link"])
                href = link if link.startswith("http") else "https://" + link
                block.append(Paragraph(f'<link href="{t(href)}">{t(link)}</link>', st["meta"]))
            bl = bullets(p.get("bullets"))
            story.append(KeepTogether(block + bl[:2]))
            story.extend(bl[2:])

    if data.get("skills"):
        section("skills")
        for g in data["skills"]:
            items = ", ".join(t(i) for i in g.get("items", []) if str(i).strip())
            label = t(g.get("category"))
            story.append(Paragraph(f"<b>{label}:</b> {items}" if label else items, st["body"]))

    if data.get("education"):
        section("education")
        for e in data["education"]:
            head = t(e.get("degree"))
            if e.get("school"):
                head += " | " + t(e["school"])
            story.append(Paragraph(head, st["role"]))
            meta = " | ".join(x for x in [dates(e), t(e.get("details"))] if x)
            if meta:
                story.append(Paragraph(meta, st["meta"]))

    for key in ("certifications", "awards"):
        if data.get(key):
            section(key)
            for x in data[key]:
                line = " | ".join(v for v in [t(x.get("name")), t(x.get("issuer")), t(x.get("date"))] if v)
                story.append(Paragraph(line, st["bullet"], bulletText="•"))

    if data.get("languages"):
        section("languages")
        story.append(Paragraph(", ".join(t(l) for l in data["languages"]), st["body"]))

    doc = SimpleDocTemplate(out_path, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm,
                            topMargin=13 * mm, bottomMargin=13 * mm, title=f"CV - {data['name']}",
                            author=data["name"], subject=data.get("headline", "Curriculum Vitae"),
                            creator="career-advisor/career-cv")
    doc.build(story)
    pages = doc.page
    print(f"OK {out_path} pages={pages} font={font}")
    if max_pages and pages > max_pages:
        print(f"TOO_LONG: {pages} pages > {max_pages}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("json_path")
    ap.add_argument("out_pdf")
    ap.add_argument("--max-pages", type=int, default=0)
    a = ap.parse_args()
    with open(a.json_path, encoding="utf-8") as fh:
        sys.exit(build(json.load(fh), a.out_pdf, a.max_pages))

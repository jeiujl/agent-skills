#!/usr/bin/env python3
"""
AI Ads Strategy PDF Report Generator — AI Ads Claude Code Skills
Generates professional, client-ready PDF ad strategy reports with score gauges,
horizontal bar charts, audience personas, campaign structures, ad copy samples,
and budget/ROI projections.

Requires: reportlab (pip install reportlab)

Usage:
  python3 generate_ads_pdf.py data.json               # From JSON
  python3 generate_ads_pdf.py data.json output.pdf    # From JSON with custom output
  python3 generate_ads_pdf.py --demo                  # Sample with an invented company, marked as a sample

Nothing is filled in for you: a section with no data says "Not yet analyzed".
"""

import sys
import json
import math
import os
import re
import unicodedata
from datetime import datetime
from functools import lru_cache
from xml.sax.saxutils import escape

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.lib.colors import HexColor, white, black
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                     TableStyle, PageBreak)
    from reportlab.graphics.shapes import Drawing, Rect, Circle, String
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
except ImportError:
    print("Error: reportlab is required. Install with: pip install reportlab")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Color palette
# ---------------------------------------------------------------------------
COLORS = {
    "primary": HexColor("#1a1a2e"),       # Deep navy
    "accent": HexColor("#2563eb"),         # Ads blue
    "highlight": HexColor("#f97316"),      # Bright orange
    "success": HexColor("#22c55e"),        # Success green
    "warning": HexColor("#eab308"),        # Warning amber
    "danger": HexColor("#ef4444"),         # Danger red
    "light_bg": HexColor("#f0f4f8"),
    "text": HexColor("#1e293b"),
    "text_light": HexColor("#64748b"),
    "border": HexColor("#cbd5e1"),
    "white": white,
    "black": black,
}


def score_color(score):
    """Return color based on score value."""
    if score >= 80:
        return COLORS["success"]
    elif score >= 60:
        return COLORS["accent"]
    elif score >= 40:
        return COLORS["warning"]
    else:
        return COLORS["danger"]


def score_grade(score):
    """Return letter grade from score."""
    if score >= 95:
        return "A+"
    elif score >= 90:
        return "A"
    elif score >= 85:
        return "A-"
    elif score >= 80:
        return "B+"
    elif score >= 75:
        return "B"
    elif score >= 70:
        return "B-"
    elif score >= 65:
        return "C+"
    elif score >= 60:
        return "C"
    elif score >= 55:
        return "C-"
    elif score >= 50:
        return "D+"
    elif score >= 45:
        return "D"
    elif score >= 40:
        return "D-"
    else:
        return "F"


def draw_score_gauge(score, size=120):
    """Create a circular score gauge drawing."""
    d = Drawing(size + 20, size + 20)

    cx = size / 2 + 10
    cy = size / 2 + 10

    # Background circle
    d.add(Circle(cx, cy, size / 2,
                 fillColor=COLORS["light_bg"], strokeColor=COLORS["border"], strokeWidth=2))

    # Score arc (colored ring)
    color = score_color(score)
    inner_r = size / 2 - 8
    d.add(Circle(cx, cy, inner_r,
                 fillColor=color, strokeColor=None))

    # White center
    d.add(Circle(cx, cy, inner_r - 12,
                 fillColor=COLORS["white"], strokeColor=None))

    # Score text
    label = f"{score:g}"
    d.add(String(cx, cy - 4, label,
                 fontSize=min(28, 28 * 72 / pdfmetrics.stringWidth(label, "Helvetica-Bold", 28)),
                 fillColor=COLORS["primary"],
                 textAnchor="middle", fontName="Helvetica-Bold"))

    # "/ 100" label
    d.add(String(cx, cy - 20, "/ 100",
                 fontSize=9, fillColor=COLORS["text_light"],
                 textAnchor="middle", fontName="Helvetica"))

    return d


def create_bar_chart(categories, scores, width=470, height=180):
    """Create horizontal bar charts for category scores."""
    d = Drawing(width, height)

    bar_height = 20
    gap = 10
    max_bar_width = width - 190
    start_y = height - 25
    label_x = 5
    bar_x = 165

    for i, (cat, score) in enumerate(zip(categories, scores)):
        y = start_y - i * (bar_height + gap)

        # Category label: a long name gets smaller letters, then "..." (the table has it in full)
        label, size = " ".join(cat.split()), 9
        while runs_width(font_runs(label), size) > bar_x - label_x - 5:
            if size > 7:
                size -= 0.5
            else:
                label = label.rstrip(".")[:-1].rstrip() + "..."
        x = label_x
        for font, piece in font_runs(label):
            d.add(String(x, y + 5, piece,
                         fontSize=size, fillColor=COLORS["text"],
                         textAnchor="start", fontName=font))
            x += pdfmetrics.stringWidth(piece, font, size)

        # Background bar
        d.add(Rect(bar_x, y, max_bar_width, bar_height,
                   fillColor=COLORS["light_bg"], strokeColor=None, rx=3))

        # Score bar
        bar_width = max((score / 100) * max_bar_width, 2)
        color = score_color(score)
        d.add(Rect(bar_x, y, bar_width, bar_height,
                   fillColor=color, strokeColor=None, rx=3))

        # Score label
        d.add(String(bar_x + max_bar_width + 10, y + 5, f"{score:g}/100",
                     fontSize=10, fillColor=COLORS["text"],
                     textAnchor="start", fontName="Helvetica-Bold"))

    return d


# ---------------------------------------------------------------------------
# Custom styles
# ---------------------------------------------------------------------------
def get_styles():
    """Create custom paragraph styles."""
    styles = getSampleStyleSheet()

    custom = {
        "title": ParagraphStyle(
            "AdsTitle", parent=styles["Title"],
            fontSize=32, textColor=COLORS["primary"],
            spaceAfter=4, fontName="Helvetica-Bold",
            leading=38
        ),
        "subtitle": ParagraphStyle(
            "AdsSubtitle", parent=styles["Normal"],
            fontSize=14, textColor=COLORS["text_light"],
            spaceAfter=6, fontName="Helvetica"
        ),
        "heading": ParagraphStyle(
            "AdsHeading", parent=styles["Heading1"],
            fontSize=20, textColor=COLORS["primary"],
            spaceBefore=16, spaceAfter=10,
            fontName="Helvetica-Bold"
        ),
        "subheading": ParagraphStyle(
            "AdsSubheading", parent=styles["Heading2"],
            fontSize=14, textColor=COLORS["accent"],
            spaceBefore=12, spaceAfter=6,
            fontName="Helvetica-Bold"
        ),
        "body": ParagraphStyle(
            "AdsBody", parent=styles["Normal"],
            fontSize=10, textColor=COLORS["text"],
            spaceAfter=6, fontName="Helvetica", leading=14
        ),
        "body_small": ParagraphStyle(
            "AdsBodySmall", parent=styles["Normal"],
            fontSize=8, textColor=COLORS["text"],
            spaceAfter=4, fontName="Helvetica", leading=11
        ),
        "cell": ParagraphStyle(
            "AdsCell", parent=styles["Normal"],
            fontSize=9, fontName="Helvetica", leading=12
        ),
        "cell_center": ParagraphStyle(
            "AdsCellCenter", parent=styles["Normal"],
            fontSize=9, fontName="Helvetica", leading=12,
            alignment=1
        ),
        "footer": ParagraphStyle(
            "AdsFooter", parent=styles["Normal"],
            fontSize=8, textColor=COLORS["text_light"],
            fontName="Helvetica"
        ),
        "grade_large": ParagraphStyle(
            "AdsGrade", parent=styles["Title"],
            fontSize=18, textColor=COLORS["primary"],
            spaceAfter=6, fontName="Helvetica-Bold",
            alignment=1
        ),
    }
    return custom


# ---------------------------------------------------------------------------
# Fonts for characters Helvetica doesn't have (Cyrillic, Japanese, emoji, some Polish letters)
# ---------------------------------------------------------------------------
FONT_FOLDERS = (os.path.join(os.environ.get("WINDIR") or r"C:\Windows", "Fonts"),
                "~/AppData/Local/Microsoft/Windows/Fonts",
                "/System/Library/Fonts", "/Library/Fonts", "~/Library/Fonts",
                "/usr/share/fonts", "/usr/local/share/fonts", "~/.local/share/fonts", "~/.fonts")
# Tried in this order: letters that look like Helvetica first, then Asian fonts, then symbols and emoji
FONT_FILES = ("arial.ttf", "liberationsans-regular.ttf", "dejavusans.ttf", "segoeui.ttf",
              "arial unicode.ttf", "notosans-regular.ttf", "freesans.ttf",
              "msyh.ttc", "msyh.ttf", "simsun.ttc", "wqy-microhei.ttc", "wqy-zenhei.ttc",
              "droidsansfallbackfull.ttf", "msgothic.ttc", "ipagp.ttf", "malgun.ttf", "applegothic.ttf",
              "seguisym.ttf", "notoemoji-regular.ttf", "symbola.ttf", "seguiemj.ttf")
NOT_SHOWN = set()       # Characters no font here has: a box in the PDF
CHECK_BY_EYE = set()    # Characters of scripts reportlab can't lay out: Arabic, Hebrew, Hindi, Thai ...


@lru_cache(maxsize=None)
def font_paths():
    """Where the font files on this computer are, by file name."""
    paths = {}
    for folder in FONT_FOLDERS:
        for path, _, names in os.walk(os.path.expanduser(folder)):
            for name in names:
                paths.setdefault(name.lower(), os.path.join(path, name))
    return paths


@lru_cache(maxsize=None)
def load_font(name):
    """The font, or None when it isn't on this computer or reportlab can't use it."""
    if name not in font_paths():
        return None
    try:
        font = TTFont("Ads-" + name, font_paths()[name])
        pdfmetrics.registerFont(font)
        return font
    except Exception:
        return None


@lru_cache(maxsize=None)
def font_for(char):
    """Name of a font that has the character: Helvetica if it can, None if no font here does."""
    def built_in(font):
        try:
            return bool(char.encode(font.encName))
        except UnicodeEncodeError:
            return False

    helvetica = pdfmetrics.getFont("Helvetica")
    if built_in(helvetica):
        return "Helvetica"
    for name in FONT_FILES:
        font = load_font(name)
        if font and ord(char) in font.face.charToGlyph:
            return font.fontName
    # reportlab itself takes a few signs and Greek letters from the PDF fonts Symbol and ZapfDingbats
    return "Helvetica" if any(map(built_in, helvetica.substitutionFonts)) else None


def font_runs(value):
    """The text in pieces of one font each: [[font name, piece], ...]."""
    runs = []
    for char in unicodedata.normalize("NFC", value):
        kind = unicodedata.category(char)
        if ord(char) > 255 and (kind == "Cf" or "\ufe00" <= char <= "\ufe0f"):
            continue    # Invisible (it joins emoji, for example)
        if kind in ("Cc", "Zl", "Zp") and char != "\n":
            char = " "  # Tabs and other control characters
        if re.match("[\u0590-\u109f\u1780-\u17ff\ufb1d-\ufdff\ufe70-\ufefc]", char):
            CHECK_BY_EYE.add(char)
        font = "Helvetica" if char == "\n" else font_for(char)
        if font is None:
            font = "Helvetica"
            if kind == "Zs":
                char = " "
            else:
                NOT_SHOWN.add(char)
        if runs and runs[-1][0] == font:
            runs[-1][1] += char
        else:
            runs.append([font, char])
    return runs


def runs_width(runs, size):
    return sum(pdfmetrics.stringWidth(piece, font, size) for font, piece in runs)


# ---------------------------------------------------------------------------
# Table style helper
# ---------------------------------------------------------------------------
class RowTable(Table):
    """A row that doesn't fit goes to the next page whole. Only a row taller than a page is split."""
    def split(self, availWidth, availHeight):
        page = letter[1] - 112      # Minus the margins and the frame's padding
        self._calc(availWidth, availHeight)
        self.splitInRow = int(sum(self._rowHeights[:2]) > page and availHeight > page - 50)
        if self.splitInRow:
            for style in self._cellStyles[1]:
                style.valign = "TOP"    # reportlab can lose lines when it splits a centred cell
        return Table.split(self, availWidth, availHeight)


def standard_table_style(extra=None):
    """Return a standard table style with optional extras."""
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), COLORS["primary"]),
        ("TEXTCOLOR", (0, 0), (-1, 0), COLORS["white"]),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.5, COLORS["border"]),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [COLORS["white"], COLORS["light_bg"]]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]
    if extra:
        cmds.extend(extra)
    return TableStyle(cmds)


# ---------------------------------------------------------------------------
# Report generator
# ---------------------------------------------------------------------------
# The JSON layout: every key is optional, anything else is a mistake worth reporting
FIELDS = ("company_name", "url", "date", "overall_score", "executive_summary", "categories",
          "personas", "targeting_recommendations", "funnel_stages", "ad_samples",
          "budget_allocation", "projections", "action_plan")
ROW_FIELDS = {
    "personas": ("name", "demographics", "platforms", "targeting"),
    "funnel_stages": ("stage", "objective", "budget_pct", "platforms", "ad_types", "kpis"),
    "ad_samples": ("platform", "headline", "primary_text", "cta"),
    "budget_allocation": ("platform", "allocation", "monthly"),
}
PROJECTION_FIELDS = ("total_budget", "impressions", "clicks", "ctr", "conversions", "cpa", "roas",
                     "revenue_estimate")
EMPTY = (None, "", [], {})
NOT_ANALYZED = "Not yet analyzed."


def text(value):
    """Plain text from a string, number or list."""
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        return ", ".join(text(v) for v in value)
    return str(value)


def para(value, style):
    """Paragraph from data. Escaped, so "<" and "&" print as they are."""
    markup = "".join(escape(piece) if font == "Helvetica" else f'<font name="{font}">{escape(piece)}</font>'
                     for font, piece in font_runs(text(value)))
    return Paragraph(markup.replace("\n", "<br/>"), style)


def para_fit(value, style, width):
    """para() for a narrow column with numbers: smaller letters, so that no number is cut in two."""
    widest = max([pdfmetrics.stringWidth(word, style.fontName, style.fontSize) for word in text(value).split()] or [0])
    if widest > width:
        style = ParagraphStyle(style.name, parent=style, fontSize=max(4, 0.99 * style.fontSize * width / widest))
    return para(value, style)


def as_score(value, where):
    """A score as a number, or None when it wasn't given. Stops when it isn't a score."""
    if isinstance(value, dict):
        value = value.get("score")
    if value in (None, ""):
        return None
    number = value
    if isinstance(value, str):      # "72", "72/100" and "72%" are fine too
        match = re.match(r"\s*(\d+(\.\d+)?)\s*(/\s*100|%)?\s*$", value)
        number = float(match.group(1)) if match else None
    if isinstance(number, bool) or not isinstance(number, (int, float)) or not 0 <= number <= 100:
        sys.exit(f"{where}: the score must be a number from 0 to 100, not {shown(value)}. "
                 "Fix it, or leave the key out if there is no score.")
    return number


def missing_sections(data):
    missing = [f for f in FIELDS[3:] if data.get(f) in EMPTY]
    categories = data.get("categories") or {}
    return missing + [f'the score of "{c}"' for c in categories if as_score(categories[c], c) is None]


def shown(value):
    """A wrong value, short enough for an error message."""
    found = json.dumps(value, ensure_ascii=False)
    return found if len(found) <= 60 else found[:60] + "..."


def check_text(value, where):
    for item in value if isinstance(value, list) else [value]:
        if isinstance(item, (dict, list, bool)) or isinstance(item, float) and not math.isfinite(item):
            sys.exit(f"{where}: must be text, a number or a list of texts, not {shown(item)}.")


def check_object(value, fields, where):
    if not isinstance(value, dict):
        sys.exit(f"{where}: must be an object {{ ... }} with the keys {', '.join(fields)}, not {shown(value)}.")
    unknown = sorted(set(value) - set(fields))
    if unknown:
        sys.exit(f"{where}: these keys aren't part of the report, so their data would be lost: {', '.join(unknown)}."
                 f"\nUse only: {', '.join(fields)}")
    for field in value:
        check_text(value[field], f"{where}, {field}")


def check_data(data):
    """Stop at the first thing the report would print wrong or leave out, and say where it is."""
    for field in FIELDS[:3] + ("executive_summary",):
        check_text(data.get(field), field)

    as_score(data.get("overall_score"), "overall_score")
    if isinstance(data.get("overall_score"), dict):
        check_object(data["overall_score"], ("score",), "overall_score")

    categories = data.get("categories")
    if categories not in EMPTY:
        if not isinstance(categories, dict):
            sys.exit('categories: must be an object like {"Audience Clarity": {"score": 72, "weight": "25%"}}, '
                     f"not {shown(categories)}.")
        for name, category in categories.items():
            as_score(category, f'categories, "{name}"')
            if isinstance(category, dict):
                check_object(category, ("score", "weight"), f'categories, "{name}"')

    for section, fields in ROW_FIELDS.items():
        rows = data.get(section)
        if rows in EMPTY:
            continue
        if not isinstance(rows, list):
            sys.exit(f"{section}: must be a list [ ... ] of objects with the keys {', '.join(fields)}, not {shown(rows)}.")
        for i, row in enumerate(rows, 1):
            check_object(row, fields, f"{section}, item {i}")

    recs = data.get("targeting_recommendations")
    if recs not in EMPTY:
        if not isinstance(recs, list):
            sys.exit(f"targeting_recommendations: must be a list of texts, not {shown(recs)}.")
        for i, rec in enumerate(recs, 1):
            check_text(rec, f"targeting_recommendations, item {i}")

    if data.get("projections") not in EMPTY:
        check_object(data["projections"], PROJECTION_FIELDS, "projections")

    plan = data.get("action_plan")
    if plan not in EMPTY:
        if not isinstance(plan, dict):
            sys.exit(f'action_plan: must be an object like {{"Week 1": ["first action", "second action"]}}, not {shown(plan)}.')
        for period, steps in plan.items():
            for i, step in enumerate(steps if isinstance(steps, list) else [steps], 1):
                check_text(step, f'action_plan, "{period}", item {i}')


def generate_report(data, output_path, sample=False):
    """Generate a professional ads strategy PDF report."""
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    S = get_styles()
    elements = []

    company = data.get("company_name") or data.get("url") or "Company name not given"
    date_str = data.get("date") or datetime.now().strftime("%B %d, %Y")
    overall_score = as_score(data.get("overall_score"), "overall_score")

    # =====================================================================
    # PAGE 1 — COVER
    # =====================================================================
    elements.append(Spacer(1, 1.2 * inch))
    elements.append(Paragraph("AI Ads Strategy Report", S["title"]))
    elements.append(Spacer(1, 40))
    elements.append(para(company, ParagraphStyle(
        "CompanyName", parent=S["subtitle"], fontSize=18, leading=22,
        textColor=COLORS["accent"], spaceAfter=4
    )))
    elements.append(Spacer(1, 12))
    elements.append(para(f"Generated: {text(date_str)}", S["subtitle"]))
    if sample:
        elements.append(Paragraph("SAMPLE. The company and every number in this report are invented.", S["subtitle"]))
    elements.append(Spacer(1, 50))

    # Score gauge
    if overall_score is None:
        elements.append(Paragraph(f"Ad Readiness Score: {NOT_ANALYZED}", S["body"]))
    else:
        elements.append(draw_score_gauge(overall_score, size=120))
        elements.append(Spacer(1, 40))
        color = score_color(overall_score)
        elements.append(Paragraph(
            f'Ad Readiness Score: <font color="{color.hexval()}">{overall_score:g}/100</font> '
            f'(Grade: <font color="{color.hexval()}">{score_grade(overall_score)}</font>)',
            S["grade_large"]
        ))

    elements.append(Spacer(1, 30))

    # Executive summary
    elements.append(para(data.get("executive_summary") or f"Executive summary: {NOT_ANALYZED}", S["body"]))

    elements.append(PageBreak())

    # =====================================================================
    # PAGE 2 — SCORE DASHBOARD
    # =====================================================================
    elements.append(Paragraph("Score Dashboard", S["heading"]))
    elements.append(Spacer(1, 6))

    categories = data.get("categories") or {}
    cat_names = [c for c in categories if as_score(categories[c], c) is not None]
    cat_scores = [as_score(categories[c], c) for c in cat_names]
    not_scored = [c for c in categories if c not in cat_names]

    if cat_names:
        # Bar chart: 20 bars fill a page, so more go on the next one
        for i in range(0, len(cat_names), 20):
            names = cat_names[i:i + 20]
            elements.append(create_bar_chart(names, cat_scores[i:i + 20],
                                             height=max(0 if i else 180, 30 * len(names) + 5)))
        elements.append(Spacer(1, 16))

        # Score breakdown table
        score_data = [["Category", "Score", "Weight", "Status"]]
        for name, score in zip(cat_names, cat_scores):
            weight = (text(categories[name].get("weight")) if isinstance(categories[name], dict) else "") or "--"
            if score >= 75:
                status = "Strong"
            elif score >= 50:
                status = "Needs Work"
            else:
                status = "Critical"
            score_data.append([para(name, S["cell"]), f"{score:g}/100", para_fit(weight, S["cell_center"], 48), status])

        score_table = RowTable(score_data, colWidths=[160, 80, 60, 100], repeatRows=1)
        score_style_extra = [("ALIGN", (1, 0), (-1, -1), "CENTER")]
        # Color-code status column
        for i, score in enumerate(cat_scores, 1):
            color = score_color(score)
            score_style_extra.append(("TEXTCOLOR", (3, i), (3, i), color))
            score_style_extra.append(("FONTNAME", (3, i), (3, i), "Helvetica-Bold"))
        score_table.setStyle(standard_table_style(score_style_extra))
        elements.append(score_table)
    if not_scored or not cat_names:
        elements.append(para((", ".join(not_scored) + ": " if not_scored else "") + NOT_ANALYZED, S["body"]))

    elements.append(PageBreak())

    # =====================================================================
    # PAGE 3 — AUDIENCE PERSONAS
    # =====================================================================
    elements.append(Paragraph("Audience Personas", S["heading"]))
    elements.append(Spacer(1, 6))

    personas = data.get("personas") or []
    persona_data = [["Persona", "Demographics", "Platforms", "Targeting Parameters"]]
    for p in personas:
        persona_data.append([
            para(p.get("name"), S["body_small"]),
            para(p.get("demographics"), S["body_small"]),
            para(p.get("platforms"), S["body_small"]),
            para(p.get("targeting"), S["body_small"]),
        ])

    persona_table = RowTable(persona_data, colWidths=[90, 120, 100, 160], repeatRows=1)
    persona_table.setStyle(standard_table_style([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    elements.append(persona_table if personas else Paragraph(NOT_ANALYZED, S["body"]))

    # Targeting recommendations
    elements.append(Spacer(1, 14))
    elements.append(Paragraph("Targeting Recommendations", S["subheading"]))
    recs = data.get("targeting_recommendations") or []
    for i, rec in enumerate(recs, 1):
        elements.append(para(f"{i}. {text(rec)}", S["body"]))
    if not recs:
        elements.append(Paragraph(NOT_ANALYZED, S["body"]))

    elements.append(PageBreak())

    # =====================================================================
    # PAGE 4 — CAMPAIGN STRUCTURE (Funnel Stages)
    # =====================================================================
    elements.append(Paragraph("Campaign Structure", S["heading"]))
    elements.append(Spacer(1, 6))

    funnel_stages = data.get("funnel_stages") or []
    budget_style = ParagraphStyle("AdsFunnelBudget", parent=S["body_small"], textColor=black, alignment=1)
    funnel_data = [["Funnel Stage", "Objective", "Budget", "Platforms", "Ad Types", "KPIs"]]
    for stage in funnel_stages:
        funnel_data.append([
            para(stage.get("stage"), S["body_small"]),
            para(stage.get("objective"), S["body_small"]),
            para_fit(stage.get("budget_pct"), budget_style, 38),
            para(stage.get("platforms"), S["body_small"]),
            para(stage.get("ad_types"), S["body_small"]),
            para(stage.get("kpis"), S["body_small"]),
        ])

    funnel_table = RowTable(funnel_data, colWidths=[80, 90, 50, 80, 90, 80], repeatRows=1)
    funnel_table.setStyle(standard_table_style([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (2, 0), (2, -1), "CENTER"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
    ]))
    elements.append(funnel_table if funnel_stages else Paragraph(NOT_ANALYZED, S["body"]))

    elements.append(PageBreak())

    # =====================================================================
    # PAGE 5 — AD COPY SAMPLES
    # =====================================================================
    elements.append(Paragraph("Ad Copy Samples", S["heading"]))
    elements.append(Spacer(1, 6))

    ad_samples = data.get("ad_samples") or []
    ad_data = [["Platform", "Headline", "Primary Text", "CTA"]]
    for ad in ad_samples:
        ad_data.append([
            para(ad.get("platform"), S["body_small"]),
            para(ad.get("headline"), S["body_small"]),
            para(ad.get("primary_text"), S["body_small"]),
            para(ad.get("cta"), S["body_small"]),
        ])

    ad_table = RowTable(ad_data, colWidths=[80, 100, 200, 70], repeatRows=1)
    ad_table.setStyle(standard_table_style([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    elements.append(ad_table if ad_samples else Paragraph(NOT_ANALYZED, S["body"]))

    elements.append(PageBreak())

    # =====================================================================
    # PAGE 6 — BUDGET & ROI PROJECTIONS
    # =====================================================================
    elements.append(Paragraph("Budget & ROI Projections", S["heading"]))
    elements.append(Spacer(1, 6))

    # Budget allocation table (pie chart data as table)
    elements.append(Paragraph("Budget Allocation by Platform", S["subheading"]))

    budget_alloc = data.get("budget_allocation") or []
    alloc_data = [["Platform", "Allocation", "Monthly Budget"]]
    for item in budget_alloc:
        alloc_data.append([
            para(item.get("platform"), S["cell"]),
            para_fit(item.get("allocation"), S["cell_center"], 88),
            para_fit(item.get("monthly"), S["cell_center"], 108),
        ])

    alloc_table = RowTable(alloc_data, colWidths=[220, 100, 120], repeatRows=1)
    alloc_table.setStyle(standard_table_style([
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ]))
    elements.append(alloc_table if budget_alloc else Paragraph(NOT_ANALYZED, S["body"]))

    elements.append(Spacer(1, 20))

    # Projected metrics
    elements.append(Paragraph("Projected Monthly Metrics", S["subheading"]))

    projections = data.get("projections") or {}

    proj_data = [["Metric", "Projected Range"]]
    metric_labels = {
        "total_budget": "Total Monthly Budget",
        "impressions": "Impressions",
        "clicks": "Clicks",
        "ctr": "Click-Through Rate (CTR)",
        "conversions": "Conversions",
        "cpa": "Cost Per Acquisition (CPA)",
        "roas": "Return on Ad Spend (ROAS)",
        "revenue_estimate": "Estimated Revenue",
    }
    # Highlight the ROAS and revenue rows
    highlight = ParagraphStyle("AdsHighlight", parent=S["cell_center"],
                               textColor=COLORS["success"], fontName="Helvetica-Bold")
    for key, label in metric_labels.items():
        style = highlight if key in ("roas", "revenue_estimate") else S["cell_center"]
        proj_data.append([label, para_fit(text(projections.get(key)) or "--", style, 188)])

    proj_table = RowTable(proj_data, colWidths=[240, 200], repeatRows=1)
    proj_table.setStyle(standard_table_style([("ALIGN", (1, 0), (1, -1), "CENTER")]))
    if projections:
        elements.append(proj_table)
        elements.append(Spacer(1, 8))
        elements.append(Paragraph("These are estimates, not guarantees.", S["body"]))
    else:
        elements.append(Paragraph(NOT_ANALYZED, S["body"]))

    elements.append(PageBreak())

    # =====================================================================
    # PAGE 7 — ACTION PLAN
    # =====================================================================
    elements.append(Paragraph("90-Day Action Plan", S["heading"]))
    elements.append(Spacer(1, 6))
    plan = data.get("action_plan") or {}
    for period, steps in plan.items():
        elements.append(para(period, S["subheading"]))
        for step in steps if isinstance(steps, list) else [steps]:
            elements.append(para(f"- {text(step)}", S["body"]))
    if not plan:
        elements.append(Paragraph(NOT_ANALYZED, S["body"]))

    elements.append(Spacer(1, 24))

    # Footer
    elements.append(Paragraph(
        ("SAMPLE with invented data. " if sample else "") + "Generated by AI Ads Strategist for Claude Code",
        S["footer"]
    ))

    # Build PDF
    doc.build(elements)
    return output_path


# ---------------------------------------------------------------------------
# Demo data
# ---------------------------------------------------------------------------
def get_demo_data():
    """Return sample data for demo mode."""
    return {
        "company_name": "Acme Growth Co.",
        "url": "https://acmegrowth.com",
        "date": datetime.now().strftime("%B %d, %Y"),
        "overall_score": 67,
        "executive_summary": (
            "Acme Growth Co. has a solid product offering but is underperforming across "
            "key advertising dimensions. Audience targeting lacks precision, creative assets "
            "need stronger hooks, and the funnel architecture has gaps between consideration "
            "and conversion stages. This report outlines a complete ad strategy with platform-specific "
            "recommendations, budget allocation, and projected ROI."
        ),
        "categories": {
            "Audience Clarity": {"score": 72, "weight": "25%"},
            "Creative Quality": {"score": 65, "weight": "20%"},
            "Funnel Architecture": {"score": 58, "weight": "20%"},
            "Competitive Position": {"score": 70, "weight": "15%"},
            "Budget Efficiency": {"score": 62, "weight": "20%"},
        },
        "personas": [
            {
                "name": "Startup Sarah",
                "demographics": "28-35, Female, Urban, $75K-$120K income",
                "platforms": "Instagram, LinkedIn, YouTube",
                "targeting": "Interest: SaaS, Startup, Entrepreneurship. Lookalike: Website visitors"
            },
            {
                "name": "Enterprise Eric",
                "demographics": "40-55, Male, Suburban, $150K+ income",
                "platforms": "LinkedIn, Google Search, YouTube",
                "targeting": "Job Title: VP/Director/C-Suite. Industry: Technology, Finance"
            },
            {
                "name": "Freelancer Fiona",
                "demographics": "25-38, Any gender, Urban/Remote, $45K-$80K income",
                "platforms": "Instagram, TikTok, Facebook Groups",
                "targeting": "Interest: Freelancing, Side Hustle, Productivity tools"
            },
        ],
        "targeting_recommendations": [
            "Start with Lookalike audiences based on existing customers or email lists",
            "Layer interest-based targeting with demographic filters for precision",
            "Use retargeting pools segmented by funnel stage (visited vs. engaged vs. converted)",
            "Test broad vs. narrow audiences — let platform algorithms optimize delivery",
        ],
        "funnel_stages": [
            {
                "stage": "TOFU (Awareness)",
                "objective": "Brand awareness, reach, video views",
                "budget_pct": "35%",
                "platforms": "Meta, YouTube, TikTok",
                "ad_types": "Video ads, carousel, story ads",
                "kpis": "CPM, VTR, Reach"
            },
            {
                "stage": "MOFU (Consideration)",
                "objective": "Traffic, engagement, lead generation",
                "budget_pct": "25%",
                "platforms": "Meta, Google, LinkedIn",
                "ad_types": "Lead forms, content ads, webinar promos",
                "kpis": "CPC, CTR, CPL"
            },
            {
                "stage": "BOFU (Conversion)",
                "objective": "Conversions, sales, sign-ups",
                "budget_pct": "25%",
                "platforms": "Google Search, Meta, LinkedIn",
                "ad_types": "Search ads, dynamic product, testimonial",
                "kpis": "CPA, ROAS, Conv Rate"
            },
            {
                "stage": "Retargeting",
                "objective": "Re-engage, upsell, reduce churn",
                "budget_pct": "15%",
                "platforms": "Meta, Google Display, YouTube",
                "ad_types": "Dynamic retargeting, abandoned cart, win-back",
                "kpis": "ROAS, Frequency, CPA"
            },
        ],
        "ad_samples": [
            {
                "platform": "Meta (Facebook)",
                "headline": "Stop Wasting Ad Spend",
                "primary_text": "87% of small businesses lose money on ads because they skip strategy. Get a free AI-powered ad audit and find out where your budget is leaking.",
                "cta": "Get Free Audit"
            },
            {
                "platform": "Google Search",
                "headline": "AI Ad Strategy Tool | Free Audit",
                "primary_text": "See exactly where your ad budget is going wrong. AI-powered analysis across 5 dimensions. Results in 60 seconds.",
                "cta": "Start Free Audit"
            },
            {
                "platform": "LinkedIn",
                "headline": "Your Competitors Are Outspending You",
                "primary_text": "We analyzed 1,000+ ad accounts. The top performers all share 5 traits. Find out if your campaigns measure up.",
                "cta": "Get Your Score"
            },
            {
                "platform": "Instagram Story",
                "headline": "Is Your Ad Budget Working?",
                "primary_text": "Swipe up to get your free Ad Readiness Score. AI analyzes your audience, creative, funnel, and budget in under 60 seconds.",
                "cta": "Swipe Up"
            },
            {
                "platform": "YouTube Pre-Roll",
                "headline": "The #1 Reason Ads Fail",
                "primary_text": "It's not your budget. It's not your creative. It's your targeting. Watch how AI fixes ad targeting in 60 seconds.",
                "cta": "Learn More"
            },
            {
                "platform": "TikTok",
                "headline": "POV: Your ads finally work",
                "primary_text": "I ran this AI tool on my ad account and it found $2,300/mo in wasted spend. Here's exactly what it flagged.",
                "cta": "Try It Free"
            },
        ],
        "budget_allocation": [
            {"platform": "Meta (Facebook/Instagram)", "allocation": "35%", "monthly": "$1,750"},
            {"platform": "Google Ads (Search + Display)", "allocation": "30%", "monthly": "$1,500"},
            {"platform": "YouTube Ads", "allocation": "15%", "monthly": "$750"},
            {"platform": "LinkedIn Ads", "allocation": "10%", "monthly": "$500"},
            {"platform": "TikTok Ads", "allocation": "5%", "monthly": "$250"},
            {"platform": "Pinterest Ads", "allocation": "5%", "monthly": "$250"},
        ],
        "projections": {
            "total_budget": "$5,000/mo",
            "impressions": "250,000 - 400,000",
            "clicks": "3,500 - 6,000",
            "ctr": "1.4% - 1.8%",
            "conversions": "85 - 150",
            "cpa": "$33 - $59",
            "roas": "3.2x - 5.8x",
            "revenue_estimate": "$16,000 - $29,000",
        },
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def no_repeats(pairs):
    """JSON keeps only the last of two equal keys, so the first one's data would be lost."""
    keys = [key for key, _ in pairs]
    for key in keys:
        if keys.count(key) > 1:
            sys.exit(f'The key "{key}" is in the same object twice, so the data of the first one would be lost. '
                     "Put it in once.")
    return dict(pairs)


def write_report(data, output_file, sample=False):
    try:
        generate_report(data, output_file, sample=sample)
    except OSError as e:
        sys.exit(f"Can't write {output_file}: {e}")


def main():
    if hasattr(sys.stdout, "reconfigure"):      # Windows pipes can't take every character otherwise
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = sys.argv[1:]
    if args[:1] == ["--demo"]:
        output = args[1] if len(args) > 1 else "ADS-STRATEGY-REPORT-sample.pdf"
        write_report(get_demo_data(), output, sample=True)
        print(f"Sample report generated: {output} (invented company and numbers; never send it to a client)")
        return
    if not args or args[0].startswith("-"):
        sys.exit("Usage: generate_ads_pdf.py data.json [output.pdf]\n"
                 "       generate_ads_pdf.py --demo [output.pdf]   a sample with invented data")

    input_file = args[0]
    output_file = args[1] if len(args) > 1 else "ADS-STRATEGY-REPORT.pdf"

    try:
        with open(input_file, "r", encoding="utf-8-sig") as f:
            data = json.load(f, object_pairs_hook=no_repeats)
    except (OSError, ValueError) as e:
        sys.exit(f"Can't read {input_file}: {e}")
    if not isinstance(data, dict):
        sys.exit("The JSON file must hold one object: { ... }")
    unknown = sorted(set(data) - set(FIELDS))
    if unknown:
        sys.exit("These keys aren't part of the report, so their data would be lost: " + ", ".join(unknown)
                 + "\nUse only: " + ", ".join(FIELDS))
    check_data(data)

    write_report(data, output_file)
    print(f"Report generated: {output_file}")
    empty = missing_sections(data)
    if empty:
        print("Marked 'Not yet analyzed' because the JSON has no data for: " + ", ".join(empty))
    if NOT_SHOWN:
        print("Warning: no usable font on this computer has these characters, so the PDF shows a box in their place: "
              + ", ".join(f"{c} (U+{ord(c):04X})" for c in sorted(NOT_SHOWN)) + ". Replace them in the data file.")
    if CHECK_BY_EYE:
        print("Warning: this tool can't lay out right-to-left, Indian or Thai writing properly. "
              "The PDF may show it in the wrong order or badly joined, so have someone who reads it check: "
              + ", ".join(sorted(CHECK_BY_EYE)))


if __name__ == "__main__":
    main()

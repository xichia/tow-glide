#!/usr/bin/env python3
"""Build the Tow-Glide consumer-glider investment proposal PDF."""

from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    BaseDocTemplate,
    CondPageBreak,
    Flowable,
    Frame,
    KeepTogether,
    ListFlowable,
    ListItem,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "tow-glide-foam-glider-investment-proposal.pdf"
FONT_DIR = Path("/tmp/towglide-fonts")

NAVY = colors.HexColor("#0B1C28")
NAVY_MID = colors.HexColor("#163044")
HORIZON = colors.HexColor("#2A6A80")
BRASS = colors.HexColor("#C4A265")
BRASS_DIM = colors.HexColor("#A8884E")
CREAM = colors.HexColor("#F4F0E6")
PAPER = colors.HexColor("#FBF8F1")
FOG = colors.HexColor("#E7E1D4")
INK = colors.HexColor("#1A242B")
MUTED = colors.HexColor("#5C6B73")
RULE = colors.HexColor("#D4CCBA")
WHITE = colors.white
SOFT_TEAL = colors.HexColor("#E6EEF0")

PAGE_W, PAGE_H = A4
MARGIN_L = 18 * mm
MARGIN_R = 18 * mm
MARGIN_T = 22 * mm
MARGIN_B = 16 * mm
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R


def register_fonts() -> None:
    mapping = {
        "AN": "AvenirNext-Regular.ttf",
        "AN-Med": "AvenirNext-Medium.ttf",
        "AN-Demi": "AvenirNext-DemiBold.ttf",
        "AN-Bold": "AvenirNext-Bold.ttf",
        "AN-It": "AvenirNext-Italic.ttf",
    }
    for name, filename in mapping.items():
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))


def styles() -> dict[str, ParagraphStyle]:
    return {
        "kicker": ParagraphStyle(
            "kicker",
            fontName="AN-Med",
            fontSize=8,
            leading=11,
            textColor=BRASS_DIM,
            tracking=1.4,
            spaceAfter=4,
        ),
        "h1": ParagraphStyle(
            "h1",
            fontName="AN-Demi",
            fontSize=20,
            leading=25,
            textColor=NAVY,
            spaceBefore=0,
            spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "h2",
            fontName="AN-Demi",
            fontSize=12.5,
            leading=16,
            textColor=NAVY,
            spaceBefore=11,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body",
            fontName="AN",
            fontSize=9.2,
            leading=13.2,
            textColor=INK,
            alignment=TA_JUSTIFY,
            spaceAfter=7,
        ),
        "body_left": ParagraphStyle(
            "body_left",
            fontName="AN",
            fontSize=9.2,
            leading=13.2,
            textColor=INK,
            alignment=TA_LEFT,
            spaceAfter=7,
        ),
        "lead": ParagraphStyle(
            "lead",
            fontName="AN",
            fontSize=11,
            leading=16,
            textColor=NAVY_MID,
            alignment=TA_LEFT,
            spaceAfter=10,
        ),
        "note": ParagraphStyle(
            "note",
            fontName="AN-It",
            fontSize=8,
            leading=11,
            textColor=MUTED,
            spaceBefore=2,
            spaceAfter=8,
        ),
        "th": ParagraphStyle(
            "th",
            fontName="AN-Demi",
            fontSize=7.6,
            leading=10,
            textColor=WHITE,
        ),
        "td": ParagraphStyle(
            "td",
            fontName="AN",
            fontSize=7.8,
            leading=10.4,
            textColor=INK,
        ),
        "td_b": ParagraphStyle(
            "td_b",
            fontName="AN-Demi",
            fontSize=7.8,
            leading=10.4,
            textColor=NAVY,
        ),
        "td_r": ParagraphStyle(
            "td_r",
            fontName="AN",
            fontSize=7.8,
            leading=10.4,
            textColor=INK,
            alignment=TA_RIGHT,
        ),
        "kpi_n": ParagraphStyle(
            "kpi_n",
            fontName="AN-Demi",
            fontSize=13,
            leading=16,
            textColor=NAVY,
            alignment=TA_CENTER,
        ),
        "kpi_l": ParagraphStyle(
            "kpi_l",
            fontName="AN",
            fontSize=7.2,
            leading=9.4,
            textColor=MUTED,
            alignment=TA_CENTER,
        ),
        "card_h": ParagraphStyle(
            "card_h",
            fontName="AN-Demi",
            fontSize=9,
            leading=12,
            textColor=NAVY,
        ),
        "card_b": ParagraphStyle(
            "card_b",
            fontName="AN",
            fontSize=8,
            leading=11,
            textColor=INK,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            fontName="AN",
            fontSize=9,
            leading=12.6,
            textColor=INK,
            leftIndent=0,
        ),
        "footer": ParagraphStyle(
            "footer",
            fontName="AN",
            fontSize=7.5,
            leading=9,
            textColor=MUTED,
        ),
        "toc_item": ParagraphStyle(
            "toc_item",
            fontName="AN",
            fontSize=9.5,
            leading=16,
            textColor=INK,
        ),
    }


class Rule(Flowable):
    def __init__(self, color=BRASS, thickness=0.7, space_before=2, space_after=10, width=None):
        super().__init__()
        self.color = color
        self.thickness = thickness
        self.spaceBefore = space_before
        self.spaceAfter = space_after
        self._width = width

    def wrap(self, aw, ah):
        self.width = self._width or aw
        return self.width, self.thickness + self.spaceBefore + self.spaceAfter

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        y = self.spaceAfter
        self.canv.line(0, y, self.width, y)


class SequenceBar(Flowable):
    """Five-step tow sequence."""

    STEPS = [
        ("1", "Tow"),
        ("2", "Climb"),
        ("3", "Release"),
        ("4", "Glide"),
        ("5", "Reuse"),
    ]

    def __init__(self, width=None, height=28 * mm):
        super().__init__()
        self._w = width
        self._h = height

    def wrap(self, aw, ah):
        self.width = self._w or aw
        self.height = self._h
        return self.width, self.height

    def draw(self):
        c = self.canv
        n = len(self.STEPS)
        gap = 8
        box_w = (self.width - gap * (n - 1)) / n
        y = 4
        h = self.height - 8
        for i, (num, label) in enumerate(self.STEPS):
            x = i * (box_w + gap)
            c.setFillColor(NAVY if i in (2, 3) else NAVY_MID)
            c.roundRect(x, y, box_w, h, 4, fill=1, stroke=0)
            c.setFillColor(BRASS)
            c.setFont("AN-Demi", 8)
            c.drawString(x + 8, y + h - 14, num)
            c.setFillColor(WHITE)
            c.setFont("AN-Demi", 10)
            c.drawString(x + 8, y + 12, label)
            if i < n - 1:
                c.setFillColor(BRASS)
                mx = x + box_w + 1
                mid = y + h / 2
                c.drawCentredString(mx + gap / 2 - 0.5, mid - 3, "›")


class FundBars(Flowable):
    ROWS = [
        ("Tooling and first production", 0.32, "A$112k"),
        ("Product development and flight test", 0.28, "A$98k"),
        ("Brand, film, and launch", 0.18, "A$63k"),
        ("Working capital and inventory", 0.14, "A$49k"),
        ("Contingency", 0.08, "A$28k"),
    ]

    def wrap(self, aw, ah):
        self.width = aw
        self.height = 12 + len(self.ROWS) * 22
        return self.width, self.height

    def draw(self):
        c = self.canv
        y = self.height - 4
        bar_x = 168
        bar_w = self.width - bar_x - 52
        for label, frac, amount in self.ROWS:
            y -= 20
            c.setFillColor(INK)
            c.setFont("AN", 8)
            c.drawString(0, y + 4, label)
            c.setFillColor(FOG)
            c.roundRect(bar_x, y + 2, bar_w, 10, 2, fill=1, stroke=0)
            c.setFillColor(HORIZON)
            c.roundRect(bar_x, y + 2, bar_w * frac, 10, 2, fill=1, stroke=0)
            c.setFillColor(NAVY)
            c.setFont("AN-Demi", 8)
            c.drawRightString(self.width, y + 4, amount)


def styled_table(rows, col_widths, header=True) -> Table:
    style_cmds = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("BACKGROUND", (0, 1), (-1, -1), WHITE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, CREAM]),
        ("LINEBELOW", (0, 1), (-1, -2), 0.3, RULE),
        ("BOX", (0, 0), (-1, -1), 0.4, FOG),
    ]
    if header:
        style_cmds += [
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
            ("TOPPADDING", (0, 0), (-1, 0), 6),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
        ]
    tbl = Table(rows, colWidths=col_widths, repeatRows=1 if header else 0)
    tbl.setStyle(TableStyle(style_cmds))
    tbl.spaceAfter = 8
    return tbl


def kpi_row(items: list[tuple[str, str]], s) -> Table:
    cells = []
    for number, label in items:
        inner = Table(
            [
                [Paragraph(number, s["kpi_n"])],
                [Paragraph(label, s["kpi_l"])],
            ],
            colWidths=[CONTENT_W / len(items) - 8],
        )
        inner.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), SOFT_TEAL),
                    ("TOPPADDING", (0, 0), (-1, 0), 8),
                    ("BOTTOMPADDING", (0, -1), (-1, -1), 8),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ]
            )
        )
        cells.append(inner)
    row = Table([cells], colWidths=[CONTENT_W / len(items)] * len(items))
    row.setStyle(
        TableStyle(
            [
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    return row


def bullets(items: list[str], s) -> ListFlowable:
    return ListFlowable(
        [ListItem(Paragraph(item, s["bullet"]), leftIndent=12, bulletColor=HORIZON) for item in items],
        bulletType="bullet",
        start="•",
        leftIndent=14,
        bulletFontName="AN-Demi",
        bulletFontSize=9,
        spaceBefore=0,
        spaceAfter=6,
    )


def draw_glider(c: pdfcanvas.Canvas, cx: float, cy: float, span: float, stroke=BRASS, fill=None) -> None:
    """High-aspect sailplane planform, centred on the wing."""
    s = span / 2
    chord = s * 0.13
    boom = s * 0.55
    nose = s * 0.22
    tail_span = s * 0.22
    tail_chord = s * 0.045

    wing = c.beginPath()
    wing.moveTo(cx - s, cy)
    wing.lineTo(cx - s * 0.92, cy + chord * 0.35)
    wing.curveTo(cx - s * 0.45, cy + chord * 0.95, cx - s * 0.12, cy + chord, cx, cy + chord)
    wing.curveTo(cx + s * 0.12, cy + chord, cx + s * 0.45, cy + chord * 0.95, cx + s * 0.92, cy + chord * 0.35)
    wing.lineTo(cx + s, cy)
    wing.lineTo(cx + s * 0.90, cy - chord * 0.55)
    wing.curveTo(cx + s * 0.40, cy - chord * 0.85, cx + s * 0.10, cy - chord * 0.70, cx, cy - chord * 0.70)
    wing.curveTo(cx - s * 0.10, cy - chord * 0.70, cx - s * 0.40, cy - chord * 0.85, cx - s * 0.90, cy - chord * 0.55)
    wing.close()

    c.setStrokeColor(stroke)
    c.setLineWidth(1.15)
    if fill:
        c.setFillColor(fill)
        c.drawPath(wing, stroke=1, fill=1)
    else:
        c.drawPath(wing, stroke=1, fill=0)

    c.setLineWidth(1.4)
    c.setStrokeColor(stroke)
    c.line(cx, cy + nose, cx, cy - boom)
    c.setLineWidth(1.0)
    c.line(cx - tail_span, cy - boom + tail_chord, cx + tail_span, cy - boom + tail_chord)
    c.line(cx - tail_span * 0.92, cy - boom - tail_chord, cx + tail_span * 0.92, cy - boom - tail_chord)
    c.line(cx - tail_span, cy - boom + tail_chord, cx - tail_span * 0.92, cy - boom - tail_chord)
    c.line(cx + tail_span, cy - boom + tail_chord, cx + tail_span * 0.92, cy - boom - tail_chord)
    # nose
    c.circle(cx, cy + nose, 1.1, stroke=1, fill=0)


def draw_cover(c: pdfcanvas.Canvas, _doc) -> None:
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    # left brass rule
    c.setFillColor(BRASS)
    c.rect(0, 0, 4.5 * mm, PAGE_H, fill=1, stroke=0)

    # faint horizon band
    c.setFillColor(NAVY_MID)
    c.rect(0, 42 * mm, PAGE_W, 0.4, fill=1, stroke=0)

    draw_glider(
        c,
        PAGE_W * 0.70,
        96 * mm,
        100 * mm,
        stroke=BRASS,
        fill=colors.Color(0.77, 0.64, 0.40, alpha=0.07),
    )

    c.setFillColor(BRASS)
    c.setFont("AN-Med", 8.5)
    c.drawString(MARGIN_L, PAGE_H - 22 * mm, "TOW-GLIDE")
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.35))
    c.setFont("AN", 8.5)
    c.drawString(MARGIN_L + 28 * mm, PAGE_H - 22 * mm, "  ·  CONFIDENTIAL")

    c.setFillColor(WHITE)
    c.setFont("AN-Demi", 32)
    c.drawString(MARGIN_L, PAGE_H - 58 * mm, "Investment")
    c.drawString(MARGIN_L, PAGE_H - 72 * mm, "Proposal")

    c.setStrokeColor(BRASS)
    c.setLineWidth(1)
    c.line(MARGIN_L, PAGE_H - 80 * mm, MARGIN_L + 42 * mm, PAGE_H - 80 * mm)

    c.setFillColor(CREAM)
    c.setFont("AN", 13)
    c.drawString(MARGIN_L, PAGE_H - 92 * mm, "Drone-towed foam FPV glider")

    c.setFillColor(colors.Color(0.96, 0.94, 0.90, alpha=0.82))
    c.setFont("AN", 10.5)
    lines = [
        "A silent unpowered aircraft for people",
        "who already own a drone.",
        "",
        "The customer bought the tug.",
        "We sell the glider.",
    ]
    y = PAGE_H - 108 * mm
    for line in lines:
        if line:
            c.drawString(MARGIN_L, y, line)
        y -= 14.5

    # bottom meta
    c.setFillColor(BRASS)
    c.setFont("AN-Med", 8)
    c.drawString(MARGIN_L, 28 * mm, "SEED  ·  A$350,000  ·  AUGUST 2026")
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.45))
    c.setFont("AN", 8)
    c.drawString(MARGIN_L, 20 * mm, "Public-access aerospace  ·  Autonomous towing ecosystem  ·  First commercial SKU")
    c.restoreState()


def draw_interior(c: pdfcanvas.Canvas, doc) -> None:
    c.saveState()
    c.setFillColor(PAPER)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, PAGE_H - 9 * mm, PAGE_W, 9 * mm, fill=1, stroke=0)
    c.setFillColor(BRASS)
    c.rect(0, PAGE_H - 9 * mm, PAGE_W, 0.6, fill=1, stroke=0)
    c.setFillColor(CREAM)
    c.setFont("AN-Med", 7)
    c.drawString(MARGIN_L, PAGE_H - 6.1 * mm, "TOW-GLIDE")
    c.setFillColor(colors.Color(0.96, 0.94, 0.90, alpha=0.65))
    c.setFont("AN", 7)
    c.drawRightString(PAGE_W - MARGIN_R, PAGE_H - 6.1 * mm, "INVESTMENT PROPOSAL")

    c.setStrokeColor(RULE)
    c.setLineWidth(0.4)
    c.line(MARGIN_L, 11 * mm, PAGE_W - MARGIN_R, 11 * mm)
    c.setFillColor(MUTED)
    c.setFont("AN", 7)
    c.drawString(MARGIN_L, 6.4 * mm, "Confidential  ·  August 2026  ·  Working assumptions marked as such")
    page_no = c.getPageNumber()
    c.drawRightString(PAGE_W - MARGIN_R, 6.4 * mm, f"{page_no:02d}")
    c.restoreState()


def build_story(s) -> list:
    th, td, tdb, tdr = s["th"], s["td"], s["td_b"], s["td_r"]
    P, B = lambda t: Paragraph(t, td), lambda t: Paragraph(t, tdb)
    H = lambda t: Paragraph(t, th)
    R = lambda t: Paragraph(t, tdr)

    story: list = [NextPageTemplate("interior"), PageBreak()]

    # 01 Snapshot
    story += [
        Paragraph("01  /  SNAPSHOT", s["kicker"]),
        Paragraph("The customer already owns the tug.", s["h1"]),
        Rule(),
        Paragraph(
            "Tow-Glide’s first product is a foam, no-motor RC glider with a camera and a dedicated tow release, sold to people who already own a drone. The expensive machine — propulsion, batteries, radio culture — is already in the customer’s hands. We sell the unpowered aircraft that makes that drone do something it cannot do today: put a silent glider into the sky and let the pilot fly after the rope is gone.",
            s["lead"],
        ),
        kpi_row(
            [
                ("A$379", "Hero SKU  ·  PNP-FPV, inc GST"),
                ("A$350k", "Seed capital sought"),
                ("~61%", "Target gross margin, hero SKU"),
                ("18 mo", "Prototype to first batch"),
            ],
            s,
        ),
        Spacer(1, 8),
        SequenceBar(),
        Spacer(1, 6),
        Paragraph(
            "The same airframe is the technology demonstrator for a larger idea: reusable electric launch infrastructure. Sport gliders, cargo gliders and experimental aircraft should not each carry their own climb motor. This product is the first, cheapest proof of that sentence — and a consumer SKU in its own right.",
            s["body"],
        ),
        Paragraph("The ask, in one line", s["h2"]),
        Paragraph(
            "<b>A$350,000</b> of seed capital to flight-prove the glider, tool the foam airframe, and ship the first commercial batch. Financial figures in this document are an illustrative working model, not a forecast.",
            s["body"],
        ),
        Paragraph("In this document", s["h2"]),
    ]
    toc_rows = [
        [H("No."), H("Section"), H("Decision it supports")],
        [B("02"), P("The opportunity"), P("Why drone owners are the first buyer.")],
        [B("03"), P("The product"), P("What is fixed on the airframe, and why.")],
        [B("04"), P("Price and SKUs"), P("A$379 hero price. What is not in the first box.")],
        [B("05"), P("Economics and raise"), P("Unit margin, 18-month case, A$350k use of funds.")],
        [B("06"), P("Plan"), P("Seven flight stages. What this money will not buy.")],
        [B("07"), P("The larger bet"), P("How a park product funds the platform.")],
        [B("08"), P("Risks and the ask"), P("What can fail, and the decision.")],
    ]
    story += [styled_table(toc_rows, [14 * mm, 48 * mm, CONTENT_W - 62 * mm])]

    # 02 Opportunity
    story += [
        PageBreak(),
        Paragraph("02  /  THE OPPORTUNITY", s["kicker"]),
        Paragraph("A new flight, not a second drone.", s["h1"]),
        Rule(),
        Paragraph(
            "Drone owners already fly. They already think in cameras, batteries and airspace. What they cannot buy is a packaged glider designed from the first sketch to hang behind the drone they own, release on command, and continue as a silent FPV aircraft.",
            s["body"],
        ),
        Paragraph("Why this buyer", s["h2"]),
        bullets(
            [
                "They already fly, already have a radio culture, and already think in FPV or cinematic video.",
                "A second drone is more of the same. A silent glider after release is a different flight.",
                "No club, winch or airfield is required for the first experience.",
                "Foam and no motor keep crashes cheap and the noise story simpler than another powered aircraft.",
                "The legal and social surface is closer to an unpowered model than to a new quad.",
            ],
            s,
        ),
        Paragraph("What sits next to it — and is not it", s["h2"]),
    ]

    gap_rows = [
        [H("Adjacent"), H("What it is"), H("Why it is not this")],
        [B("DIY drone-tow videos"), P("Hobbyists lash a rope to a 5-inch quad and a modified glider."), P("One-off builds. Not a SKU.")],
        [B("RC aerotow hardware"), P("Multiplex-style releases for plane-towed sailplanes."), P("Assumes a second fixed-wing tug, usually large.")],
        [B("FPV foam gliders"), P("Ready-to-fly wings and sailplanes."), P("They have motors. Climb energy is onboard.")],
        [B("Drone payload releases"), P("Airdrop clips and fishing drops."), P("They drop a dead object, not a flying aircraft.")],
        [B("Human-scale drone tow"), P("Paraglider and hang-glider tugs, tens of thousands of USD."), P("Occupied and professional. Not a park product.")],
    ]
    story += [
        styled_table(gap_rows, [38 * mm, 68 * mm, CONTENT_W - 106 * mm]),
        Spacer(1, 6),
        Paragraph(
            "Interest is already visible: people film “can a drone tow this?”. The gap is the glider designed to be towed, released, and flown on camera after the rope is gone. As of August 2026 that packaged product does not appear to exist.",
            s["body"],
        ),
        Paragraph(
            "Australia is the first market because the team is here, CASA recreational rules are well understood, and the country’s drone-owning population is large enough to launch and small enough to support. Export follows a working Australian SKU, not the other way around.",
            s["body"],
        ),
    ]

    # 03 Product
    story += [
        PageBreak(),
        Paragraph("03  /  THE PRODUCT", s["kicker"]),
        Paragraph("Unpowered on purpose.", s["h1"]),
        Rule(),
        Paragraph(
            "If it climbs, the customer’s drone did the work. The glider has no motor. That is the product, the safety story, and the cost story.",
            s["lead"],
        ),
    ]

    spec_rows = [
        [H("Item"), H("Specification"), H("Why it is fixed")],
        [B("Wingspan"), P("~1.2 m"), P("Park-scale. Heavy enough to tow honestly.")],
        [B("Airframe"), P("EPP / EPO foam, carbon reinforcement"), P("Survives early landings. Soft enough to iterate.")],
        [B("Mass"), P("~350–470 g"), P("Matches excess thrust on common FPV quads.")],
        [B("Propulsion"), P("None"), P("The tug supplies climb energy. Non-negotiable.")],
        [B("Flight controls"), P("Ailerons, elevator, rudder"), P("Tow tracking and a proper landing.")],
        [B("Tow system"), P("Reinforced point, load-spreading structure, metal pin, dedicated servo"), P("Release is a subsystem, not a hook on foam.")],
        [B("FPV"), P("Forward camera, 5.8 GHz analog VTX, independent video link"), P("A lost picture is not a lost aircraft.")],
        [B("Control"), P("6+ channel receiver, independent RC link, 5 micro servos"), P("Four surfaces plus release.")],
        [B("Power"), P("2S ~850 mAh LiPo and BEC. No propulsion load."), P("The pack only feeds radio, servos and video.")],
        [B("Prototype BOM"), P("~A$200–300 at one-off hobby prices"), P("Design constraint. Simplify before adding capability.")],
    ]
    story += [
        styled_table(spec_rows, [32 * mm, 78 * mm, CONTENT_W - 110 * mm]),
        Paragraph("What the box has to get right", s["h2"]),
        bullets(
            [
                "Works with common consumer and FPV quads that have excess thrust — not a proprietary tug.",
                "Independent mechanical-style release on the glider. It must not depend on tug software, a tug radio command, tug power, or a data link.",
                "Instructions that treat the drone as the tug: attachment, corridor, abort, release, landing.",
                "Two radios in the air is a two-pilot or dual-control problem. The first SKU is honest about that.",
            ],
            s,
        ),
        Paragraph(
            "DJI Mini and Mavic owners do not have a 6-channel radio that can fly this glider. FPV builders do. That split drives the SKU ladder on the next page.",
            s["body"],
        ),
    ]

    # 04 Pricing
    story += [
        PageBreak(),
        Paragraph("04  /  PRICE AND SKUS", s["kicker"]),
        Paragraph("Price the new flight, not the whole stack.", s["h1"]),
        Rule(),
        Paragraph(
            "A$200–300 is parts cost at prototype volume, not the sticker. Street price has to carry assembly, GST, packaging, warranty, film and a retailer or ads cut. The band that drone owners already understand is less than a spare drone and more than a filter set.",
            s["body"],
        ),
        Paragraph("What they already pay in Australia", s["h2"]),
    ]
    pay_rows = [
        [H("They already bought"), H("Typical A$")],
        [P("Extra DJI battery / Care Refresh"), R("100–190")],
        [P("DJI Neo (a whole second drone)"), R("~250")],
        [P("Beginner electric glider PNP / RTF"), R("190 / 350")],
        [P("Multiplex Heron kit / receiver-ready"), R("330–675")],
        [P("DJI Mini 4 Pro"), R("~840–1,430")],
        [P("DJI Avata 2 combo"), R("~1,050–1,560")],
    ]
    story += [
        styled_table(pay_rows, [CONTENT_W * 0.72, CONTENT_W * 0.28]),
        Paragraph(
            "A new flight should land under about 30% of the drone they already own, and not sit next to Neo. Below ~A$200 the product looks like a toy and cannot fund a real release, foam tooling and FPV. Above ~A$700 we are selling against another drone.",
            s["body"],
        ),
        Paragraph("Recommended SKUs", s["h2"]),
    ]
    sku_rows = [
        [H("SKU"), H("In the box"), H("Street, inc GST"), H("Buyer")],
        [B("Kit"), P("Foam, release, hardware. No electronics."), R("A$149–179"), P("STEM, workshops, parts-drawer builders.")],
        [B("PNP"), P("Servos and release installed. Bind your radio. No camera."), R("A$229–279"), P("RC pilots who already have FPV gear.")],
        [B("PNP-FPV"), P("PNP plus camera, VTX and battery."), R("A$349–399"), P("FPV owners. First real product.")],
        [B("Ready"), P("PNP-FPV plus a simple 6–8 ch radio. No goggles."), R("A$479–529"), P("Camera-drone owners flying line-of-sight first.")],
        [B("Complete"), P("Ready plus analog box goggles."), R("A$599–699"), P("Walk-up. Only after the others work.")],
    ]
    story += [
        styled_table(sku_rows, [24 * mm, 62 * mm, 32 * mm, CONTENT_W - 118 * mm]),
        Spacer(1, 6),
        Paragraph(
            "<b>Lead with PNP-FPV at A$379.</b> Second SKU: Ready at A$499 for people whose only radio is a DJI controller. Do not put goggles in version one. Analog picture next to DJI goggles is how returns start.",
            s["body"],
        ),
    ]

    # 05 Economics
    story += [
        PageBreak(),
        Paragraph("05  /  UNIT ECONOMICS AND RAISE", s["kicker"]),
        Paragraph("A healthy hardware wedge.", s["h1"]),
        Rule(),
        Paragraph(
            "Illustrative working model. Not a forecast. Prices include GST unless noted. Volume COGS assumes a few hundred units, not the first handmade airframes.",
            s["note"],
        ),
        Paragraph("Hero SKU — PNP-FPV at A$379", s["h2"]),
    ]
    unit_rows = [
        [H("Line"), H("A$"), H("Note")],
        [B("Recommended retail, inc GST"), R("A$379"), P("Hero price. Impulse-adjacent for a four-figure drone owner.")],
        [B("Net of GST"), R("A$345"), P("A$379 ÷ 1.10, rounded.")],
        [B("Target landed COGS"), R("A$135"), P("Assembled foam, electronics, release, packaging.")],
        [B("Gross profit per unit"), R("A$210"), P("Before fulfilment, returns, ads, warranty.")],
        [B("Gross margin on net"), R("~61%"), P("Workable direct-to-consumer hardware.")],
        [B("Prototype BOM, one-off"), R("A$200–300"), P("Hobby-shop parts. Not the volume COGS.")],
    ]
    story += [
        styled_table(unit_rows, [58 * mm, 28 * mm, CONTENT_W - 86 * mm]),
        Paragraph("Indicative 18-month sales case", s["h2"]),
    ]
    sales_rows = [
        [H("Period"), H("Mix"), H("Units"), H("Revenue inc GST"), H("Gross profit, ex GST")],
        [B("Year 1"), P("350 PNP-FPV @ 379; 100 Ready @ 499"), R("450"), R("A$182,550"), R("~A$100k")],
        [B("Year 2"), P("1,000 PNP-FPV; 300 Ready; 150 kits"), R("1,450"), R("~A$557k"), R("~A$300k")],
    ]
    story += [
        styled_table(sales_rows, [22 * mm, 58 * mm, 22 * mm, 36 * mm, CONTENT_W - 138 * mm]),
        Spacer(1, 6),
        Paragraph(
            "Year 1 is a proof year, not a venture-scale revenue year. The raise is justified by unit economics, a visible product gap, and the option on a larger launch-infrastructure platform — not by a fantasy TAM slide.",
            s["body"],
        ),
        Paragraph("Capital sought", s["h2"]),
        Paragraph(
            "<b>A$350,000 seed.</b> Enough to finish flight test, tool the airframe, and land the first commercial batch without starving film, support or a second production run. Equity terms are open. This document does not price the company.",
            s["body"],
        ),
        Paragraph("Use of funds", s["h2"]),
        FundBars(),
    ]

    # 06 Plan
    story += [
        PageBreak(),
        Paragraph("06  /  PLAN AND DISCIPLINE", s["kicker"]),
        Paragraph("One new risk at a time.", s["h1"]),
        Rule(),
        Paragraph(
            "A stage is finished when the new risk is understood, not when a single lucky flight succeeds. Failures stay at the current stage. This is how the airframe is developed, and how the company should spend the raise.",
            s["body"],
        ),
        Paragraph("Flight-test stages (the demonstrator is the product)", s["h2"]),
    ]
    stage_rows = [
        [H("Stage"), H("What is new"), H("Gate")],
        [B("1"), P("Hand-launched passive glider."), P("The airframe flies. Trim, CG, structure.")],
        [B("2"), P("RC-controlled glider."), P("It can be landed on purpose.")],
        [B("3"), P("FPV glider."), P("Independent video link. Cockpit workload before any rope.")],
        [B("4"), P("Low-energy tow."), P("Rope geometry, slack, oscillation understood.")],
        [B("5"), P("Remote release."), P("Release under load, under slack, and as an abort.")],
        [B("6"), P("Full tow, release, FPV landing."), P("The “it works” gate. First filmable mission.")],
        [B("7"), P("FC, GPS, airspeed, telemetry."), P("Only after Stage 6 is boring.")],
    ]
    story += [
        styled_table(stage_rows, [18 * mm, 68 * mm, CONTENT_W - 86 * mm]),
        Paragraph("Eighteen-month calendar", s["h2"]),
    ]
    cal_rows = [
        [H("Months"), H("Work"), H("Spend, indicative")],
        [B("0–3"), P("Stages 1–4. Airframe, radio, first low tows."), R("A$40–55k")],
        [B("3–6"), P("Stages 5–6. Release reliability. Proof film."), R("A$35–45k")],
        [B("6–9"), P("Tooling, supplier, compliance pack, pre-orders."), R("A$90–110k")],
        [B("9–12"), P("First 300-unit batch. Launch PNP-FPV."), R("A$70–90k")],
        [B("12–18"), P("Ready SKU. STEM kits. Iterate from returns and flight data."), R("From revenue + remainder")],
    ]
    story += [
        styled_table(cal_rows, [24 * mm, 92 * mm, CONTENT_W - 116 * mm]),
        Paragraph("What we will not do with this money", s["h2"]),
        bullets(
            [
                "Build a proprietary tug when the customer already owns one.",
                "Skip to cargo gliders, skydiving carriers, or occupied autonomous aerotow.",
                "Invent regulatory approval, performance or flight-test claims the aircraft has not earned.",
                "Put analog goggles in the first box to chase a higher ASP.",
            ],
            s,
        ),
    ]

    # 07 Platform
    story += [
        PageBreak(),
        Paragraph("07  /  THE LARGER BET", s["kicker"]),
        Paragraph("A park product that funds a platform.", s["h1"]),
        Rule(),
        Paragraph(
            "The end state is not a better foam glider. It is reusable electric aerial infrastructure: shared machines that put energy into the air so individual aircraft do not have to carry it. The consumer glider is the first rung, the first revenue, and the first public film of that idea.",
            s["lead"],
        ),
        Paragraph("The sentence that must stay true", s["h2"]),
        Paragraph(
            "If the infrastructure works, most aircraft in this ecosystem should not need their own climb motor or their own climb battery.",
            s["body"],
        ),
        Paragraph("Ladder after the SKU works", s["h2"]),
    ]
    ladder_rows = [
        [H("Rung"), H("Question it answers")],
        [B("RC foam glider"), P("Does the unpowered airframe fly?")],
        [B("Drone aerotow"), P("Can a reusable tug supply climb energy?")],
        [B("FPV aerotow"), P("Can a human fly tow, release and landing from onboard view?")],
        [B("Instrumented aerotow"), P("What are the real loads, slack events and paths?")],
        [B("Autonomous RC aerotow"), P("Can software hold a corridor and manage release at this scale?")],
        [B("Larger unmanned demonstrator"), P("Do the same answers survive mass, inertia and weather?")],
        [B("Electric piloted tug, then autonomous tug research"), P("Can this meet the existing aerotow benchmark?")],
        [B("Regulatory demonstration"), P("Can this be shown as a defined, abortable operation?")],
    ]
    story += [
        styled_table(ladder_rows, [62 * mm, CONTENT_W - 62 * mm]),
        Spacer(1, 6),
        Paragraph(
            "Later buyers — gliding clubs, aerospace-sports centres, STEM programs, universities, cargo-glider research — attach to later rungs. They are not what we sell first. Occupied autonomous aerotow stays last, and still requires a human in the towed aircraft to retain control, with an independent mechanical release.",
            s["body"],
        ),
        Paragraph(
            "This raise does not fund that ladder. It funds the first product that makes the ladder real.",
            s["body"],
        ),
    ]

    # 08 Risks and ask
    story += [
        PageBreak(),
        Paragraph("08  /  RISKS AND THE ASK", s["kicker"]),
        Paragraph("What can go wrong — and the decision.", s["h1"]),
        Rule(),
    ]
    risk_rows = [
        [H("Risk"), H("Why it is real"), H("How we hold it")],
        [
            B("Two aircraft, two radios"),
            P("Harder than flying one drone. DJI owners do not have a suitable transmitter."),
            P("Lead with FPV owners. Ready SKU is second. Instructions treat this as a two-role flight."),
        ],
        [
            B("Image quality"),
            P("Analog FPV looks poor next to DJI goggles."),
            P("Do not bundle goggles in v1. Sell the flight, not a cinema camera."),
        ],
        [
            B("Rules and neighbours"),
            P("A towed pair is an unusual recreational operation."),
            P("Unpowered model, defined corridor, no motor on the glider. Recreational first. No invented approvals."),
        ],
        [
            B("Hardware returns"),
            P("Foam aircraft crash. Releases fail. Early units will come back."),
            P("EPP/EPO, cheap to iterate, Stage-gated testing before volume."),
        ],
        [
            B("Copy once the video exists"),
            P("A foam glider is not a deep moat."),
            P("Be first, own the release subsystem, own the film, climb the ladder they will not climb."),
        ],
        [
            B("Tooling and MOQ"),
            P("Foam production punishes small runs."),
            P("A$112k of the raise is for tooling and the first batch. Contingency sits on top."),
        ],
        [
            B("Slow Year 1"),
            P("450 units is a craft business, not a rocket."),
            P("The raise is sized for proof and a second run, not for a fantasy ramp."),
        ],
    ]
    story += [
        styled_table(risk_rows, [36 * mm, 62 * mm, CONTENT_W - 98 * mm]),
        Paragraph("The decision", s["h2"]),
        Paragraph(
            "We are raising <b>A$350,000</b> to put a real, silent, drone-towed glider in the hands of people who already fly. The product is specific. The gap appears to be real. The unit economics work at a consumer price the buyer already understands. The same airframe is the first public proof of reusable electric launch infrastructure.",
            s["body"],
        ),
        Paragraph(
            "Terms are for discussion. Use of proceeds, stages and SKU prices are the commitments in this document. Performance, regulatory status and sales figures are not claimed as fact until they are flown, approved or sold.",
            s["body"],
        ),
        Spacer(1, 8),
        Paragraph("Contact", s["h2"]),
        Paragraph(
            "Tow-Glide  ·  Australia  ·  August 2026<br/>This document is confidential and intended for the recipient. It is not an offer of securities.",
            s["body_left"],
        ),
        Spacer(1, 10),
        Rule(color=NAVY, thickness=1.2, space_after=8),
        Paragraph(
            "Separate propulsion from the payload aircraft. The tug returns. The glider continues.",
            s["lead"],
        ),
    ]

    return story


def main() -> None:
    register_fonts()
    s = styles()
    OUT.parent.mkdir(parents=True, exist_ok=True)

    doc = BaseDocTemplate(
        str(OUT),
        pagesize=A4,
        title="Tow-Glide — Investment Proposal",
        author="Tow-Glide",
        subject="Seed investment proposal for the drone-towed foam FPV glider",
        creator="Tow-Glide",
        leftMargin=MARGIN_L,
        rightMargin=MARGIN_R,
        topMargin=MARGIN_T,
        bottomMargin=MARGIN_B,
    )
    cover_frame = Frame(0, 0, PAGE_W, PAGE_H, id="cover", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    interior_frame = Frame(
        MARGIN_L,
        MARGIN_B + 4 * mm,
        CONTENT_W,
        PAGE_H - MARGIN_T - MARGIN_B - 2 * mm,
        id="body",
    )
    doc.addPageTemplates(
        [
            PageTemplate(id="cover", frames=[cover_frame], onPage=draw_cover),
            PageTemplate(id="interior", frames=[interior_frame], onPage=draw_interior),
        ]
    )
    # Cover is an empty page so onPage paints it; then story starts after NextPageTemplate.
    doc.build([Spacer(1, 1)] + build_story(s))
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()

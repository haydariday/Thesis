# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "python-pptx>=1.0.2",
#     "pillow>=10.0.0",
# ]
# ///
"""Build BOTH 5-minute (10-slide) thesis presentation versions in docs/thesis-1_1:

1. thesis-slides-5min.pptx
   - Pure full-slide visuals on Slides 5–9 (zero text on figure slides)
2. thesis-slides-5min-keypoints.pptx
   - Single figure per slide paired with concise key points (no full sentences)

Both versions have:
- No Overview slide (10 slides total, including Contributions & Wordle Benchmark)
- Zero speaker notes
- Zero full sentences
"""
from __future__ import annotations

import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
OUT_FULLFIG = HERE / "thesis-slides-5min.pptx"
OUT_KEYPOINTS = HERE / "thesis-slides-5min-keypoints.pptx"

FIG_ARCH = HERE.parent / "conference/final-conference/figures/fig-architecture-tikz.png"
FIG_FLOW = HERE / "figures/fig-study-flow.png"

# Full-slide wide charts (Version 1)
FIG_RQ1_FULL = HERE / "figures/slide-fig-rq1.png"
FIG_RQ2_FULL = HERE / "figures/slide-fig-rq2.png"
FIG_BEHAV_FULL = HERE / "figures/slide-fig-behavior-cost.png"

# Single-panel charts (Version 2)
FIG_RQ1_SINGLE = HERE / "figures/slide-fig-rq1-single.png"
FIG_RQ2_SINGLE = HERE / "figures/slide-fig-rq2-single.png"
FIG_BEHAV_SINGLE = HERE / "figures/slide-fig-behavior-single.png"

ACCENT = RGBColor(0x1E, 0x3A, 0x6D)       # #1E3A6D Conservative medium-dark academic navy
SLATE_DARK = RGBColor(0x0F, 0x17, 0x2A)    # #0F172A Deep ink headings
SLATE_BODY = RGBColor(0x33, 0x41, 0x55)    # #334155 Body keywords
SLATE_MUTED = RGBColor(0x64, 0x74, 0x8B)   # #64748B Sub-labels
BG_CANVAS = RGBColor(0xED, 0xF1, 0xF7)     # #EDF1F7 Soft cool-slate slide background
BG_BLOB_COOL = RGBColor(0xE1, 0xE8, 0xF2)  # #E1E8F2 Ultra-subtle cool navy wash
BG_BLOB_WARM = RGBColor(0xE5, 0xEC, 0xF5)  # #E5ECF5 Ultra-subtle secondary cool wash
BG_TOP_BAR = RGBColor(0xD3, 0xDD, 0xEB)    # #D3DDEB Subtle top rule
CARD_WHITE = RGBColor(0xFF, 0xFF, 0xFF)    # #FFFFFF Elevated crisp card surface
CARD_TINT = RGBColor(0xF9, 0xFA, 0xFC)     # #F9FAFC Secondary soft white card
CARD_ACCENT = RGBColor(0xF1, 0xF5, 0xFB)   # #F1F5FB Soft navy-tinted highlight card
SLATE_LINE = RGBColor(0xD3, 0xDD, 0xEB)    # #D3DDEB Clean card border
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

FONT_MAIN = "Calibri"


def add_rect(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    fill: RGBColor,
    border: RGBColor | None = None,
    border_pt: float = 1.0,
    rounded: bool = True,
    radius: float = 0.04,
):
    shape_kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_kind, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded and shp.adjustments:
        shp.adjustments[0] = radius
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if border is not None:
        shp.line.color.rgb = border
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    return shp


def add_para(
    tf,
    text: str,
    size: float = 22.0,
    color: RGBColor = SLATE_BODY,
    bold: bool = False,
    italic: bool = False,
    space_after: float = 6.0,
    align=PP_ALIGN.LEFT,
    line_spacing: float = 1.15,
):
    if len(tf.paragraphs) == 1 and tf.paragraphs[0].text == "" and len(tf.paragraphs[0].runs) == 0:
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    p.line_spacing = line_spacing

    tokens = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text)
    for tok in tokens:
        if not tok:
            continue
        r = p.add_run()
        r.font.name = FONT_MAIN
        r.font.size = Pt(size)
        if tok.startswith("**") and tok.endswith("**"):
            r.text = tok[2:-2]
            r.font.bold = True
            r.font.italic = italic
            r.font.color.rgb = SLATE_DARK if color == SLATE_BODY else color
        elif tok.startswith("*") and tok.endswith("*"):
            r.text = tok[1:-1]
            r.font.bold = bold
            r.font.italic = True
            r.font.color.rgb = color
        else:
            r.text = tok
            r.font.bold = bold
            r.font.italic = italic
            r.font.color.rgb = color
    return p


def apply_subtle_background(slide, is_title: bool = False) -> None:
    """Apply a calm, non-distracting pearl-slate background with subtle editorial accents."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = BG_CANVAS

    # Ultra-subtle ambient corner washes (low-contrast, zero distraction)
    oval_tr = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(10.4), Inches(-1.6), Inches(4.6), Inches(4.6)
    )
    oval_tr.fill.solid()
    oval_tr.fill.fore_color.rgb = BG_BLOB_WARM if is_title else BG_BLOB_COOL
    oval_tr.line.fill.background()

    oval_bl = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(-1.7), Inches(5.3), Inches(4.2), Inches(4.2)
    )
    oval_bl.fill.solid()
    oval_bl.fill.fore_color.rgb = BG_BLOB_COOL
    oval_bl.line.fill.background()

    # Thin, understated editorial top bar
    add_rect(slide, 0.0, 0.0, 13.333, 0.055, fill=BG_TOP_BAR, border=None, rounded=False)
    add_rect(slide, 0.0, 0.0, 3.40 if is_title else 2.20, 0.055, fill=ACCENT, border=None, rounded=False)


def new_headed_slide(prs: Presentation, slide_no: int, total: int, section: str, title: str):
    """Minimal slide header + bottom-right slide number on soft pearl-slate canvas."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    apply_subtle_background(slide, is_title=False)

    tb_sec = slide.shapes.add_textbox(Inches(0.85), Inches(0.52), Inches(10.0), Inches(0.32))
    stf = tb_sec.text_frame
    stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
    add_para(stf, section.upper(), size=14.0, color=ACCENT, bold=True, space_after=0)

    tb_t = slide.shapes.add_textbox(Inches(0.85), Inches(0.86), Inches(11.6), Inches(0.62))
    ttf = tb_t.text_frame
    ttf.margin_left = ttf.margin_right = ttf.margin_top = ttf.margin_bottom = 0
    add_para(ttf, title, size=34.0, color=SLATE_DARK, bold=True, space_after=0)

    tb_num = slide.shapes.add_textbox(Inches(11.4), Inches(6.92), Inches(1.1), Inches(0.32))
    ntf = tb_num.text_frame
    ntf.margin_left = ntf.margin_right = ntf.margin_top = ntf.margin_bottom = 0
    add_para(ntf, f"{slide_no} / {total}", size=14.0, color=SLATE_MUTED, space_after=0, align=PP_ALIGN.RIGHT)
    return slide


def place_picture_fit(
    slide,
    img_path: Path,
    left: float,
    top: float,
    width: float,
    height: float,
    card_pad: float = 0.22,
):
    """Place picture inside an elevated crisp-white rounded panel so it blends seamlessly."""
    add_rect(slide, left, top, width, height, fill=CARD_WHITE, border=SLATE_LINE, border_pt=1.1, rounded=True, radius=0.035)
    inner_l = left + card_pad
    inner_t = top + card_pad
    inner_w = width - 2 * card_pad
    inner_h = height - 2 * card_pad

    with Image.open(img_path) as im:
        w_px, h_px = im.size
    aspect = w_px / h_px
    if inner_w / inner_h > aspect:
        draw_h = inner_h
        draw_w = draw_h * aspect
    else:
        draw_w = inner_w
        draw_h = draw_w / aspect
    ix = inner_l + (inner_w - draw_w) / 2
    iy = inner_t + (inner_h - draw_h) / 2
    slide.shapes.add_picture(str(img_path), Inches(ix), Inches(iy), width=Inches(draw_w), height=Inches(draw_h))


def add_metric_block(slide, left: float, top: float, width: float, height: float, value: str, label: str, accent: bool = False):
    add_rect(
        slide, left, top, width, height,
        fill=CARD_ACCENT if accent else CARD_WHITE,
        border=ACCENT if accent else SLATE_LINE,
        border_pt=1.3 if accent else 1.1,
        rounded=True,
        radius=0.06,
    )
    tb = slide.shapes.add_textbox(Inches(left + 0.28), Inches(top + 0.20), Inches(width - 0.56), Inches(height - 0.36))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    add_para(tf, value, size=27.0, color=ACCENT if accent else SLATE_DARK, bold=True, space_after=4.0)
    add_para(tf, label, size=18.5, color=SLATE_BODY, space_after=0.0)


def _add_shared_opening_slides(prs: Presentation, total: int) -> None:
    """Add Slides 1 to 4 (Title, Background, Research Gap, Contributions & Wordle Benchmark)."""
    # Slide 1: Title
    s1 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_subtle_background(s1, is_title=True)
    # Elevated crisp white hero card on Title slide
    add_rect(s1, 0.75, 0.92, 11.83, 5.75, fill=CARD_WHITE, border=SLATE_LINE, border_pt=1.1, rounded=True, radius=0.03)
    add_rect(s1, 1.15, 1.45, 0.08, 2.50, fill=ACCENT, border=None, rounded=False)

    tb1 = s1.shapes.add_textbox(Inches(1.48), Inches(1.38), Inches(10.7), Inches(2.70))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_right = tf1.margin_top = tf1.margin_bottom = 0
    add_para(tf1, "Persona-Based Multi-Agent LLM Debate\nas an Automated Playtester", size=35.0, color=SLATE_DARK, bold=True, space_after=14.0)
    add_para(tf1, "Validating Game Difficulty Data Against Human Performance Baselines", size=21.5, color=SLATE_MUTED, italic=True, space_after=0.0)

    add_rect(s1, 1.15, 4.55, 11.0, 0.015, fill=SLATE_LINE, border=None, rounded=False)

    tb_a = s1.shapes.add_textbox(Inches(1.15), Inches(4.82), Inches(5.3), Inches(1.5))
    tfa = tb_a.text_frame
    tfa.word_wrap = True
    tfa.margin_left = tfa.margin_right = tfa.margin_top = tfa.margin_bottom = 0
    add_para(tfa, "Muhammad Haydar Maulana", size=21.0, color=SLATE_DARK, bold=True, space_after=4.0)
    add_para(tfa, "203012510020  •  Master of Informatics", size=18.0, color=SLATE_BODY, space_after=2.0)
    add_para(tfa, "Telkom University", size=18.0, color=SLATE_MUTED, space_after=0.0)

    tb_s = s1.shapes.add_textbox(Inches(6.85), Inches(4.82), Inches(5.4), Inches(1.5))
    tfs = tb_s.text_frame
    tfs.word_wrap = True
    tfs.margin_left = tfs.margin_right = tfs.margin_top = tfs.margin_bottom = 0
    add_para(tfs, "Supervisors", size=18.0, color=ACCENT, bold=True, space_after=4.0)
    add_para(tfs, "Dr. Arfive Gandhi S.T., M.T.I.", size=18.5, color=SLATE_BODY, space_after=4.0)
    add_para(tfs, "Dr. Eng. Jati Hiliamsyah Husen S.T., M.Eng.", size=18.5, color=SLATE_BODY, space_after=0.0)

    # Slide 2: Background (No Wordle here — general difficulty & automated playtesting problem)
    s2 = new_headed_slide(prs, 2, total, "Chapters 1–2  •  Background", "Game Difficulty & Playtesting")
    rows_s2 = [
        ("Difficulty Balance", "Too hard frustrates, too easy bores"),
        ("Manual Playtesting", "Expensive repeated human sessions"),
        ("Coded & RL Bots", "Per-game coding, non-human play"),
        ("Single-LLM Agents [1]", "Text rules, *single playstyle* (Xiao & Yang, 2025)"),
    ]
    for i, (left_lbl, right_val) in enumerate(rows_s2):
        ty = 1.82 + i * 1.08
        add_rect(
            s2, 0.85, ty, 11.6, 0.88,
            fill=CARD_ACCENT if i == 3 else CARD_WHITE,
            border=ACCENT if i == 3 else SLATE_LINE,
            border_pt=1.3 if i == 3 else 1.1,
            rounded=True,
            radius=0.08,
        )
        tb_l = s2.shapes.add_textbox(Inches(1.18), Inches(ty + 0.20), Inches(3.85), Inches(0.48))
        tfl = tb_l.text_frame
        tfl.margin_left = tfl.margin_right = tfl.margin_top = tfl.margin_bottom = 0
        add_para(tfl, left_lbl, size=22.0, color=ACCENT if i == 3 else SLATE_DARK, bold=True, space_after=0)

        tb_r = s2.shapes.add_textbox(Inches(5.15), Inches(ty + 0.20), Inches(7.05), Inches(0.48))
        tfr = tb_r.text_frame
        tfr.margin_left = tfr.margin_right = tfr.margin_top = tfr.margin_bottom = 0
        add_para(tfr, right_val, size=21.5, color=SLATE_BODY, space_after=0)

    # Full IEEE reference footnote on Slide 2 (13.5pt per Developing slides.pdf reference lettering rule)
    tb_fn = s2.shapes.add_textbox(Inches(0.85), Inches(6.48), Inches(10.35), Inches(0.76))
    tffn = tb_fn.text_frame
    tffn.word_wrap = True
    tffn.margin_left = tffn.margin_right = tffn.margin_top = tffn.margin_bottom = 0
    add_para(
        tffn,
        '[1] C. Xiao and Z. Yang, "LLMs May Not Be Human-Level Players, But They Can Be Testers: Measuring Game Difficulty with LLM Agents," *Proc. ACM Hum.-Comput. Interact.*, vol. 9, no. 6, pp. 1097–1123, Oct. 2025.',
        size=13.5,
        color=SLATE_MUTED,
        space_after=0,
        line_spacing=1.12,
    )

    # Slide 3: Research Gap & Focus
    s3 = new_headed_slide(prs, 3, total, "Chapters 1–2  •  Problem", "Research Gap & Study Focus")

    add_rect(s3, 0.85, 1.95, 5.55, 4.45, fill=CARD_WHITE, border=SLATE_LINE, border_pt=1.1, rounded=True, radius=0.04)
    tb_g = s3.shapes.add_textbox(Inches(1.25), Inches(2.30), Inches(4.80), Inches(3.80))
    tfg = tb_g.text_frame
    tfg.word_wrap = True
    tfg.margin_left = tfg.margin_right = tfg.margin_top = tfg.margin_bottom = 0
    add_para(tfg, "Open Gaps", size=25.0, color=SLATE_DARK, bold=True, space_after=22.0)
    add_para(tfg, "•  Single-playstyle LLM limit", size=21.5, color=SLATE_BODY, space_after=18.0)
    add_para(tfg, "•  Unreported run-to-run variance", size=21.5, color=SLATE_BODY, space_after=18.0)
    add_para(tfg, "•  Potential persona drift", size=21.5, color=SLATE_BODY, space_after=0.0)

    add_rect(s3, 6.85, 1.95, 5.60, 4.45, fill=CARD_ACCENT, border=ACCENT, border_pt=1.4, rounded=True, radius=0.04)
    tb_q = s3.shapes.add_textbox(Inches(7.25), Inches(2.30), Inches(4.85), Inches(3.80))
    tfq = tb_q.text_frame
    tfq.word_wrap = True
    tfq.margin_left = tfq.margin_right = tfq.margin_top = tfq.margin_bottom = 0
    add_para(tfq, "Evaluation Targets", size=25.0, color=ACCENT, bold=True, space_after=22.0)
    add_para(tfq, "**RQ1:**  Repeated-run consistency", size=21.5, color=SLATE_BODY, space_after=18.0)
    add_para(tfq, "**RQ2:**  Human difficulty closeness", size=21.5, color=SLATE_BODY, space_after=18.0)
    add_para(tfq, "**Logs:**  Advisor playstyle divergence", size=21.5, color=SLATE_BODY, space_after=0.0)

    # Slide 4: Contributions & Wordle Benchmark
    s4 = new_headed_slide(prs, 4, total, "Chapter 1  •  Contributions", "Study Contributions & Benchmark")
    contribs = [
        ("Persona-Debate System", "Multi-playstyle consensus playtester", False),
        ("Wordle Benchmark", "Deterministic turns  •  1,861 human baselines", True),
        ("Controlled Baselines", "Benchmarked vs Single & Neutral agents", False),
        ("Empirical Evidence", "Consistency, human closeness & persona logs", False),
    ]
    for i, (head, sub, is_hi) in enumerate(contribs):
        col = i % 2
        row = i // 2
        lx = 0.85 + col * 5.95
        ty = 2.00 + row * 2.15
        add_rect(
            s4, lx, ty, 5.65, 1.80,
            fill=CARD_ACCENT if is_hi else CARD_WHITE,
            border=ACCENT if is_hi else SLATE_LINE,
            border_pt=1.4 if is_hi else 1.1,
            rounded=True,
            radius=0.06,
        )
        tb = s4.shapes.add_textbox(Inches(lx + 0.34), Inches(ty + 0.32), Inches(4.95), Inches(1.20))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        add_para(tf, head, size=24.0, color=ACCENT if is_hi else SLATE_DARK, bold=True, space_after=8.0)
        add_para(tf, sub, size=19.5, color=SLATE_BODY, space_after=0.0)


def _add_shared_closing_slide(prs: Presentation, slide_no: int, total: int) -> None:
    """Add Slide 9: Key Takeaways."""
    s9 = new_headed_slide(prs, slide_no, total, "Conclusion", "Key Takeaways")
    takeaways = [
        ("01", "Reliable 10-Run Signal", "ICC > 0.91 across all groups"),
        ("02", "Strong Difficulty Ranking", "ρ = 0.70–0.75  •  -0.45 guess shift"),
        ("03", "Single-Agent Efficiency", "Matches accuracy  •  10× lower cost"),
    ]
    for i, (num, head, phrase) in enumerate(takeaways):
        ty = 2.00 + i * 1.52
        add_rect(s9, 0.85, ty, 11.6, 1.25, fill=CARD_WHITE, border=SLATE_LINE, border_pt=1.1, rounded=True, radius=0.06)
        tb_n = s9.shapes.add_textbox(Inches(1.22), Inches(ty + 0.34), Inches(0.85), Inches(0.60))
        tfn = tb_n.text_frame
        tfn.margin_left = tfn.margin_right = tfn.margin_top = tfn.margin_bottom = 0
        add_para(tfn, num, size=26.0, color=ACCENT, bold=True, space_after=0)

        tb_h = s9.shapes.add_textbox(Inches(2.10), Inches(ty + 0.36), Inches(4.40), Inches(0.58))
        tfh = tb_h.text_frame
        tfh.margin_left = tfh.margin_right = tfh.margin_top = tfh.margin_bottom = 0
        add_para(tfh, head, size=23.0, color=SLATE_DARK, bold=True, space_after=0)

        tb_p = s9.shapes.add_textbox(Inches(6.65), Inches(ty + 0.36), Inches(5.50), Inches(0.58))
        tfp = tb_p.text_frame
        tfp.margin_left = tfp.margin_right = tfp.margin_top = tfp.margin_bottom = 0
        add_para(tfp, phrase, size=22.0, color=SLATE_BODY, space_after=0)


def build_fullfig_deck() -> Path:
    """Version 1: Pure full-slide figures on Slides 5–9 (zero text on figure slides)."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    total = 10

    _add_shared_opening_slides(prs, total)

    for img, px, py in [
        (FIG_ARCH, 0.60, 0.55),
        (FIG_FLOW, 0.70, 0.50),
        (FIG_RQ1_FULL, 0.55, 0.62),
        (FIG_RQ2_FULL, 0.55, 0.62),
        (FIG_BEHAV_FULL, 0.55, 0.62),
    ]:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        apply_subtle_background(slide, is_title=False)
        place_picture_fit(slide, img, left=px, top=py, width=13.333 - 2 * px, height=7.5 - 2 * py)

    _add_shared_closing_slide(prs, 10, total)
    prs.save(str(OUT_FULLFIG))
    return OUT_FULLFIG


def build_keypoints_deck() -> Path:
    """Version 2: One single figure per slide + concise key points (no sentences)."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    total = 10

    _add_shared_opening_slides(prs, total)

    # Slide 5: Architecture (1 figure + 3 horizontal key-point blocks)
    s5 = new_headed_slide(prs, 5, total, "Chapter 3  •  System Design", "Multi-Agent Playtester Architecture")
    place_picture_fit(s5, FIG_ARCH, left=0.85, top=1.68, width=11.63, height=3.82)
    arch_pts = [
        ("Public Board Only", "Hidden target & limits"),
        ("Parallel Advisors", "Bold, Cautious, Casual"),
        ("Consensus Cap", "Max 3 debate rounds"),
    ]
    for i, (head, sub) in enumerate(arch_pts):
        lx = 0.85 + i * 3.96
        add_rect(
            s5, lx, 5.68, 3.70, 1.05,
            fill=CARD_ACCENT if i == 1 else CARD_WHITE,
            border=ACCENT if i == 1 else SLATE_LINE,
            border_pt=1.3 if i == 1 else 1.1,
            rounded=True,
            radius=0.07,
        )
        tb = s5.shapes.add_textbox(Inches(lx + 0.22), Inches(5.80), Inches(3.26), Inches(0.80))
        tf = tb.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        add_para(tf, head, size=20.0, color=ACCENT if i == 1 else SLATE_DARK, bold=True, space_after=2.0)
        add_para(tf, sub, size=18.0, color=SLATE_BODY, space_after=0.0)

    # Slide 6: Pipeline (1 figure + 3 right-side key-point blocks)
    s6 = new_headed_slide(prs, 6, total, "Chapter 3  •  Experimental Design", "Three-Stage Validation Pipeline")
    place_picture_fit(s6, FIG_FLOW, left=0.85, top=1.78, width=7.35, height=4.85)
    add_metric_block(s6, 8.55, 1.85, 3.90, 1.42, "100 Puzzles", "Stratified T1–T3 sample", accent=True)
    add_metric_block(s6, 8.55, 3.48, 3.90, 1.42, "3 Conditions", "Persona, Single, Neutral")
    add_metric_block(s6, 8.55, 5.11, 3.90, 1.42, "3,000 Games", "10 runs  •  DeepSeek-Flash")

    # Slide 7: RQ1 Consistency (1 single-panel chart + 3 key-point blocks)
    s7 = new_headed_slide(prs, 7, total, "Chapter 4  •  Results", "RQ1: Outcome Consistency")
    place_picture_fit(s7, FIG_RQ1_SINGLE, left=0.85, top=1.78, width=7.35, height=4.85)
    add_metric_block(s7, 8.55, 1.85, 3.90, 1.42, "0.91 – 0.94", "Ten-run ICC(1,10)", accent=True)
    add_metric_block(s7, 8.55, 3.48, 3.90, 1.42, "0.500 SD", "Neutral Debate spread")
    add_metric_block(s7, 8.55, 5.11, 3.90, 1.42, "0.600 SD", "Persona Debate spread")

    # Slide 8: RQ2 Closeness (1 single-panel chart + 3 key-point blocks)
    s8 = new_headed_slide(prs, 8, total, "Chapter 4  •  Results", "RQ2: Closeness to Human Difficulty")
    place_picture_fit(s8, FIG_RQ2_SINGLE, left=0.85, top=1.78, width=7.35, height=4.85)
    add_metric_block(s8, 8.55, 1.85, 3.90, 1.42, "ρ = 0.70 – 0.75", "Spearman rank order", accent=True)
    add_metric_block(s8, 8.55, 3.48, 3.90, 1.42, "-0.45 guesses", "Faster than humans")
    add_metric_block(s8, 8.55, 5.11, 3.90, 1.42, "69% match", "Best terciles (Single Agent)")

    # Slide 9: Persona & Cost (1 single-panel chart + 3 key-point blocks)
    s9 = new_headed_slide(prs, 9, total, "Chapter 4  •  Results", "Persona Divergence & Runtime Cost")
    place_picture_fit(s9, FIG_BEHAV_SINGLE, left=0.85, top=1.78, width=7.35, height=4.85)
    add_metric_block(s9, 8.55, 1.85, 3.90, 1.42, "79.2% vs 0.02%", "Cautious vs Bold exploration", accent=True)
    add_metric_block(s9, 8.55, 3.48, 3.90, 1.42, "72.9%", "GM proposal retention")
    add_metric_block(s9, 8.55, 5.11, 3.90, 1.42, "38.7 vs 3.9", "Calls / game (216s vs 18s)")

    _add_shared_closing_slide(prs, 10, total)
    prs.save(str(OUT_KEYPOINTS))
    return OUT_KEYPOINTS


def audit_and_render_previews(pptx_path: Path, preview_dir: Path, require_no_text_on_figs: bool = False) -> None:
    prs = Presentation(str(pptx_path))
    preview_dir.mkdir(parents=True, exist_ok=True)
    for old_png in preview_dir.glob("slide-*.png"):
        old_png.unlink()

    scale = 120
    sw_in = prs.slide_width.inches
    sh_in = prs.slide_height.inches
    W = int(round(sw_in * scale))
    H = int(round(sh_in * scale))

    font_reg_path = "/usr/share/fonts/TTF/DejaVuSans.ttf"
    font_bold_path = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
    if not Path(font_reg_path).exists():
        font_reg_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        font_bold_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

    def get_font(pt: float, is_bold: bool):
        px = max(10, int(round(pt * (scale / 72.0) * 0.92)))
        try:
            return ImageFont.truetype(font_bold_path if is_bold else font_reg_path, px)
        except Exception:
            return ImageFont.load_default()

    issues: list[str] = []

    for s_idx, slide in enumerate(prs.slides, 1):
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            issues.append(f"Slide {s_idx}: speaker notes non-empty")

        n_pics = sum(1 for s in slide.shapes if s.shape_type == MSO_SHAPE_TYPE.PICTURE)
        if n_pics > 1:
            issues.append(f"Slide {s_idx}: {n_pics} pictures (>1 figure)")
        if require_no_text_on_figs and n_pics > 0:
            if any(s.has_text_frame and s.text_frame.text.strip() for s in slide.shapes):
                issues.append(f"Slide {s_idx}: figure slide still has text")

        bg_rgb = (238, 242, 246)
        try:
            if slide.background.fill.type == 1:
                br = slide.background.fill.fore_color.rgb
                bg_rgb = (br[0], br[1], br[2])
        except Exception:
            pass
        im = Image.new("RGB", (W, H), bg_rgb)
        draw = ImageDraw.Draw(im)

        for shp in slide.shapes:
            x0 = int(round(shp.left.inches * scale))
            y0 = int(round(shp.top.inches * scale))
            x1 = int(round((shp.left.inches + shp.width.inches) * scale))
            y1 = int(round((shp.top.inches + shp.height.inches) * scale))

            if shp.shape_type == MSO_SHAPE_TYPE.PICTURE:
                from io import BytesIO
                pic = Image.open(BytesIO(shp.image.blob)).convert("RGB")
                pic = pic.resize((max(1, x1 - x0), max(1, y1 - y0)), Image.Resampling.LANCZOS)
                im.paste(pic, (x0, y0))
                continue

            if shp.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
                fill_col = None
                if shp.fill.type == 1:
                    rgb = shp.fill.fore_color.rgb
                    fill_col = (rgb[0], rgb[1], rgb[2])
                line_col = None
                try:
                    if shp.line.fill.type == 1:
                        lrgb = shp.line.color.rgb
                        line_col = (lrgb[0], lrgb[1], lrgb[2])
                except Exception:
                    line_col = None
                if shp.auto_shape_type == MSO_SHAPE.OVAL:
                    draw.ellipse([x0, y0, x1, y1], fill=fill_col, outline=line_col)
                elif shp.auto_shape_type == MSO_SHAPE.ROUNDED_RECTANGLE:
                    draw.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=fill_col, outline=line_col, width=2)
                else:
                    draw.rectangle([x0, y0, x1, y1], fill=fill_col, outline=line_col)

            if shp.has_text_frame and shp.text_frame.text.strip():
                tf = shp.text_frame
                box_w_px = max(10, x1 - x0)
                box_h_px = max(10, y1 - y0)
                cur_y = y0 + 2
                total_est_h = 0.0
                for p in tf.paragraphs:
                    pt_txt = p.text
                    if not pt_txt.strip():
                        continue
                    fsize = 18.0
                    is_b = False
                    t_rgb = (15, 23, 42)
                    if p.runs:
                        if p.runs[0].font.size:
                            fsize = p.runs[0].font.size.pt
                        is_b = bool(p.runs[0].font.bold)
                        if p.runs[0].font.color and p.runs[0].font.color.rgb:
                            c = p.runs[0].font.color.rgb
                            t_rgb = (c[0], c[1], c[2])

                    fnt = get_font(fsize, is_b)
                    lines: list[str] = []
                    for raw_line in pt_txt.split("\n"):
                        words = raw_line.split(" ")
                        cur = ""
                        for w in words:
                            cand = f"{cur} {w}".strip() if cur else w
                            bbox = draw.textbbox((0, 0), cand, font=fnt)
                            if (bbox[2] - bbox[0]) <= box_w_px + 6 or not cur:
                                cur = cand
                            else:
                                lines.append(cur)
                                cur = w
                        if cur:
                            lines.append(cur)

                    line_h = fsize * (scale / 72.0) * 1.22
                    sa_px = (p.space_after.pt if p.space_after else 0.0) * (scale / 72.0)
                    for ln in lines:
                        tx = x0
                        if p.alignment == PP_ALIGN.CENTER:
                            bb = draw.textbbox((0, 0), ln, font=fnt)
                            tx = x0 + max(0, (box_w_px - (bb[2] - bb[0])) // 2)
                        elif p.alignment == PP_ALIGN.RIGHT:
                            bb = draw.textbbox((0, 0), ln, font=fnt)
                            tx = x1 - (bb[2] - bb[0])
                        draw.text((tx, int(cur_y)), ln, fill=t_rgb, font=fnt)
                        cur_y += line_h
                        total_est_h += line_h
                    cur_y += sa_px
                    total_est_h += sa_px

                if total_est_h > box_h_px * 1.08:
                    issues.append(f"Slide {s_idx}: overflow in '{tf.text.splitlines()[0][:35]}'")

        im.save(preview_dir / f"slide-{s_idx:02d}.png")

    if issues:
        print(f"ISSUES in {pptx_path.name}:")
        for iss in issues:
            print("  -", iss)
    else:
        print(f"AUDIT PASSED ({pptx_path.name}): {len(prs.slides)} slides, 0 issues.")


if __name__ == "__main__":
    import sys
    out1 = build_fullfig_deck()
    out2 = build_keypoints_deck()
    print(f"Built {out1}")
    print(f"Built {out2}")
    if "--preview" in sys.argv:
        base_dir = Path(sys.argv[sys.argv.index("--preview") + 1])
        audit_and_render_previews(out1, base_dir / "fullfig", require_no_text_on_figs=True)
        audit_and_render_previews(out2, base_dir / "keypoints", require_no_text_on_figs=False)

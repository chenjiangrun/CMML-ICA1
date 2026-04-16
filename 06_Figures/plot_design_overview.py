"""Create a study-design overview figure for the HDAC4-YWHAB modelling study."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "06_Figures" / "Fig1_design_overview"
OUT_PATH = OUT_DIR / "figure1_design_overview.png"
CAPTION_PATH = OUT_DIR / "FIGURE_CAPTION.md"


CORE_VARIANTS = [
    ("WT_11aa", "screening reference", "PLSRAQSSPAS", "#4C78A8"),
    ("S633D_11aa", "WT-like in first pass", "PLSRAQSDPAS", "#F28E2B"),
    ("S633E_11aa", "not improved in first pass", "PLSRAQSEPAS", "#F28E2B"),
    ("P634A_11aa", "most disruptive", "PLSRAQSSAAS", "#E15759"),
]

CONTROL_VARIANTS = [
    ("S633A_11aa", "Control showing that side-chain removal did not weaken model support", "#59A14F"),
    ("S632A_11aa", "Register control for the upstream serine", "#B07AA1"),
    ("S632A_S633A_11aa", "Double-serine removal control", "#9C755F"),
    ("S632A_S633E_11aa", "Test of S633E after removing S632 ambiguity", "#9C755F"),
    ("RmotifA_11aa", "Test of the upstream Arg contribution", "#76B7B2"),
]

LENGTH_NOTE = [
    ("WT_15aa", "HRPLSRAQSSPASAT", "#4C78A8"),
    ("S633E_15aa", "HRPLSRAQSEPASAT", "#F28E2B"),
]


def load_font(size: int) -> ImageFont.ImageFont:
    for candidate in [
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/calibrib.ttf",
        "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


FONT_TITLE = load_font(36)
FONT_SUBTITLE = load_font(20)
FONT_SECTION = load_font(24)
FONT_BODY = load_font(18)
FONT_SMALL = load_font(15)
FONT_PILL = load_font(17)
FONT_BIG = load_font(28)
FONT_MONO = load_font(16)
FONT_HERO = load_font(34)


def rounded_box(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], fill: str, outline: str, radius: int = 24) -> None:
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=2)


def pill(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, fill: str, text_fill: str = "white") -> tuple[int, int, int, int]:
    bbox = draw.textbbox((0, 0), text, font=FONT_PILL)
    width = bbox[2] - bbox[0] + 28
    height = bbox[3] - bbox[1] + 14
    box = (xy[0], xy[1], xy[0] + width, xy[1] + height)
    draw.rounded_rectangle(box, radius=height // 2, fill=fill)
    draw.text((xy[0] + 14, xy[1] + 7), text, fill=text_fill, font=FONT_PILL)
    return box


def draw_wrapped(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    font: ImageFont.ImageFont,
    fill: str,
    max_width: int,
    line_gap: int = 8,
) -> int:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        test = word if not current else f"{current} {word}"
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)

    y = xy[1]
    for line in lines:
        draw.text((xy[0], y), line, fill=fill, font=font)
        bbox = draw.textbbox((0, 0), line, font=font)
        y += (bbox[3] - bbox[1]) + line_gap
    return y


def draw_core_card(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], name: str, verdict: str, seq: str, color: str) -> None:
    rounded_box(draw, box, "#FFFFFF", "#D6DCE8", radius=22)
    x0, y0, x1, y1 = box
    pill(draw, (x0 + 22, y0 + 18), name, color)
    verdict_y = draw_wrapped(
        draw,
        (x0 + 22, y0 + 66),
        verdict,
        FONT_BIG,
        "#111111",
        max_width=(x1 - x0) - 44,
        line_gap=4,
    )
    draw.text((x0 + 22, verdict_y + 10), seq, fill="#2F4B6E", font=FONT_MONO)
    draw.text((x0 + 22, verdict_y + 38), "Matched 11-aa core comparison", fill="#666666", font=FONT_SMALL)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    width, height = 1600, 1230
    img = Image.new("RGB", (width, height), "#ECF2EE")
    draw = ImageDraw.Draw(img)

    rounded_box(draw, (26, 26, width - 26, height - 26), "#FFFFFF", "#D6E1D9", radius=30)
    rounded_box(draw, (40, 40, width - 40, 140), "#F3F8F4", "#D6E1D9", radius=24)
    draw.text((64, 56), "HDAC4-YWHAB modelling overview", fill="#111111", font=FONT_TITLE)
    draw.text(
        (64, 98),
        "Figure 1. Study logic first: test how motif mutations alter the HDAC4-YWHAB complex, then compare true pS633 with phosphomimetic substitutions.",
        fill="#4E5661",
        font=FONT_SUBTITLE,
    )
    pill(draw, (1268, 72), "Study logic", "#234F36")

    left = 64
    right = width - 64
    gap = 22

    rounded_box(draw, (left, 156, right, 272), "#F7FAFD", "#D6DCE8")
    draw.text((90, 176), "Main question", fill="#111111", font=FONT_SECTION)
    y = draw_wrapped(
        draw,
        (90, 214),
        "How do mutations in the HDAC4 629-634 motif alter the predicted YWHAB complex, and do phosphomimetics reproduce true pS633?",
        FONT_BODY,
        "#2B3138",
        max_width=1380,
    )
    draw_wrapped(
        draw,
        (90, y + 6),
        "Approach: compare a matched 11-aa core set, then use controls to test register ambiguity and peptide-length effects.",
        FONT_BODY,
        "#5E6670",
        max_width=1380,
    )

    draw.text((left, 302), "Core 11-aa set", fill="#111111", font=FONT_SECTION)
    draw.text((left + 240, 304), "WT, S633D, S633E and P634A were first compared in a matched window", fill="#5A6B61", font=FONT_BODY)
    card_y0, card_y1 = 336, 546
    total_w = right - left - gap * 3
    card_w = total_w // 4
    for idx, item in enumerate(CORE_VARIANTS):
        x0 = left + idx * (card_w + gap)
        draw_core_card(draw, (x0, card_y0, x0 + card_w, card_y1), *item)
        if idx < 3:
            mid_x = x0 + card_w + gap // 2
            draw.text((mid_x - 8, 430), ">", fill="#9DA9A2", font=FONT_HERO)

    control_box = (left, 578, 1006, 900)
    rounded_box(draw, control_box, "#FAFCFB", "#D6E1D9")
    draw.text((left + 26, 602), "Control checks", fill="#111111", font=FONT_SECTION)
    draw.text((left + 26, 636), "Used to interpret mutation effects rather than replace the core comparison", fill="#5E6670", font=FONT_SMALL)
    y = 676
    for name, purpose, color in CONTROL_VARIANTS:
        pill(draw, (left + 26, y), name, color)
        draw.text((left + 250, y + 8), purpose, fill="#2B3138", font=FONT_BODY)
        y += 50

    side_box = (1030, 578, right, 900)
    rounded_box(draw, side_box, "#FFF8E7", "#E8C96A")
    draw.text((1056, 602), "Length sensitivity", fill="#6E4D00", font=FONT_SECTION)
    y = draw_wrapped(
        draw,
        (1056, 638),
        "The 15-aa comparison showed that peptide window length changed overall confidence, so the final mechanistic comparison stayed with the matched 11-aa set.",
        FONT_BODY,
        "#5E4A1F",
        max_width=430,
    )
    for idx, (name, seq, color) in enumerate(LENGTH_NOTE):
        y0 = y + 18 + idx * 82
        pill(draw, (1056, y0), name, color)
        draw.text((1056, y0 + 46), seq, fill="#5E4A1F", font=FONT_MONO)

    conclusion_box = (left, 936, right, 1132)
    rounded_box(draw, conclusion_box, "#EDF7F0", "#9FCCA9")
    draw.text((left + 28, 964), "Interpretation", fill="#173D22", font=FONT_SECTION)
    interp_y = draw_wrapped(
        draw,
        (left + 28, 1000),
        "Mutation effects separate into two patterns: P634A is disruptive, whereas true phosphorylation cannot be inferred from D or E alone.",
        FONT_BIG,
        "#21452C",
        max_width=right - left - 56,
        line_gap=6,
    )
    draw.text(
        (left + 28, interp_y + 10),
        "S633D and S633E are phosphomimetic tests, not true pS633 models.",
        fill="#345A40",
        font=FONT_BODY,
    )
    draw.text(
        (left + 28, interp_y + 44),
        "AlphaFold or ColabFold outputs were used for model support and interface geometry, then AF3 was used for the final WT versus pS633/D/E/P634A validation.",
        fill="#45614D",
        font=FONT_SMALL,
    )

    img.save(OUT_PATH)

    caption = """# Figure 1 Caption

Figure 1. Study-design overview of the HDAC4 peptide modelling strategy. The matched 11-aa core comparison tested WT, S633D, S633E and P634A to define how motif mutations altered the predicted YWHAB complex. Additional controls, including S633A, S632A, S632A/S633A, S632A/S633E and RmotifA, were used to test side-chain removal, adjacent-serine register ambiguity and upstream motif contribution. A separate 15-aa WT versus S633E comparison was retained only as a peptide-length sensitivity test, because changing peptide length introduced an extra variable into the comparison. Throughout the study, S633D and S633E were interpreted as imperfect phosphomimetic substitutions rather than true phosphoserine models.
"""
    CAPTION_PATH.write_text(caption, encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()

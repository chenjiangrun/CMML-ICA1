from __future__ import annotations

import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = ROOT / "11_AF3_Core11_Validation" / "03_Tables"
OUT = ROOT / "06_Figures" / "Fig2_af3_core11_validation"


def load_font(size: int) -> ImageFont.ImageFont:
    for p in [
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
    ]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


FONT = load_font(15)
FONT_SMALL = load_font(12)
FONT_TITLE = load_font(23)
FONT_PANEL = load_font(44)
FONT_LABEL = load_font(18)
FONT_VALUE = load_font(19)

ORDER = ["WT_11aa_AF3", "pS633_11aa_AF3", "S633D_11aa_AF3", "S633E_11aa_AF3", "P634A_11aa_AF3"]
COMPARE = ["pS633_11aa_AF3", "S633D_11aa_AF3", "S633E_11aa_AF3", "P634A_11aa_AF3"]
COLORS = {
    "WT_11aa_AF3": "#5B84B1",
    "pS633_11aa_AF3": "#3A9A73",
    "S633D_11aa_AF3": "#78A8D2",
    "S633E_11aa_AF3": "#B8944E",
    "P634A_11aa_AF3": "#D65A5A",
}
LABELS = {
    "WT_11aa_AF3": "WT",
    "pS633_11aa_AF3": "pS633",
    "S633D_11aa_AF3": "S633D",
    "S633E_11aa_AF3": "S633E",
    "P634A_11aa_AF3": "P634A",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def f(row: dict[str, str], key: str) -> float:
    return float(row[key])


def model0_rows() -> dict[str, dict[str, str]]:
    rows = read_csv(TABLE_DIR / "af3_core11_model_summary_2026-04-16.csv")
    out = {}
    for row in rows:
        if row["rank"] == "model_0":
            out[row["model"]] = row
    return out


def pocket_rows() -> dict[str, dict[str, str]]:
    rows = read_csv(TABLE_DIR / "af3_core11_rank1_pocket_summary_2026-04-16.csv")
    return {row["model"]: row for row in rows}


def dumbbell_panel(
    title: str,
    subtitle: str,
    value_key: str,
    x_min: float,
    x_max: float,
    out_path: Path,
    better_note: str,
) -> None:
    rows = model0_rows()
    wt = f(rows["WT_11aa_AF3"], value_key)
    width, height = 1040, 720
    margin_l, margin_r, margin_t, margin_b = 240, 60, 110, 72
    plot_w = width - margin_l - margin_r
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 26), title, fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 58), subtitle, fill="#555", font=FONT)
    draw.text((margin_l, 82), better_note, fill="#777", font=FONT_SMALL)

    for i in range(5):
        x = margin_l + int(i * plot_w / 4)
        val = x_min + i * (x_max - x_min) / 4
        draw.line((x, margin_t, x, height - margin_b), fill="#EEEEEE")
        draw.text((x - 16, height - margin_b + 12), f"{val:.1f}", fill="#666", font=FONT_SMALL)

    draw.line((margin_l, margin_t, margin_l, height - margin_b), fill="#222")
    for idx, model in enumerate(COMPARE):
        y = margin_t + 82 + idx * 125
        value = f(rows[model], value_key)
        x_wt = margin_l + int((wt - x_min) / (x_max - x_min) * plot_w)
        x_val = margin_l + int((value - x_min) / (x_max - x_min) * plot_w)
        draw.text((36, y - 10), LABELS[model], fill="#222", font=FONT_LABEL)
        draw.line((x_wt, y, x_val, y), fill="#CFD6DE", width=6)
        draw.ellipse((x_wt - 8, y - 8, x_wt + 8, y + 8), fill="#9AA4B2", outline="#555")
        draw.ellipse((x_val - 10, y - 10, x_val + 10, y + 10), fill=COLORS[model], outline="#333")
        delta = value - wt
        draw.text((min(max(x_wt, x_val) + 24, width - 125), y - 12), f"{delta:+.2f}", fill="#444", font=FONT_VALUE)

    draw.text((margin_l - 4, margin_t + 6), "WT ref", fill="#666", font=FONT_SMALL)
    img.save(out_path)


def ranking_score_panel(out_path: Path) -> None:
    rows = model0_rows()
    width, height = 1040, 720
    margin_l, margin_r, margin_t, margin_b = 140, 60, 110, 90
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    y_min, y_max = 0.60, 0.88
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 26), "AF3 rank-1 ranking score", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 58), "Higher values indicate stronger overall support in the AF3 top model.", fill="#555", font=FONT)

    for i in range(5):
        y = margin_t + plot_h - int(i * plot_h / 4)
        val = y_min + i * (y_max - y_min) / 4
        draw.line((margin_l, y, width - margin_r, y), fill="#EEEEEE")
        draw.text((54, y - 8), f"{val:.2f}", fill="#666", font=FONT_SMALL)
    draw.line((margin_l, margin_t, margin_l, margin_t + plot_h), fill="#222")
    draw.line((margin_l, margin_t + plot_h, width - margin_r, margin_t + plot_h), fill="#222")

    gap = 24
    bar_w = int((plot_w - gap * (len(ORDER) - 1)) / len(ORDER))
    for i, model in enumerate(ORDER):
        value = f(rows[model], "ranking_score")
        x0 = margin_l + i * (bar_w + gap)
        x1 = x0 + bar_w
        y0 = margin_t + plot_h - int((value - y_min) / (y_max - y_min) * plot_h)
        draw.rectangle((x0, y0, x1, margin_t + plot_h), fill=COLORS[model], outline="#333")
        draw.text((x0 + 10, y0 - 24), f"{value:.2f}", fill="#111", font=FONT_VALUE)
        draw.text((x0 + 4, margin_t + plot_h + 16), LABELS[model], fill="#222", font=FONT_SMALL)
    img.save(out_path)


def delta_heat_color(value: float, lo: float, hi: float) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, (value - lo) / (hi - lo)))
    if t < 0.5:
        u = t / 0.5
        return (int(49 + 206 * u), int(130 + 125 * u), int(189 + 66 * u))
    u = (t - 0.5) / 0.5
    return (int(255 - 54 * u), int(255 - 160 * u), int(255 - 170 * u))


def pocket_delta_panel(out_path: Path) -> None:
    rows = pocket_rows()
    cols = ["dist_to_51", "dist_to_62", "dist_to_122", "dist_to_129", "dist_to_130", "dist_to_175"]
    col_labels = ["51", "62", "122", "129", "130", "175"]
    wt = rows["WT_11aa_AF3"]
    width, height = 1040, 720
    margin_l, margin_t = 220, 140
    cell_w, cell_h = 110, 112
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 26), "Pocket-distance change relative to AF3 WT", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 58), "Negative means closer than WT. pS633 shifts toward 62/129/130, unlike D or E.", fill="#555", font=FONT)

    lo, hi = -3.5, 3.5
    for j, label in enumerate(col_labels):
        draw.text((margin_l + j * cell_w + 34, margin_t - 36), label, fill="#222", font=FONT)
    for i, model in enumerate(COMPARE):
        y = margin_t + i * cell_h
        draw.text((44, y + 42), LABELS[model], fill="#222", font=FONT_LABEL)
        for j, key in enumerate(cols):
            delta = f(rows[model], key) - f(wt, key)
            x = margin_l + j * cell_w
            draw.rounded_rectangle((x, y, x + cell_w - 8, y + cell_h - 8), radius=16, fill=delta_heat_color(delta, lo, hi))
            draw.text((x + 22, y + 38), f"{delta:+.1f}", fill="#111", font=FONT_VALUE)

    lx, ly = margin_l + len(cols) * cell_w + 20, margin_t
    for k in range(180):
        val = lo + (hi - lo) * k / 179
        draw.rectangle((lx, ly + 179 - k, lx + 24, ly + 180 - k), fill=delta_heat_color(val, lo, hi))
    draw.rectangle((lx, ly, lx + 24, ly + 180), outline="#333")
    draw.text((lx + 34, ly - 4), f"{hi:+.1f}", fill="#222", font=FONT_SMALL)
    draw.text((lx + 34, ly + 84), "WT", fill="#222", font=FONT_SMALL)
    draw.text((lx + 34, ly + 168), f"{lo:+.1f}", fill="#222", font=FONT_SMALL)
    img.save(out_path)


def compose(out_path: Path) -> None:
    panels = [
        Image.open(OUT / "panel_a_plddt.png"),
        Image.open(OUT / "panel_b_pae.png"),
        Image.open(OUT / "panel_c_ranking_score.png"),
        Image.open(OUT / "panel_d_pocket_delta.png"),
    ]
    labels = ["A", "B", "C", "D"]
    target_w = 1340
    scaled = []
    for panel in panels:
        scale = target_w / panel.size[0]
        scaled.append(panel.resize((target_w, int(panel.size[1] * scale)), Image.Resampling.LANCZOS))
    gap_x, gap_y, margin = 48, 48, 52
    width = margin * 2 + target_w * 2 + gap_x
    height = margin * 2 + scaled[0].size[1] + scaled[2].size[1] + gap_y
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    positions = [
        (margin, margin),
        (margin + target_w + gap_x, margin),
        (margin, margin + scaled[0].size[1] + gap_y),
        (margin + target_w + gap_x, margin + scaled[1].size[1] + gap_y),
    ]
    for label, panel, (x, y) in zip(labels, scaled, positions):
        img.paste(panel, (x, y))
        draw.text((x - 34, y - 16), label, fill="#111", font=FONT_PANEL)
    img.save(out_path)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    dumbbell_panel(
        "AF3 peptide confidence relative to WT",
        "Rank-1 model_0 comparison. Higher pLDDT indicates stronger peptide support.",
        "mean_peptide_plddt",
        50.0,
        67.0,
        OUT / "panel_a_plddt.png",
        "pS633 is not strongest by confidence, but D and E do not reproduce its contact pattern.",
    )
    dumbbell_panel(
        "AF3 inter-chain PAE relative to WT",
        "Rank-1 model_0 comparison. Lower is better.",
        "mean_interchain_pae",
        9.5,
        14.5,
        OUT / "panel_b_pae.png",
        "P634A is clearly worst; S633D gives the lowest uncertainty.",
    )
    ranking_score_panel(OUT / "panel_c_ranking_score.png")
    pocket_delta_panel(OUT / "panel_d_pocket_delta.png")
    compose(OUT / "figure2_af3_core11_validation.png")
    print(OUT / "figure2_af3_core11_validation.png")


if __name__ == "__main__":
    main()

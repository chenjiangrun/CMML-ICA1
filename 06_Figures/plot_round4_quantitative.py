"""Create quantitative figures for HDAC4-YWHAB modeling results.

This script intentionally uses only the Python standard library plus Pillow,
because matplotlib/pandas/numpy are not available in the current environment.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / "05_Round4_Register_and_Motif_Test" / "03_Analysis"
OUT = ROOT / "06_Figures" / "Fig3_quantitative" / "round4_quantitative"

MODEL_ORDER = [
    "WT_11aa",
    "S633A_11aa",
    "S633D_11aa",
    "S633E_11aa",
    "P634A_11aa",
    "S632A_11aa",
    "S632A_S633A_11aa",
    "S632A_S633E_11aa",
    "RmotifA_11aa",
    "WT_15aa",
    "S633E_15aa",
]

CORE_MODEL_ORDER = [
    "WT_11aa",
    "S633D_11aa",
    "S633E_11aa",
    "P634A_11aa",
]
CORE_COMPARE_ORDER = [
    "S633D_11aa",
    "S633E_11aa",
    "P634A_11aa",
]

COLORS = {
    "WT_control": "#4C78A8",
    "phosphosite_loss": "#59A14F",
    "phosphomimetic": "#F28E2B",
    "motif_proline_loss": "#E15759",
    "register_test": "#B07AA1",
    "double_serine_register": "#9C755F",
    "motif_arginine_loss": "#76B7B2",
    "other": "#8C8C8C",
}


def load_font(size: int = 15) -> ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT = load_font(15)
FONT_SMALL = load_font(12)
FONT_TITLE = load_font(22)
FONT_PANEL = load_font(44)
FONT_SUMMARY = load_font(18)

CORE_COLORS = {
    "WT_11aa": "#5A84B1",
    "S633D_11aa": "#7FA6C9",
    "S633E_11aa": "#B8A05A",
    "P634A_11aa": "#D95757",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def f(row: dict[str, str], key: str) -> float:
    try:
        return float(row[key])
    except (KeyError, ValueError):
        return float("nan")


def ordered(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    index = {name: i for i, name in enumerate(MODEL_ORDER)}
    return sorted(rows, key=lambda r: index.get(r["model_id"], 999))


def ordered_core(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    index = {name: i for i, name in enumerate(CORE_MODEL_ORDER)}
    rows = [r for r in rows if r["model_id"] in index]
    return sorted(rows, key=lambda r: index.get(r["model_id"], 999))


def draw_wrapped_label(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, fill: str = "#222") -> None:
    text = text.replace("_11aa", "").replace("_15aa", "_15")
    chunks = text.split("_")
    y = xy[1]
    for chunk in chunks:
        draw.text((xy[0], y), chunk, fill=fill, font=FONT_SMALL)
        y += 13


def bar_chart(
    rows: list[dict[str, str]],
    value_key: str,
    title: str,
    y_label: str,
    out_path: Path,
    y_min: float | None = None,
    y_max: float | None = None,
    lower_is_better: bool = False,
) -> None:
    rows = ordered(rows)
    values = [f(r, value_key) for r in rows]
    y_min = min(values) - 2 if y_min is None else y_min
    y_max = max(values) + 2 if y_max is None else y_max
    if y_max == y_min:
        y_max += 1

    width, height = 1500, 850
    margin_l, margin_r, margin_t, margin_b = 105, 40, 95, 180
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)

    draw.text((margin_l, 28), title, fill="#111", font=FONT_TITLE)
    subtitle = "Lower is better" if lower_is_better else "Higher is better"
    draw.text((margin_l, 58), subtitle, fill="#555", font=FONT)

    for i in range(6):
        y = margin_t + plot_h - int(i * plot_h / 5)
        val = y_min + i * (y_max - y_min) / 5
        draw.line((margin_l, y, width - margin_r, y), fill="#E6E6E6")
        draw.text((12, y - 8), f"{val:.1f}", fill="#555", font=FONT_SMALL)
    draw.line((margin_l, margin_t, margin_l, margin_t + plot_h), fill="#222")
    draw.line((margin_l, margin_t + plot_h, width - margin_r, margin_t + plot_h), fill="#222")
    draw.text((12, margin_t - 32), y_label, fill="#222", font=FONT)

    gap = 14
    bar_w = int((plot_w - gap * (len(rows) - 1)) / len(rows))
    for i, row in enumerate(rows):
        val = f(row, value_key)
        x0 = margin_l + i * (bar_w + gap)
        x1 = x0 + bar_w
        y0 = margin_t + plot_h - int((val - y_min) / (y_max - y_min) * plot_h)
        color = COLORS.get(row.get("mutation_class", "other"), COLORS["other"])
        draw.rectangle((x0, y0, x1, margin_t + plot_h), fill=color, outline="#333")
        draw.text((x0, y0 - 18), f"{val:.1f}", fill="#111", font=FONT_SMALL)
        draw_wrapped_label(draw, (x0 - 2, margin_t + plot_h + 10), row["model_id"])

    img.save(out_path)


def contact_clash_chart(rows: list[dict[str, str]], out_path: Path) -> None:
    rows = ordered(rows)
    width, height = 1500, 900
    margin_l, margin_r, margin_t, margin_b = 105, 50, 95, 190
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 28), "Rank-1 Interface Contacts and Clash-Like Atom Pairs", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 58), "Contacts use <=4 A; clash-like pairs use <=2 A", fill="#555", font=FONT)

    max_v = max(f(r, "contact_atom_pairs_le_4A") for r in rows) + 15
    for i in range(6):
        y = margin_t + plot_h - int(i * plot_h / 5)
        val = i * max_v / 5
        draw.line((margin_l, y, width - margin_r, y), fill="#E6E6E6")
        draw.text((25, y - 8), f"{val:.0f}", fill="#555", font=FONT_SMALL)
    draw.line((margin_l, margin_t, margin_l, margin_t + plot_h), fill="#222")
    draw.line((margin_l, margin_t + plot_h, width - margin_r, margin_t + plot_h), fill="#222")

    gap = 14
    group_w = int((plot_w - gap * (len(rows) - 1)) / len(rows))
    bar_w = max(14, int(group_w * 0.38))
    for i, row in enumerate(rows):
        x = margin_l + i * (group_w + gap)
        contact = f(row, "contact_atom_pairs_le_4A")
        clash = f(row, "clash_atom_pairs_le_2A")
        for j, (val, color) in enumerate([(contact, "#4C78A8"), (clash, "#E15759")]):
            x0 = x + j * (bar_w + 4)
            x1 = x0 + bar_w
            y0 = margin_t + plot_h - int(val / max_v * plot_h)
            draw.rectangle((x0, y0, x1, margin_t + plot_h), fill=color, outline="#333")
            draw.text((x0, y0 - 16), f"{val:.0f}", fill="#111", font=FONT_SMALL)
        draw_wrapped_label(draw, (x - 2, margin_t + plot_h + 10), row["model_id"])

    draw.rectangle((1135, 80, 1155, 100), fill="#4C78A8")
    draw.text((1162, 78), "contact atom pairs", fill="#222", font=FONT)
    draw.rectangle((1135, 108, 1155, 128), fill="#E15759")
    draw.text((1162, 106), "clash-like pairs", fill="#222", font=FONT)
    img.save(out_path)


def heat_color(value: float, lo: float, hi: float) -> tuple[int, int, int]:
    if math.isnan(value):
        return (235, 235, 235)
    t = max(0.0, min(1.0, (value - lo) / (hi - lo)))
    # blue -> white -> red, where close distances are blue.
    if t < 0.5:
        u = t / 0.5
        return (int(59 + 196 * u), int(117 + 138 * u), int(176 + 79 * u))
    u = (t - 0.5) / 0.5
    return (int(255 - 75 * u), int(255 - 176 * u), int(255 - 179 * u))


def distance_heatmap(rows: list[dict[str, str]], out_path: Path) -> None:
    models = [m for m in MODEL_ORDER if any(r["model_id"] == m for r in rows)]
    residues = sorted({int(r["pocket_resseq"]) for r in rows})
    data = {(r["model_id"], int(r["pocket_resseq"])): f(r, "min_distance_to_pocket_residue") for r in rows}
    cell_w, cell_h = 92, 46
    margin_l, margin_t, margin_b = 205, 110, 80
    width = margin_l + cell_w * len(residues) + 230
    height = margin_t + cell_h * len(models) + margin_b
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 30), "Rank-1 Distance from Mutated Motif Position to YWHAB Pocket Residues", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 60), "Blue = closer; red = farther. Distances are minimum heavy-atom distances in A.", fill="#555", font=FONT)

    lo, hi = 1.5, 12.0
    for j, res in enumerate(residues):
        x = margin_l + j * cell_w
        draw.text((x + 20, margin_t - 30), str(res), fill="#222", font=FONT)
    for i, model in enumerate(models):
        y = margin_t + i * cell_h
        draw.text((20, y + 14), model, fill="#222", font=FONT_SMALL)
        for j, res in enumerate(residues):
            x = margin_l + j * cell_w
            val = data.get((model, res), float("nan"))
            draw.rectangle((x, y, x + cell_w, y + cell_h), fill=heat_color(val, lo, hi), outline="#FFFFFF")
            label = "" if math.isnan(val) else f"{val:.1f}"
            draw.text((x + 30, y + 14), label, fill="#111", font=FONT_SMALL)

    # color legend
    lx, ly = margin_l + cell_w * len(residues) + 55, margin_t
    for k in range(160):
        val = lo + (hi - lo) * k / 159
        draw.rectangle((lx, ly + 159 - k, lx + 22, ly + 160 - k), fill=heat_color(val, lo, hi))
    draw.rectangle((lx, ly, lx + 22, ly + 160), outline="#333")
    draw.text((lx + 32, ly - 4), f"{hi:.1f} A", fill="#222", font=FONT_SMALL)
    draw.text((lx + 32, ly + 148), f"{lo:.1f} A", fill="#222", font=FONT_SMALL)
    img.save(out_path)


def rank_line_plot(rows: list[dict[str, str]], out_path: Path) -> None:
    models = [m for m in MODEL_ORDER if any(r["model_id"] == m for r in rows)]
    rank_order = ["rank_001", "rank_002", "rank_003", "rank_004", "rank_005"]
    data = {(r["model_id"], r["rank"]): f(r, "peptide_mean_plddt") for r in rows}
    width, height = 1500, 850
    margin_l, margin_r, margin_t, margin_b = 95, 360, 95, 85
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 28), "Peptide pLDDT Across AlphaFold Ranks", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 58), "Each line is one model; higher peptide pLDDT indicates more confident peptide placement.", fill="#555", font=FONT)

    y_min, y_max = 54, 78
    for i in range(7):
        y = margin_t + plot_h - int(i * plot_h / 6)
        val = y_min + i * (y_max - y_min) / 6
        draw.line((margin_l, y, width - margin_r, y), fill="#E6E6E6")
        draw.text((30, y - 8), f"{val:.0f}", fill="#555", font=FONT_SMALL)
    for j, rank in enumerate(rank_order):
        x = margin_l + int(j * plot_w / (len(rank_order) - 1))
        draw.text((x - 28, margin_t + plot_h + 18), rank[-3:], fill="#222", font=FONT)

    palette = ["#4C78A8", "#59A14F", "#F28E2B", "#E15759", "#B07AA1", "#9C755F", "#76B7B2", "#EDC948", "#8C8C8C", "#AF7AA1", "#FF9DA7"]
    for idx, model in enumerate(models):
        color = palette[idx % len(palette)]
        pts = []
        for j, rank in enumerate(rank_order):
            val = data.get((model, rank), float("nan"))
            if math.isnan(val):
                continue
            x = margin_l + int(j * plot_w / (len(rank_order) - 1))
            y = margin_t + plot_h - int((val - y_min) / (y_max - y_min) * plot_h)
            pts.append((x, y))
        if len(pts) >= 2:
            draw.line(pts, fill=color, width=3)
        for x, y in pts:
            draw.ellipse((x - 5, y - 5, x + 5, y + 5), fill=color, outline="#333")
        ly = margin_t + idx * 28
        draw.line((width - margin_r + 30, ly + 8, width - margin_r + 55, ly + 8), fill=color, width=4)
        draw.text((width - margin_r + 65, ly), model, fill="#222", font=FONT_SMALL)
    img.save(out_path)


def scatter_plot(rows: list[dict[str, str]], out_path: Path) -> None:
    rows = ordered(rows)
    width, height = 1200, 850
    margin_l, margin_r, margin_t, margin_b = 110, 280, 95, 90
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 28), "Peptide pLDDT vs Inter-chain PAE", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 58), "Better models tend toward upper-left: high pLDDT and low inter-chain PAE.", fill="#555", font=FONT)

    x_min, x_max = 8.3, 11.8
    y_min, y_max = 58, 78
    for i in range(6):
        x = margin_l + int(i * plot_w / 5)
        xv = x_min + i * (x_max - x_min) / 5
        draw.line((x, margin_t, x, margin_t + plot_h), fill="#EFEFEF")
        draw.text((x - 16, margin_t + plot_h + 15), f"{xv:.1f}", fill="#555", font=FONT_SMALL)
        y = margin_t + plot_h - int(i * plot_h / 5)
        yv = y_min + i * (y_max - y_min) / 5
        draw.line((margin_l, y, margin_l + plot_w, y), fill="#EFEFEF")
        draw.text((35, y - 8), f"{yv:.0f}", fill="#555", font=FONT_SMALL)
    draw.line((margin_l, margin_t, margin_l, margin_t + plot_h), fill="#222")
    draw.line((margin_l, margin_t + plot_h, margin_l + plot_w, margin_t + plot_h), fill="#222")
    draw.text((margin_l + plot_w // 2 - 70, height - 45), "mean inter-chain PAE", fill="#222", font=FONT)
    draw.text((15, margin_t - 30), "mean peptide pLDDT", fill="#222", font=FONT)

    for row in rows:
        xval = f(row, "mean_all_rank_inter_chain_pae")
        yval = f(row, "mean_all_rank_peptide_plddt")
        x = margin_l + int((xval - x_min) / (x_max - x_min) * plot_w)
        y = margin_t + plot_h - int((yval - y_min) / (y_max - y_min) * plot_h)
        color = COLORS.get(row.get("mutation_class", "other"), COLORS["other"])
        draw.ellipse((x - 8, y - 8, x + 8, y + 8), fill=color, outline="#333")

    for idx, row in enumerate(rows):
        ly = margin_t + idx * 30
        color = COLORS.get(row.get("mutation_class", "other"), COLORS["other"])
        draw.ellipse((margin_l + plot_w + 35, ly, margin_l + plot_w + 51, ly + 16), fill=color, outline="#333")
        draw.text((margin_l + plot_w + 60, ly), row["model_id"], fill="#222", font=FONT_SMALL)
    img.save(out_path)


def crop_white_border(img: Image.Image, pad: int = 16) -> Image.Image:
    """Trim large white margins from generated panels before composing the summary figure."""
    rgb = img.convert("RGB")
    width, height = rgb.size
    pixels = rgb.load()
    left, top = width, height
    right, bottom = 0, 0

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            if (r, g, b) != (255, 255, 255):
                left = min(left, x)
                top = min(top, y)
                right = max(right, x)
                bottom = max(bottom, y)

    if right <= left or bottom <= top:
        return img

    left = max(0, left - pad)
    top = max(0, top - pad)
    right = min(width, right + pad + 1)
    bottom = min(height, bottom + pad + 1)
    return img.crop((left, top, right, bottom))


def compose_summary_figure(out_path: Path) -> None:
    panel_paths = [
        OUT / "fig3a_mean_peptide_plddt.png",
        OUT / "fig3b_mean_interchain_pae.png",
        OUT / "fig3e_key_pocket_distance_heatmap.png",
        OUT / "fig3g_plddt_vs_interchain_pae.png",
    ]
    panels = [crop_white_border(Image.open(path)) for path in panel_paths]
    labels = ["A", "B", "C", "D"]
    target_w = 1360
    scaled: list[Image.Image] = []
    for panel in panels:
        scale = target_w / panel.size[0]
        scaled.append(panel.resize((target_w, int(panel.size[1] * scale)), Image.Resampling.LANCZOS))

    left_h = scaled[0].size[1] + scaled[2].size[1]
    right_h = scaled[1].size[1] + scaled[3].size[1]
    gap_x = 56
    gap_y = 56
    margin = 60
    width = margin * 2 + target_w * 2 + gap_x
    height = margin * 2 + max(left_h, right_h) + gap_y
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
        draw.text((x - 38, y - 20), label, fill="#111", font=FONT_PANEL)

    img.save(out_path)


def focused_bar_panel(
    rows: list[dict[str, str]],
    value_key: str,
    title: str,
    subtitle: str,
    y_range: tuple[float, float],
    out_path: Path,
) -> None:
    rows = ordered_core(rows)
    width, height = 1050, 700
    margin_l, margin_r, margin_t, margin_b = 88, 40, 92, 120
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    y_min, y_max = y_range
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 26), title, fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 56), subtitle, fill="#555", font=FONT)

    for i in range(6):
        y = margin_t + plot_h - int(i * plot_h / 5)
        val = y_min + i * (y_max - y_min) / 5
        draw.line((margin_l, y, width - margin_r, y), fill="#ECECEC")
        draw.text((18, y - 8), f"{val:.1f}", fill="#666", font=FONT_SMALL)
    draw.line((margin_l, margin_t, margin_l, margin_t + plot_h), fill="#222")
    draw.line((margin_l, margin_t + plot_h, width - margin_r, margin_t + plot_h), fill="#222")

    gap = 20
    bar_w = int((plot_w - gap * (len(rows) - 1)) / len(rows))
    for i, row in enumerate(rows):
        value = f(row, value_key)
        x0 = margin_l + i * (bar_w + gap)
        x1 = x0 + bar_w
        y0 = margin_t + plot_h - int((value - y_min) / (y_max - y_min) * plot_h)
        color = CORE_COLORS[row["model_id"]]
        draw.rectangle((x0, y0, x1, margin_t + plot_h), fill=color, outline="#333")
        draw.text((x0 + 10, y0 - 24), f"{value:.1f}", fill="#111", font=FONT)
        label = row["model_id"].replace("_11aa", "")
        draw.text((x0 + 6, margin_t + plot_h + 14), label, fill="#222", font=FONT_SMALL)

    img.save(out_path)


def focused_heatmap_panel(rows: list[dict[str, str]], out_path: Path) -> None:
    rows = [r for r in rows if r["model_id"] in CORE_MODEL_ORDER]
    models = CORE_MODEL_ORDER
    residues = sorted({int(r["pocket_resseq"]) for r in rows})
    data = {(r["model_id"], int(r["pocket_resseq"])): f(r, "min_distance_to_pocket_residue") for r in rows}
    cell_w, cell_h = 108, 72
    margin_l, margin_t, margin_b = 170, 96, 54
    width = margin_l + cell_w * len(residues) + 170
    height = margin_t + cell_h * len(models) + margin_b
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 24), "Core 11-aa pocket-distance map", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 56), "Blue = closer. P634A shows the broadest pocket disengagement.", fill="#555", font=FONT)

    lo, hi = 1.5, 12.0
    for j, res in enumerate(residues):
        x = margin_l + j * cell_w
        draw.text((x + 36, margin_t - 30), str(res), fill="#222", font=FONT)
    for i, model in enumerate(models):
        y = margin_t + i * cell_h
        draw.text((24, y + 24), model.replace("_11aa", ""), fill="#222", font=FONT)
        for j, res in enumerate(residues):
            x = margin_l + j * cell_w
            val = data.get((model, res), float("nan"))
            draw.rectangle((x, y, x + cell_w, y + cell_h), fill=heat_color(val, lo, hi), outline="#FFFFFF")
            draw.text((x + 36, y + 24), "" if math.isnan(val) else f"{val:.1f}", fill="#111", font=FONT_SMALL)

    lx, ly = margin_l + cell_w * len(residues) + 40, margin_t
    for k in range(180):
        val = lo + (hi - lo) * k / 179
        draw.rectangle((lx, ly + 179 - k, lx + 24, ly + 180 - k), fill=heat_color(val, lo, hi))
    draw.rectangle((lx, ly, lx + 24, ly + 180), outline="#333")
    draw.text((lx + 38, ly - 4), f"{hi:.1f} A", fill="#222", font=FONT_SMALL)
    draw.text((lx + 38, ly + 168), f"{lo:.1f} A", fill="#222", font=FONT_SMALL)
    img.save(out_path)


def focused_scatter_panel(rows: list[dict[str, str]], out_path: Path) -> None:
    rows = ordered_core(rows)
    width, height = 1050, 700
    margin_l, margin_r, margin_t, margin_b = 92, 50, 92, 86
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 24), "Core 11-aa summary space", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 56), "Upper-left is better: higher peptide pLDDT and lower inter-chain PAE.", fill="#555", font=FONT)

    x_min, x_max = 8.8, 11.9
    y_min, y_max = 58, 75
    for i in range(6):
        x = margin_l + int(i * plot_w / 5)
        xv = x_min + i * (x_max - x_min) / 5
        draw.line((x, margin_t, x, margin_t + plot_h), fill="#EFEFEF")
        draw.text((x - 14, margin_t + plot_h + 14), f"{xv:.1f}", fill="#666", font=FONT_SMALL)
        y = margin_t + plot_h - int(i * plot_h / 5)
        yv = y_min + i * (y_max - y_min) / 5
        draw.line((margin_l, y, margin_l + plot_w, y), fill="#EFEFEF")
        draw.text((32, y - 8), f"{yv:.0f}", fill="#666", font=FONT_SMALL)
    draw.line((margin_l, margin_t, margin_l, margin_t + plot_h), fill="#222")
    draw.line((margin_l, margin_t + plot_h, margin_l + plot_w, margin_t + plot_h), fill="#222")
    draw.text((margin_l + plot_w // 2 - 70, height - 42), "mean inter-chain PAE", fill="#222", font=FONT)
    draw.text((12, margin_t - 30), "mean peptide pLDDT", fill="#222", font=FONT)

    label_offsets = {
        "WT_11aa": (12, -28),
        "S633D_11aa": (12, -4),
        "S633E_11aa": (12, 14),
        "P634A_11aa": (-118, -10),
    }
    for row in rows:
        xval = f(row, "mean_all_rank_inter_chain_pae")
        yval = f(row, "mean_all_rank_peptide_plddt")
        x = margin_l + int((xval - x_min) / (x_max - x_min) * plot_w)
        y = margin_t + plot_h - int((yval - y_min) / (y_max - y_min) * plot_h)
        color = CORE_COLORS[row["model_id"]]
        draw.ellipse((x - 9, y - 9, x + 9, y + 9), fill=color, outline="#333")
        dx, dy = label_offsets[row["model_id"]]
        draw.text((x + dx, y + dy), row["model_id"].replace("_11aa", ""), fill="#222", font=FONT_SUMMARY)

    img.save(out_path)


def compose_focused_summary(out_path: Path) -> None:
    panel_paths = [
        OUT / "fig_main_a_core_plddt.png",
        OUT / "fig_main_b_core_pae.png",
        OUT / "fig_main_c_core_heatmap.png",
        OUT / "fig_main_d_core_scatter.png",
    ]
    panels = [Image.open(path) for path in panel_paths]
    labels = ["A", "B", "C", "D"]
    target_w = 1360
    scaled = []
    for panel in panels:
        scale = target_w / panel.size[0]
        scaled.append(panel.resize((target_w, int(panel.size[1] * scale)), Image.Resampling.LANCZOS))

    left_h = scaled[0].size[1] + scaled[2].size[1]
    right_h = scaled[1].size[1] + scaled[3].size[1]
    gap_x = 54
    gap_y = 54
    margin = 52
    width = margin * 2 + target_w * 2 + gap_x
    height = margin * 2 + max(left_h, right_h) + gap_y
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
        draw.text((x - 36, y - 20), label, fill="#111", font=FONT_PANEL)

    img.save(out_path)


def by_model(rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    return {row["model_id"]: row for row in rows}


def dumbbell_panel(
    rows: list[dict[str, str]],
    value_key: str,
    title: str,
    subtitle: str,
    x_range: tuple[float, float],
    out_path: Path,
    delta_format: str,
) -> None:
    data = by_model(rows)
    wt = float(data["WT_11aa"][value_key])
    width, height = 1040, 620
    margin_l, margin_r, margin_t, margin_b = 240, 56, 96, 64
    plot_w = width - margin_l - margin_r
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 24), title, fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 56), subtitle, fill="#555", font=FONT)

    x_min, x_max = x_range
    for i in range(5):
        x = margin_l + int(i * plot_w / 4)
        xv = x_min + i * (x_max - x_min) / 4
        draw.line((x, margin_t, x, height - margin_b), fill="#EFEFEF")
        draw.text((x - 14, height - margin_b + 12), f"{xv:.1f}", fill="#666", font=FONT_SMALL)

    draw.line((margin_l, margin_t, margin_l, height - margin_b), fill="#222")
    for idx, model in enumerate(CORE_COMPARE_ORDER):
        y = margin_t + 80 + idx * 136
        label = model.replace("_11aa", "")
        value = float(data[model][value_key])
        x_wt = margin_l + int((wt - x_min) / (x_max - x_min) * plot_w)
        x_val = margin_l + int((value - x_min) / (x_max - x_min) * plot_w)
        draw.text((36, y - 10), label, fill="#222", font=FONT_SUMMARY)
        draw.line((x_wt, y, x_val, y), fill="#C9D1DB", width=6)
        draw.ellipse((x_wt - 8, y - 8, x_wt + 8, y + 8), fill="#9AA4B2", outline="#555")
        draw.ellipse((x_val - 10, y - 10, x_val + 10, y + 10), fill=CORE_COLORS[model], outline="#333")
        delta = value - wt
        delta_x = max(x_wt, x_val) + 28
        delta_x = min(delta_x, width - 110)
        draw.text((delta_x, y - 12), delta_format.format(delta), fill="#444", font=FONT_SUMMARY)

    draw.text((margin_l - 8, margin_t + 8), "WT ref", fill="#666", font=FONT_SMALL)
    draw.text((width - 138, margin_t + 8), "delta", fill="#666", font=FONT_SMALL)
    img.save(out_path)


def rmsd_bar_panel(pose_rows: list[dict[str, str]], out_path: Path) -> None:
    data = by_model(pose_rows)
    width, height = 1040, 620
    margin_l, margin_r, margin_t, margin_b = 240, 56, 96, 72
    plot_w = width - margin_l - margin_r
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 24), "Peptide pose RMSD after YWHAB alignment", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 56), "CA RMSD to WT rank-1 model after aligning chain A. Lower is more WT-like.", fill="#555", font=FONT)
    x_min, x_max = 0.0, 4.6
    for i in range(5):
        x = margin_l + int(i * plot_w / 4)
        xv = x_min + i * (x_max - x_min) / 4
        draw.line((x, margin_t, x, height - margin_b), fill="#EFEFEF")
        draw.text((x - 14, height - margin_b + 12), f"{xv:.1f}", fill="#666", font=FONT_SMALL)

    for idx, model in enumerate(CORE_COMPARE_ORDER):
        y = margin_t + 80 + idx * 136
        value = float(data[model]["aligned_peptide_ca_rmsd_to_reference"])
        x1 = margin_l + int((value - x_min) / (x_max - x_min) * plot_w)
        draw.text((36, y - 10), model.replace("_11aa", ""), fill="#222", font=FONT_SUMMARY)
        draw.rounded_rectangle((margin_l, y - 18, x1, y + 18), radius=12, fill=CORE_COLORS[model])
        draw.text((x1 + 12, y - 12), f"{value:.2f} A", fill="#333", font=FONT_SUMMARY)
    img.save(out_path)


def delta_heat_color(value: float, lo: float, hi: float) -> tuple[int, int, int]:
    if math.isnan(value):
        return (240, 240, 240)
    t = max(0.0, min(1.0, (value - lo) / (hi - lo)))
    if t < 0.5:
        u = t / 0.5
        return (int(49 + 206 * u), int(130 + 125 * u), int(189 + 66 * u))
    u = (t - 0.5) / 0.5
    return (int(255 - 54 * u), int(255 - 160 * u), int(255 - 170 * u))


def pocket_delta_heatmap(distance_rows: list[dict[str, str]], out_path: Path) -> None:
    data = {}
    for row in distance_rows:
        if row["model_id"] in CORE_MODEL_ORDER:
            data[(row["model_id"], int(row["pocket_resseq"]))] = float(row["min_distance_to_pocket_residue"])
    cols = [51, 122, 130, 175, 226]
    width, height = 1040, 620
    margin_l, margin_t = 240, 118
    cell_w, cell_h = 110, 110
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw.text((margin_l, 24), "Pocket-distance change relative to WT", fill="#111", font=FONT_TITLE)
    draw.text((margin_l, 56), "Negative values mean closer than WT; positive values mean farther than WT.", fill="#555", font=FONT)
    wt = {col: data[("WT_11aa", col)] for col in cols}
    lo, hi = -3.0, 3.0

    for j, col in enumerate(cols):
        x = margin_l + j * cell_w
        draw.text((x + 30, margin_t - 34), str(col), fill="#222", font=FONT)
    for i, model in enumerate(CORE_COMPARE_ORDER):
        y = margin_t + i * cell_h
        draw.text((36, y + 42), model.replace("_11aa", ""), fill="#222", font=FONT_SUMMARY)
        for j, col in enumerate(cols):
            x = margin_l + j * cell_w
            delta = data[(model, col)] - wt[col]
            draw.rounded_rectangle((x, y, x + cell_w - 6, y + cell_h - 6), radius=18, fill=delta_heat_color(delta, lo, hi))
            draw.text((x + 22, y + 36), f"{delta:+.1f}", fill="#111", font=FONT_SUMMARY)

    lx, ly = margin_l + len(cols) * cell_w + 36, margin_t
    for k in range(180):
        val = lo + (hi - lo) * k / 179
        draw.rectangle((lx, ly + 179 - k, lx + 24, ly + 180 - k), fill=delta_heat_color(val, lo, hi))
    draw.rectangle((lx, ly, lx + 24, ly + 180), outline="#333")
    draw.text((lx + 38, ly - 4), f"{hi:+.1f} A", fill="#222", font=FONT_SMALL)
    draw.text((lx + 38, ly + 84), "WT", fill="#222", font=FONT_SMALL)
    draw.text((lx + 38, ly + 168), f"{lo:+.1f} A", fill="#222", font=FONT_SMALL)
    img.save(out_path)


def compose_main_story_figure(out_path: Path) -> None:
    panel_paths = [
        OUT / "fig_main_story_a_plddt.png",
        OUT / "fig_main_story_b_pae.png",
        OUT / "fig_main_story_c_rmsd.png",
        OUT / "fig_main_story_d_pocket_delta.png",
    ]
    panels = [Image.open(path) for path in panel_paths]
    labels = ["A", "B", "C", "D"]
    target_w = 1360
    scaled = []
    for panel in panels:
        scale = target_w / panel.size[0]
        scaled.append(panel.resize((target_w, int(panel.size[1] * scale)), Image.Resampling.LANCZOS))
    gap_x = 50
    gap_y = 46
    margin = 48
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
        draw.text((x - 34, y - 18), label, fill="#111", font=FONT_PANEL)
    img.save(out_path)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    model_rows = read_csv(ANALYSIS / "model_level_summary_for_plotting.csv")
    interface_rows = read_csv(ANALYSIS / "rank1_interface_summary.csv")
    distance_rows = read_csv(ANALYSIS / "rank1_key_pocket_distances.csv")
    rank_rows = read_csv(ANALYSIS / "all_rank_confidence_summary.csv")
    pose_rows = read_csv(ANALYSIS / "rank1_pose_rmsd_summary.csv")

    bar_chart(
        model_rows,
        "mean_all_rank_peptide_plddt",
        "Mean Peptide pLDDT Across Five AlphaFold Ranks",
        "pLDDT",
        OUT / "fig3a_mean_peptide_plddt.png",
        y_min=55,
        y_max=78,
    )
    bar_chart(
        model_rows,
        "mean_all_rank_inter_chain_pae",
        "Mean Inter-chain PAE Across Five AlphaFold Ranks",
        "PAE",
        OUT / "fig3b_mean_interchain_pae.png",
        y_min=8,
        y_max=12.5,
        lower_is_better=True,
    )
    bar_chart(
        model_rows,
        "rank1_peptide_pocket_com_dist",
        "Rank-1 Peptide to YWHAB Pocket Center Distance",
        "Distance (A)",
        OUT / "fig3c_rank1_com_distance.png",
        y_min=2,
        y_max=7,
        lower_is_better=True,
    )
    contact_clash_chart(interface_rows, OUT / "fig3d_contacts_and_clashes.png")
    distance_heatmap(distance_rows, OUT / "fig3e_key_pocket_distance_heatmap.png")
    rank_line_plot(rank_rows, OUT / "fig3f_rankwise_peptide_plddt.png")
    scatter_plot(model_rows, OUT / "fig3g_plddt_vs_interchain_pae.png")
    compose_summary_figure(OUT / "figure2_quantitative_full_2x2.png")
    focused_bar_panel(
        model_rows,
        "mean_all_rank_peptide_plddt",
        "Core 11-aa peptide confidence",
        "WT, S633D, S633E and P634A capture the main comparison.",
        (58, 75),
        OUT / "fig_main_a_core_plddt.png",
    )
    focused_bar_panel(
        model_rows,
        "mean_all_rank_inter_chain_pae",
        "Core 11-aa inter-chain PAE",
        "Lower is better. P634A is the least supported among the core variants.",
        (8.5, 12.0),
        OUT / "fig_main_b_core_pae.png",
    )
    focused_heatmap_panel(distance_rows, OUT / "fig_main_c_core_heatmap.png")
    focused_scatter_panel(model_rows, OUT / "fig_main_d_core_scatter.png")
    compose_focused_summary(OUT / "figure2_quantitative_focus_old.png")
    dumbbell_panel(
        model_rows,
        "mean_all_rank_peptide_plddt",
        "Peptide confidence relative to WT",
        "Gray dot = WT baseline. Lower values indicate weaker peptide support.",
        (58.0, 75.0),
        OUT / "fig_main_story_a_plddt.png",
        "{:+.1f}",
    )
    dumbbell_panel(
        model_rows,
        "mean_all_rank_inter_chain_pae",
        "Interface uncertainty relative to WT",
        "Gray dot = WT baseline. Higher values indicate weaker relative placement.",
        (8.8, 11.8),
        OUT / "fig_main_story_b_pae.png",
        "{:+.1f}",
    )
    rmsd_bar_panel(pose_rows, OUT / "fig_main_story_c_rmsd.png")
    pocket_delta_heatmap(distance_rows, OUT / "fig_main_story_d_pocket_delta.png")
    compose_main_story_figure(OUT / "figure2_quantitative_summary_2x2.png")

    print(f"Wrote figures to {OUT}")


if __name__ == "__main__":
    main()

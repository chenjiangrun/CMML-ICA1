from __future__ import annotations

import html
import re
from pathlib import Path

from docx import Document
from docx.shared import Inches


ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / "08_Report"


def parse_markdown(md_path: Path) -> list[tuple[str, str]]:
    text = md_path.read_text(encoding="utf-8").strip()
    blocks: list[tuple[str, str]] = []
    for chunk in re.split(r"\n\s*\n", text):
        block = chunk.strip()
        if not block:
            continue
        if block.startswith("# "):
            blocks.append(("h1", block[2:].strip()))
        elif block.startswith("## "):
            blocks.append(("h2", block[3:].strip()))
        elif block.startswith("!["):
            match = re.match(r"!\[(.*?)\]\((.*?)\)", block)
            if match:
                blocks.append(("image", match.group(2)))
        elif block.startswith("- "):
            for line in block.splitlines():
                if line.startswith("- "):
                    blocks.append(("bullet", line[2:].strip()))
        else:
            blocks.append(("p", block.replace("\n", " ").strip()))
    return blocks


def inline_format_runs(paragraph, text: str) -> None:
    parts = re.split(r"(\*\*.*?\*\*)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        else:
            paragraph.add_run(part)


def export_docx(md_path: Path, out_path: Path) -> None:
    blocks = parse_markdown(md_path)
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

    for kind, content in blocks:
        if kind == "h1":
            doc.add_heading(content, level=0)
        elif kind == "h2":
            doc.add_heading(content, level=1)
        elif kind == "p":
            p = doc.add_paragraph()
            inline_format_runs(p, content)
        elif kind == "bullet":
            p = doc.add_paragraph(style="List Bullet")
            inline_format_runs(p, content)
        elif kind == "image":
            img_path = (md_path.parent / content).resolve()
            if img_path.exists():
                doc.add_picture(str(img_path), width=Inches(6.4))
    doc.save(out_path)


def export_html(md_path: Path, out_path: Path) -> None:
    blocks = parse_markdown(md_path)
    lines = [
        "<!doctype html>",
        "<html><head><meta charset='utf-8'>",
        "<style>",
        "body{font-family:Calibri,Arial,sans-serif;max-width:900px;margin:24px auto;line-height:1.5;color:#111;}",
        "h1{font-size:24px;} h2{font-size:18px;margin-top:20px;} p{margin:10px 0;} img{max-width:100%;display:block;margin:14px auto;} .caption{font-size:14px;color:#333;}",
        "</style></head><body>",
    ]
    for kind, content in blocks:
        if kind == "h1":
            lines.append(f"<h1>{html.escape(content)}</h1>")
        elif kind == "h2":
            lines.append(f"<h2>{html.escape(content)}</h2>")
        elif kind == "p":
            safe = html.escape(content)
            safe = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", safe)
            klass = " class='caption'" if content.startswith("**Figure ") else ""
            lines.append(f"<p{klass}>{safe}</p>")
        elif kind == "bullet":
            lines.append(f"<p>&bull; {html.escape(content)}</p>")
        elif kind == "image":
            lines.append(f"<img src='{html.escape(content)}' alt='figure'>")
    lines.append("</body></html>")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    report_md = REPORT_DIR / "MAIN_REPORT_FINAL_SUBMISSION.md"
    supporting_md = REPORT_DIR / "SUPPORTING_MATERIALS.md"

    export_docx(report_md, REPORT_DIR / "MAIN_REPORT_FINAL_SUBMISSION.docx")
    export_html(report_md, REPORT_DIR / "MAIN_REPORT_FINAL_SUBMISSION.html")
    export_docx(supporting_md, REPORT_DIR / "SUPPORTING_MATERIALS.docx")


if __name__ == "__main__":
    main()

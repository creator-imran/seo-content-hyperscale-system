#!/usr/bin/env python3
"""
make_docx.py - render a finished article (markdown + front-matter) into the branded,
publish-ready DOCX deliverable, using the active brand's 15_format.json.

    python scripts/make_docx.py article.md --brand <slug> [--out <dir>]

Article markdown contract:
  - optional front-matter block at the top:
        ---
        h1: The Article Title
        seo_title: ...
        meta_description: ...
        slug: my-article-slug
        cta_text: Explore our comprehensive guide to ...
        cta_url: https://...
        ---
  - body: H1/H2/H3 headings, paragraphs, **bold**, bullet lists, pipe tables
  - optional trailing sections "## QA pass summary" and "## SEO keywords used"
    (rendered as styled tables/blocks at the end, outside the article body)

Requires: python-docx  (pip install python-docx)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

try:
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("[x] python-docx is required:  pip install python-docx")
    sys.exit(2)

CONFIG_ROOT = os.path.join(os.path.expanduser("~"), ".config", "content-hyperscale")


def rgb(hexstr: str) -> RGBColor:
    return RGBColor.from_string(hexstr.lstrip("#").upper())


def shade(paragraph, hexstr: str) -> None:
    """Apply a background fill to a paragraph."""
    pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), hexstr.lstrip("#").upper())
    pr.append(shd)


def parse_front_matter(text: str):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for ln in text[3:end].strip().splitlines():
                if ":" in ln:
                    k, _, v = ln.partition(":")
                    meta[k.strip()] = v.strip()
            text = text[end + 4:]
    return meta, text.lstrip("\n")


def add_runs(paragraph, text: str, font: str, size: float, color: RGBColor):
    """Add text with **bold** segments and inline [links](url) flattened to text."""
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", text)
    for i, seg in enumerate(re.split(r"\*\*", text)):
        if not seg:
            continue
        run = paragraph.add_run(seg)
        run.font.name = font
        run.font.size = Pt(size)
        run.font.color.rgb = color
        run.bold = (i % 2 == 1)


def render(article_path: str, brand_slug: str, out_dir: str) -> str:
    bdir = os.path.join(CONFIG_ROOT, "brands", brand_slug)
    fmt_path = os.path.join(bdir, "15_format.json")
    if not os.path.exists(fmt_path):
        print(f"[x] brand '{brand_slug}' has no 15_format.json - run build_brand.py first")
        sys.exit(1)
    fmt = json.load(open(fmt_path, encoding="utf-8"))
    C = fmt["colors"]
    font = fmt.get("font", "Calibri")
    typ = fmt["typography"]

    raw = open(article_path, encoding="utf-8", errors="replace").read()
    meta, body = parse_front_matter(raw)

    doc = Document()
    sec = doc.sections[0]
    m = fmt.get("page_margins_cm", {})
    sec.top_margin = Cm(m.get("top", 2.0))
    sec.bottom_margin = Cm(m.get("bottom", 2.0))
    sec.left_margin = Cm(m.get("left", 2.5))
    sec.right_margin = Cm(m.get("right", 2.5))

    def colored(name):  # resolve "primary" -> hex
        return C.get(C_KEYMAP.get(name, name), C.get(name, "#000000")) if False else C[name] if name in C else name
    C_KEYMAP = {}

    # 1) banner
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_runs(p, fmt["banner_text"], font, typ["banner"]["size"], rgb(C["white"]))
    for run in p.runs:
        run.bold = True
    shade(p, C["primary"])

    # 2) meta block
    for label, key in (("H1 TITLE", "h1"), ("SEO TITLE", "seo_title"),
                       ("META DESCRIPTION", "meta_description"), ("URL SLUG", "slug")):
        if meta.get(key):
            p = doc.add_paragraph()
            lab = p.add_run(f"{label}:  ")
            lab.font.name = font
            lab.font.size = Pt(10)
            lab.bold = True
            lab.font.color.rgb = rgb(C["accent"])
            val = p.add_run(meta[key])
            val.font.name = font
            val.font.size = Pt(10)
            val.font.color.rgb = rgb("#444444")
            shade(p, C["neutral_fill"])

    doc.add_paragraph()

    # 3) article body
    lines = body.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("|"):  # table block
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                t = doc.add_table(rows=len(rows), cols=len(rows[0]))
                t.style = "Table Grid"
                for r, row in enumerate(rows):
                    for c_i, cell in enumerate(row[:len(rows[0])]):
                        para = t.cell(r, c_i).paragraphs[0]
                        add_runs(para, cell, font, 9.5,
                                 rgb(C["white"]) if r == 0 else rgb(C["body"]))
                        if r == 0:
                            for run in para.runs:
                                run.bold = True
                            sh = OxmlElement("w:shd")
                            sh.set(qn("w:val"), "clear")
                            sh.set(qn("w:fill"), C["primary"].lstrip("#").upper())
                            t.cell(r, c_i)._tc.get_or_add_tcPr().append(sh)
                doc.add_paragraph()
            continue
        m_h = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m_h:
            level = len(m_h.group(1))
            spec = typ.get(f"h{min(level, 3)}", typ["h3"])
            p = doc.add_paragraph()
            add_runs(p, m_h.group(2), font, spec["size"], rgb(C[spec["color"]]))
            for run in p.runs:
                run.bold = spec.get("bold", True)
            i += 1
            continue
        if re.match(r"^\s*[-*]\s+", ln):
            p = doc.add_paragraph(style="List Bullet")
            add_runs(p, re.sub(r"^\s*[-*]\s+", "", ln), font, typ["body"]["size"], rgb(C["body"]))
            i += 1
            continue
        if re.match(r"^\s*\d+\.\s+", ln):
            p = doc.add_paragraph(style="List Number")
            add_runs(p, re.sub(r"^\s*\d+\.\s+", "", ln), font, typ["body"]["size"], rgb(C["body"]))
            i += 1
            continue
        # paragraph (merge soft-wrapped lines)
        para_lines = [ln]
        while i + 1 < len(lines) and lines[i + 1].strip() and not re.match(
                r"^(#{1,4}\s|\||\s*[-*]\s|\s*\d+\.\s)", lines[i + 1]):
            i += 1
            para_lines.append(lines[i].rstrip())
        p = doc.add_paragraph()
        add_runs(p, " ".join(para_lines), font, typ["body"]["size"], rgb(C["body"]))
        i += 1

    # 4) CTA box
    if meta.get("cta_text"):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_runs(p, meta["cta_text"], font, 11, rgb(C["white"]))
        for run in p.runs:
            run.bold = True
        if meta.get("cta_url"):
            u = p.add_run("   " + meta["cta_url"])
            u.font.name = font
            u.font.size = Pt(10)
            u.font.color.rgb = rgb(C["accent"])
        shade(p, C["primary"])

    base = meta.get("slug") or os.path.splitext(os.path.basename(article_path))[0]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"{base}.docx")
    doc.save(out_path)
    print(f"[+] DOCX written: {out_path}")
    return out_path


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Render a branded publish-ready DOCX")
    ap.add_argument("article")
    ap.add_argument("--brand", required=True)
    ap.add_argument("--out", default=".")
    args = ap.parse_args()
    render(args.article, args.brand, args.out)

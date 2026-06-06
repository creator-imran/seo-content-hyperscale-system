#!/usr/bin/env python3
"""
port_from_source.py - re-runnable port of a source editorial corpus into the generic
engine. Replaces the source brand's identity with {{TOKENS}} and fixes known defects
(em-dash title formulas) in transit.

The source corpus and the brand-name mapping are PRIVATE to the operator - they are
supplied at run time and never committed to this repository. Create a local mapping
file (gitignored), e.g. `port-map.local.json`:

    {
      "publication_name": "Original Publication Name",
      "parent_company": "Original Parent Co",
      "brand_name": "OriginalBrand"
    }

Usage:
    python tools/port_from_source.py --source <dir-with-source-docs> --map port-map.local.json
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINE = os.path.join(HERE, "engine")

ENGINE_DOCS = [
    "01_Master_Ground_Rules_Framework.md",
    "02_Writer_Style_Tone_Voice_Guide.md",
    "03_SEO_AEO_Technical_Optimization_Handbook.md",
    "05_Pre_Publication_Quality_Checklist.md",
    "06_Blog_Article_Template_Structure_Guide.md",
    "07_ToFU_Article_Template.md",
    "08_MoFU_Article_Template.md",
    "09_BoFU_Article_Template.md",
    "10_Human_Writing_Anti_AI_Detection_Guide.md",
    "11_Knowledge_Base_Development_Process.md",
    "12_Blog_Outline_Template.md",
    "14_SEO_Keywords_Used_Table_Template.md",
]

# audit defect fix: title formulas must not prescribe em-dashes (banned in articles)
TITLE_FORMULA_FIX = (re.compile(r"(?m)^(- \[[^\]\n]+\][^—\n]*) — "), r"\1. ")


def build_subs(mapping: dict):
    """Most-specific-first brand substitutions from the private mapping file."""
    brand = re.escape(mapping["brand_name"])
    subs = [
        (re.compile(re.escape(mapping["publication_name"])), "{{PUBLICATION_NAME}}"),
        (re.compile(re.escape(mapping["parent_company"])), "{{PARENT_COMPANY}}"),
        (re.compile(brand + r"['’]s"), "{{BRAND_NAME}}'s"),
        (re.compile(brand), "{{BRAND_NAME}}"),
        (re.compile(r"(?:the )?(?:\d+|eight|nine|ten) (?:{{BRAND_NAME}} )?(?:enterprise )?service areas"),
         "{{BRAND_NAME}}'s defined service areas"),
    ]
    return subs


def port(source_dir: str, mapping: dict) -> int:
    os.makedirs(ENGINE, exist_ok=True)
    subs = build_subs(mapping)
    brand_pat = re.compile(re.escape(mapping["brand_name"]))
    ported, missing, residual = 0, [], []
    for name in ENGINE_DOCS:
        src = os.path.join(source_dir, name)
        if not os.path.exists(src):
            missing.append(name)
            continue
        text = open(src, encoding="utf-8").read()
        for pat, rep in subs:
            text = pat.sub(rep, text)
        text = TITLE_FORMULA_FIX[0].sub(TITLE_FORMULA_FIX[1], text)
        header = ("<!-- ENGINE DOC - brand-agnostic. {{TOKENS}} are filled per brand by "
                  "generator/build_brand.py. Topical examples are illustrative only. -->\n\n")
        with open(os.path.join(ENGINE, name), "w", encoding="utf-8") as f:
            f.write(header + text)
        if brand_pat.search(text):
            residual.append(name)
        ported += 1
        print(f"  [+] {name}")
    if missing:
        print(f"  [!] missing in source: {missing}")
    print(f"ported {ported}/{len(ENGINE_DOCS)} engine docs -> engine/")
    if residual:
        print(f"  [!] RESIDUAL source-brand mentions in: {residual} - fix manually")
        return 1
    print("  [+] zero residual source-brand mentions")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, help="directory containing the source editorial docs")
    ap.add_argument("--map", required=True, help="private JSON mapping file (gitignored)")
    args = ap.parse_args()
    with open(args.map, encoding="utf-8") as fh:
        m = json.load(fh)
    for key in ("publication_name", "parent_company", "brand_name"):
        if not m.get(key):
            print(f"[x] mapping file missing '{key}'")
            sys.exit(2)
    sys.exit(port(args.source, m))

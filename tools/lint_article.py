#!/usr/bin/env python3
"""
lint_article.py - deterministic enforcement of the editorial hard rules.

The engine's QA checklist (engine/05) is thorough but prompt-executed; this linter is
the machine gate that cannot be charmed. It encodes every mechanically-checkable hard
rule from engine docs 01/03/05/10. FAIL = the article does not ship.

    python tools/lint_article.py article.md [--keyword "primary keyword"] [--brand <slug>] [--json]

Checks (FAIL level):
  - em-dashes anywhere
  - colons in body prose (URLs, table rows, front-matter exempt)
  - banned marketing vocabulary (engine 01 list + brand extras)
  - vague qualifiers (typically/generally/often/usually)
  - citation artifacts ([^...], name+1 strings, [cite:...])
  - primary-keyword density > 2.5% (when --keyword given)
Checks (WARN level):
  - intro window: 150-180 words before the first H2; keyword in first 15 words
  - no AEO-shaped paragraph (40-60 words directly under a heading)
  - "Despite ... challenges" formula; Additionally/Furthermore/Moreover sentence openers
  - significance-inflation words (pivotal, crucial, testament, underscores...)
  - title-case headings; en-dashes; passive-voice heuristic count
Exit: 0 = PASS/WARN, 1 = FAIL, 2 = usage error.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

BANNED_CORE = [
    "leverage", "synergies", "paradigm shift", "disruptive innovation",
    "digital transformation journey", "best-in-class", "world-class",
    "cutting-edge", "next-generation", "drive results", "deliver value",
    "enable success", "revolutionize", "game-changing", "seamlessly",
]
VAGUE = ["typically", "generally", "often", "usually"]
SIGNIFICANCE = ["pivotal", "crucial", "underscores", "testament", "indelible",
                "vibrant", "rich tapestry", "nestled", "boasts", "groundbreaking",
                "renowned", "fostering", "cultivating", "resonating with"]
CONNECTOR_OPENERS = re.compile(r"(?m)^(Additionally|Furthermore|Moreover),")
DESPITE = re.compile(r"(?i)\bdespite (its|these|the)\b.{0,80}\bchallenges\b")
ARTIFACTS = [
    (re.compile(r"\[\^[\w_]+\]"), "footnote marker [^...]"),
    (re.compile(r"\[cite[:\w]*\]"), "[cite:] marker"),
    (re.compile(r"\b[a-z][a-z0-9.]{3,}\+\d\b"), "search-citation artifact (name+1)"),
]
PASSIVE = re.compile(r"\b(?:is|are|was|were|been|being|be)\s+\w+ed\b", re.I)


def _body_lines(text: str):
    """Prose lines only: skip headings, tables, code fences, blockquotes, link-ref defs."""
    in_code = False
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        if s.startswith(("#", "|", ">", "[", "---", "***")):
            continue
        yield ln


def _strip_urls(s: str) -> str:
    return re.sub(r"https?://\S+|\[[^\]]*\]\([^)]*\)", " ", s)


def strip_front_matter(text: str) -> str:
    """Front-matter (h1/seo_title/slug/cta...) is delivery metadata, not article body."""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def lint(path: str, keyword: str | None, brand_slug: str | None):
    text = strip_front_matter(open(path, encoding="utf-8", errors="replace").read())
    fails, warns = [], []
    body = "\n".join(_body_lines(text))
    body_no_urls = _strip_urls(body)
    words = re.findall(r"\b[\w''-]+\b", body)
    total_words = max(len(words), 1)

    # brand extra banned terms
    banned = list(BANNED_CORE)
    if brand_slug:
        bp = os.path.join(os.path.expanduser("~"), ".config", "content-hyperscale",
                          "brands", brand_slug, "brand-profile.json")
        try:
            extra = json.load(open(bp, encoding="utf-8")).get("voice", {}).get("extra_banned_terms", [])
            banned += [t for t in extra if t]
        except (OSError, json.JSONDecodeError):
            warns.append(f"could not read brand profile for '{brand_slug}' (extra banned terms skipped)")

    # FAIL checks -----------------------------------------------------------
    em = text.count("—")
    if em:
        fails.append(f"{em} em-dash(es) found (hard ban, anywhere in the article)")
    colon_hits = [ln.strip()[:70] for ln in _body_lines(text)
                  if ":" in _strip_urls(ln)]
    if colon_hits:
        fails.append(f"colon(s) in body prose on {len(colon_hits)} line(s), e.g. \"{colon_hits[0]}...\"")
    for term in banned:
        n = len(re.findall(r"(?i)(?<![\w-])" + re.escape(term) + r"(?![\w-])", body_no_urls))
        if n:
            fails.append(f"banned term \"{term}\" x{n}")
    for q in VAGUE:
        n = len(re.findall(r"(?i)\b" + q + r"\b", body_no_urls))
        if n:
            fails.append(f"vague qualifier \"{q}\" x{n}")
    for pat, label in ARTIFACTS:
        hits = pat.findall(body)
        if hits:
            fails.append(f"citation artifact: {label} x{len(hits)} (e.g. {hits[0]})")
    if keyword:
        n = len(re.findall(re.escape(keyword.lower()), body.lower()))
        # density = occurrences / total words (engine 14 spec) - phrase length NOT multiplied
        density = 100.0 * n / total_words
        if density > 2.5:
            fails.append(f"primary keyword density {density:.2f}% (> 2.5% = over-optimised)")
        elif n == 0:
            fails.append("primary keyword does not appear in the article at all")

    # WARN checks -----------------------------------------------------------
    first_h2 = re.search(r"(?m)^##\s", text)
    intro = text[:first_h2.start()] if first_h2 else text
    intro_prose = "\n".join(_body_lines(intro))
    intro_words = re.findall(r"\b[\w''-]+\b", intro_prose)
    if first_h2:
        if not 150 <= len(intro_words) <= 180:
            warns.append(f"introduction is {len(intro_words)} words (target 150-180)")
        if keyword and keyword.lower() not in " ".join(intro_words[:15]).lower():
            warns.append("primary keyword not within the first 15 words of the introduction")
    else:
        warns.append("no H2 sections found - cannot evaluate introduction window")

    # AEO-shaped paragraph: 40-60 words directly after any heading
    aeo_found = False
    blocks = re.split(r"(?m)^(#{1,4}\s.*)$", text)
    for i in range(1, len(blocks) - 1, 2):
        first_para = next((p for p in blocks[i + 1].split("\n\n") if p.strip()
                           and not p.strip().startswith(("|", ">", "-", "*", "#"))), "")
        n = len(re.findall(r"\b[\w''-]+\b", first_para))
        if 40 <= n <= 60:
            aeo_found = True
            break
    if not aeo_found:
        warns.append("no AEO-extractable paragraph found (40-60 words directly under a heading)")

    if DESPITE.search(body):
        warns.append("\"Despite ... challenges\" formula detected (AI-pattern)")
    n = len(CONNECTOR_OPENERS.findall(body))
    if n:
        warns.append(f"sentence-opening Additionally/Furthermore/Moreover x{n} (AI-pattern)")
    for term in SIGNIFICANCE:
        c = len(re.findall(r"(?i)\b" + re.escape(term) + r"\b", body_no_urls))
        if c:
            warns.append(f"significance-inflation word \"{term}\" x{c}")
    headings = re.findall(r"(?m)^#{2,4}\s+(.+)$", text)
    tc = [h for h in headings
          if len(h.split()) >= 4
          and sum(1 for w in h.split() if w[:1].isupper()) / len(h.split()) > 0.8]
    if tc:
        warns.append(f"{len(tc)} heading(s) in title case (sentence case required), e.g. \"{tc[0][:50]}\"")
    en = body.count("–")
    if en:
        warns.append(f"{en} en-dash(es) - allowed only in numeric ranges; verify")
    pv = len(PASSIVE.findall(body_no_urls))
    if pv > 3:
        warns.append(f"~{pv} possible passive-voice constructions (heuristic) - review")

    return fails, warns, total_words


def main():
    ap = argparse.ArgumentParser(description="Lint an article against the editorial hard rules")
    ap.add_argument("article")
    ap.add_argument("--keyword", help="primary keyword (enables density + placement checks)")
    ap.add_argument("--brand", help="brand slug (adds the brand's extra banned terms)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if not os.path.exists(args.article):
        print(f"[x] no such file: {args.article}")
        return 2
    fails, warns, total = lint(args.article, args.keyword, args.brand)
    status = "FAIL" if fails else ("WARN" if warns else "PASS")
    if args.json:
        print(json.dumps({"status": status, "words": total, "fails": fails, "warns": warns}, indent=2))
    else:
        print(f"[{status}] {os.path.basename(args.article)} ({total} words)")
        for f in fails:
            print(f"  FAIL  {f}")
        for w in warns:
            print(f"  warn  {w}")
        if status == "FAIL":
            print("  -> does NOT ship. Fix and re-lint.")
        elif status == "PASS":
            print("  clean against all machine-checkable hard rules")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

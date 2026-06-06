#!/usr/bin/env python3
"""
CI test suite for the SEO Content Hyperscale System. Stdlib only, offline.
Covers: engine doc integrity, generator validation + outputs, linter ground truths,
brand manager. Exits non-zero on any failure.

    python tests/test_system.py
"""
import importlib.util
import json
import os
import re
import shutil
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = {"pass": 0, "fail": 0, "fails": []}


def check(name, cond):
    if cond:
        RESULTS["pass"] += 1
    else:
        RESULTS["fail"] += 1
        RESULTS["fails"].append(name)
        print(f"  [FAIL] {name}")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


print("=== ENGINE DOCS: integrity ===")
ENGINE = os.path.join(REPO, "engine")
docs = sorted(f for f in os.listdir(ENGINE) if f.endswith(".md"))
check("12 engine docs present", len(docs) == 12)
all_token_hits = 0
for d in docs:
    text = open(os.path.join(ENGINE, d), encoding="utf-8").read()
    # genericization is proven by the PRESENCE of brand tokens, not by checking for
    # any specific source brand (which would leak the source identity into public code)
    all_token_hits += len(re.findall(r"\{\{(?:BRAND_NAME|PUBLICATION_NAME|PARENT_COMPANY)\}\}", text))
    check(f"{d}: carries ENGINE DOC header", "ENGINE DOC" in text[:200])
check("engine docs are tokenized (>=30 brand tokens across corpus)", all_token_hits >= 30)
# audit-defect regression: title formulas must not prescribe em-dashes
for d in ("06_Blog_Article_Template_Structure_Guide.md", "08_MoFU_Article_Template.md"):
    text = open(os.path.join(ENGINE, d), encoding="utf-8").read()
    formulas = re.findall(r"(?m)^- \[.*$", text)
    check(f"{d}: no em-dash in title formulas",
          not any("—" in f for f in formulas))

print("=== GENERATOR: validation + outputs (isolated config root) ===")
bb = load(os.path.join(REPO, "generator", "build_brand.py"), "build_brand")
tmp = tempfile.mkdtemp(prefix="hyperscale-test-")
bb.CONFIG_ROOT = tmp
profile = json.load(open(os.path.join(REPO, "brand-profile", "examples", "acme-cloudworks.json"),
                         encoding="utf-8"))
check("slugify", bb.slugify("Acme CloudWorks!") == "acme-cloudworks")

# validation rejections (each missing requirement must be caught)
import copy
def rejects(mutate, label):
    p2 = copy.deepcopy(profile)
    mutate(p2)
    try:
        bb.validate(p2)
        check(f"validate rejects {label}", False)
    except SystemExit:
        check(f"validate rejects {label}", True)

rejects(lambda p: p.pop("icp"), "missing icp")
rejects(lambda p: p["brand"].pop("publication_name"), "missing publication_name")
rejects(lambda p: p["icp"].update(pain_points=["only", "two"]), "too few pain points")
rejects(lambda p: p["service_areas"][0].update(lsi_terms=["a", "b"]), "too few LSI terms")
rejects(lambda p: p["format"]["colors"].update(primary="navy"), "non-hex color")

# happy path build
slug = bb.build(os.path.join(REPO, "brand-profile", "examples", "acme-cloudworks.json"))
bdir = os.path.join(tmp, "brands", slug)
for f in ("brand-profile.json", "04_LSI_Keyword_Reference.md",
          "13_Target_ICP_Framework.md", "15_format.json"):
    check(f"build emits {f}", os.path.exists(os.path.join(bdir, f)))
lsi = open(os.path.join(bdir, "04_LSI_Keyword_Reference.md"), encoding="utf-8").read()
check("LSI doc lists both service areas", "Cloud Migration" in lsi and "Managed Cloud Operations" in lsi)
check("LSI doc marked GENERATED", "GENERATED" in lsi)
icp = open(os.path.join(bdir, "13_Target_ICP_Framework.md"), encoding="utf-8").read()
check("ICP doc has tier table + gate", "| Tier |" in icp and "Pre-approval gate" in icp)
fmt = json.load(open(os.path.join(bdir, "15_format.json"), encoding="utf-8"))
check("format json carries brand colors", fmt["colors"]["primary"] == "#1A3C6E")
check("active brand recorded", json.load(open(os.path.join(tmp, "active.json")))["active"] == slug)

print("=== BRAND MANAGER (against isolated root) ===")
br = load(os.path.join(REPO, "scripts", "brand.py"), "brand_mgr")
br.CONFIG_ROOT, br.BRANDS, br.ACTIVE = tmp, os.path.join(tmp, "brands"), os.path.join(tmp, "active.json")
check("active_slug resolves", br.active_slug() == slug)
check("switch to unknown rejected", br.switch("nonexistent-brand") == 1)
check("switch to known ok", br.switch(slug) == 0)

print("=== LINTER: ground truths ===")
la = load(os.path.join(REPO, "tools", "lint_article.py"), "lint_article")
fixtures = os.path.join(REPO, "tests", "fixtures")
fails, warns, _ = la.lint(os.path.join(fixtures, "dirty-article.md"), "cloud migration", None)
check("dirty fixture FAILs", len(fails) >= 8)
check("dirty: em-dash caught", any("em-dash" in f for f in fails))
check("dirty: banned vocab caught", any("banned term" in f for f in fails))
check("dirty: vague qualifier caught", any("vague qualifier" in f for f in fails))
check("dirty: citation artifact caught", any("citation artifact" in f for f in fails))
check("dirty: over-density caught", any("density" in f for f in fails))
check("dirty: title-case warned", any("title case" in w for w in warns))
check("dirty: Despite-formula warned", any("Despite" in w for w in warns))
fails2, warns2, words2 = la.lint(os.path.join(fixtures, "clean-article.md"),
                                 "cloud migration services", None)
check("clean fixture has zero FAILs", fails2 == [])
check("clean fixture word count sane", 300 <= words2 <= 450)
check("front matter not linted as body",
      not any("h1:" in f for f in fails2) and not any("colon" in f for f in fails2))

shutil.rmtree(tmp, ignore_errors=True)
print(f"\n==== SYSTEM TESTS: {RESULTS['pass']} passed, {RESULTS['fail']} failed ====")
if RESULTS["fails"]:
    print("FAILURES:", RESULTS["fails"])
sys.exit(1 if RESULTS["fail"] else 0)

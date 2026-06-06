#!/usr/bin/env python3
"""
brand.py - runtime brand manager for the /hyperscale skill.

    python scripts/brand.py show            # active brand + doc paths (what the skill reads)
    python scripts/brand.py list            # all built brands
    python scripts/brand.py switch <slug>   # change the active brand
"""
import json
import os
import sys

CONFIG_ROOT = os.path.join(os.path.expanduser("~"), ".config", "content-hyperscale")
BRANDS = os.path.join(CONFIG_ROOT, "brands")
ACTIVE = os.path.join(CONFIG_ROOT, "active.json")


def active_slug():
    try:
        with open(ACTIVE, encoding="utf-8") as fh:
            return json.load(fh).get("active")
    except (OSError, json.JSONDecodeError):
        return None


def show():
    slug = active_slug()
    if not slug:
        print(json.dumps({"status": "no-active-brand",
                          "fix": "python generator/build_brand.py --profile <brand-profile.json>"}))
        return 1
    bdir = os.path.join(BRANDS, slug)
    profile_path = os.path.join(bdir, "brand-profile.json")
    if not os.path.exists(profile_path):
        print(json.dumps({"status": "broken", "active": slug,
                          "fix": "brand dir missing - re-run build_brand.py"}))
        return 1
    with open(profile_path, encoding="utf-8") as fh:
        p = json.load(fh)
    docs = {n: os.path.join(bdir, n) for n in
            ("04_LSI_Keyword_Reference.md", "13_Target_ICP_Framework.md", "15_format.json")}
    missing = [n for n, path in docs.items() if not os.path.exists(path)]
    print(json.dumps({
        "status": "ok" if not missing else "incomplete",
        "active": slug,
        "brand": p["brand"],
        "persona": p["voice"]["persona"],
        "audience": p["voice"]["audience_summary"],
        "service_areas": [sa["name"] for sa in p["service_areas"]],
        "cta_pillar_pages": [c["title"] for c in p["cta"]["pillar_pages"]],
        "geography": p["icp"].get("geography", "Global"),
        "research": p.get("research", {}),
        "defaults": p.get("defaults", {}),
        "docs": docs,
        "missing_docs": missing,
    }, indent=2))
    return 0 if not missing else 1


def list_brands():
    if not os.path.isdir(BRANDS):
        print("no brands built yet")
        return 0
    act = active_slug()
    for slug in sorted(os.listdir(BRANDS)):
        mark = " (active)" if slug == act else ""
        print(f"  {slug}{mark}")
    return 0


def switch(slug):
    if not os.path.isdir(os.path.join(BRANDS, slug)):
        print(f"[x] no such brand '{slug}' - built brands:")
        list_brands()
        return 1
    os.makedirs(CONFIG_ROOT, exist_ok=True)
    with open(ACTIVE, "w", encoding="utf-8") as fh:
        json.dump({"active": slug}, fh, indent=2)
    print(f"[+] active brand -> {slug}")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd == "list":
        sys.exit(list_brands())
    if cmd == "switch":
        if len(sys.argv) < 3:
            print("usage: brand.py switch <slug>")
            sys.exit(2)
        sys.exit(switch(sys.argv[2]))
    sys.exit(show())

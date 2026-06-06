#!/usr/bin/env bash
# SEO Content Hyperscale System - macOS/Linux installer
#   bash install.sh [--no-deps]
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$HOME/.claude/skills/hyperscale"
PY="${PYTHON:-python3}"

echo "=> Installing the /hyperscale skill..."
mkdir -p "$SKILL_DIR/engine" "$SKILL_DIR/tools" "$SKILL_DIR/scripts" "$SKILL_DIR/generator" "$SKILL_DIR/brand-profile/examples"
cp -f "$REPO_ROOT/skills/hyperscale/SKILL.md" "$SKILL_DIR/SKILL.md"
cp -f "$REPO_ROOT/engine/"* "$SKILL_DIR/engine/"
cp -f "$REPO_ROOT/tools/lint_article.py" "$SKILL_DIR/tools/"
cp -f "$REPO_ROOT/scripts/"*.py "$SKILL_DIR/scripts/"
cp -f "$REPO_ROOT/generator/build_brand.py" "$SKILL_DIR/generator/"
cp -f "$REPO_ROOT/brand-profile/brand-profile.schema.json" "$SKILL_DIR/brand-profile/"
cp -f "$REPO_ROOT/brand-profile/QUESTIONNAIRE.md" "$SKILL_DIR/brand-profile/" 2>/dev/null || true
cp -f "$REPO_ROOT/brand-profile/examples/"* "$SKILL_DIR/brand-profile/examples/"

if [ "${1:-}" != "--no-deps" ]; then
  echo "=> Installing Python dependency (python-docx)..."
  "$PY" -m pip install -q python-docx || echo "  [!] Install manually: $PY -m pip install python-docx"
fi

mkdir -p "$HOME/.config/content-hyperscale"
VER="$(grep -m1 -oE '[0-9]+\.[0-9]+\.[0-9]+' "$REPO_ROOT/VERSION.md" 2>/dev/null || echo unknown)"
printf '{\n  "version": "%s",\n  "installed_utc": "%s",\n  "source": "%s"\n}\n' \
  "$VER" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$REPO_ROOT" > "$HOME/.config/content-hyperscale/install-manifest.json"

echo
echo "[+] SEO Content Hyperscale System installed."
echo
echo "Next steps:"
echo "  1. Build your brand:  $PY \"$SKILL_DIR/generator/build_brand.py\" --profile <your-brand-profile.json>"
echo "  2. Start Claude Code and run:  /hyperscale"

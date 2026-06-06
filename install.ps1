# SEO Content Hyperscale System - Windows installer
# Installs the /hyperscale skill + engine docs + tools into ~/.claude for Claude Code.
#   powershell -ExecutionPolicy Bypass -File install.ps1
param([switch]$NoDeps)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillDir = "$env:USERPROFILE\.claude\skills\hyperscale"

Write-Host "=> Installing the /hyperscale skill..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path $SkillDir, "$SkillDir\engine", "$SkillDir\tools", "$SkillDir\scripts", "$SkillDir\generator", "$SkillDir\brand-profile\examples" | Out-Null
Copy-Item -Force "$RepoRoot\skills\hyperscale\SKILL.md" "$SkillDir\SKILL.md"
Copy-Item -Force "$RepoRoot\engine\*" "$SkillDir\engine\"
Copy-Item -Force "$RepoRoot\tools\lint_article.py" "$SkillDir\tools\"
Copy-Item -Force "$RepoRoot\scripts\*.py" "$SkillDir\scripts\"
Copy-Item -Force "$RepoRoot\generator\build_brand.py" "$SkillDir\generator\"
Copy-Item -Force "$RepoRoot\brand-profile\brand-profile.schema.json" "$SkillDir\brand-profile\"
Copy-Item -Force "$RepoRoot\brand-profile\QUESTIONNAIRE.md" "$SkillDir\brand-profile\" -ErrorAction SilentlyContinue
Copy-Item -Force "$RepoRoot\brand-profile\examples\*" "$SkillDir\brand-profile\examples\"

if (-not $NoDeps) {
    Write-Host "=> Installing Python dependency (python-docx for DOCX delivery)..." -ForegroundColor Yellow
    try { & python -m pip install -q python-docx } catch { Write-Host "  [!] Install manually: python -m pip install python-docx" -ForegroundColor Yellow }
}

# version stamp for drift detection
$ver = "unknown"
try { $ver = (Get-Content "$RepoRoot\VERSION.md" -TotalCount 5 | Select-String "Version.*?([0-9.]+)").Matches.Groups[1].Value } catch {}
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.config\content-hyperscale" | Out-Null
@{ version = $ver; installed_utc = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ"); source = $RepoRoot } |
    ConvertTo-Json | Out-File -FilePath "$env:USERPROFILE\.config\content-hyperscale\install-manifest.json" -Encoding ascii

Write-Host ""
Write-Host "[+] SEO Content Hyperscale System installed." -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:"
Write-Host "  1. Build your brand:  python `"$SkillDir\generator\build_brand.py`" --profile <your-brand-profile.json>"
Write-Host "     (questionnaire: $SkillDir\brand-profile\QUESTIONNAIRE.md; example: brand-profile\examples\)"
Write-Host "  2. Start Claude Code and run:  /hyperscale"

# Brand Onboarding Questionnaire

Answer these questions, fill `brand-profile.json` (copy `examples/acme-cloudworks.json`
as your starting point), then run:

```
python generator/build_brand.py --profile your-brand-profile.json
```

> **Shortcut:** if you have run an SEO audit on the brand (e.g. with
> [claude-seo-pro](https://github.com/creator-imran/claude-seo-pro)), most answers
> already exist in its output — the business profile maps to §1–3, the keyword
> research maps to §4, and the competitor-gap analysis is keyword gold for §4's
> AEO questions.

## 1 · Brand identity → `brand`
- Brand name (short, as used in prose)?
- Publication name? (the content brand, e.g. "Acme Perspective" — articles are
  published under this identity, not the company name)
- Legal/trading entity name?
- Website? One-line description of the industry?

## 2 · Voice → `voice`
- Who is the writer persona? (e.g. "senior strategy consultant from a Big 4 firm",
  "veteran exhibition-industry insider", "principal engineer who has run this at scale")
- One line: who exactly reads this content? (roles + company size)
- Any brand-specific words/phrases to ban beyond the engine's standard list?

## 3 · Audience → `icp`
- Company-size tiers you sell to (1–3 tiers, with a one-line fit note each)?
- The buyer roles (titles) who must find every article worth reading (≥2)?
- Their top pain points (≥3 — be specific; these anchor every article)?
- Trigger events that make them buy now? Industries (priority tier 1/2)? Disqualifiers?
- Primary geography?

## 4 · Content areas → `service_areas` (one block per service/topic area)
For each area:
- Name? Primary keywords (1–3)? Secondary keywords (≥3)?
- LSI/semantic terms (≥5 — the vocabulary an expert would naturally use)?
- The questions buyers actually ask (≥2 — these become AEO targets)?

## 5 · Conversion → `cta`
- Pillar pages / guides to link from article conclusions (title + URL + which
  topics each suits)? Every article ends with exactly one educational CTA to one of these.

## 6 · Brand format → `format`
- Primary brand color (hex)? Accent color (hex)? Font (default Calibri)?
- Banner text for deliverables (default "<Publication> - Publish-Ready Delivery")?

## 7 · Research wiring → `research` (optional)
- Is the DataForSEO MCP connected on this machine? Default research location/language?
  (Without it, articles still produce — keyword volumes are labelled "research pending"
  rather than invented.)

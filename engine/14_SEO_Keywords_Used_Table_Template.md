<!-- ENGINE DOC - brand-agnostic. {{TOKENS}} are filled by generator/build_brand.py from brand-profile.json. Topical examples in this document are illustrative only. -->

# {{PUBLICATION_NAME}} — SEO Keywords Used Table Template

## What This Document Is

The SEO Keywords Used Table is a mandatory deliverable appended to every full publish-ready article. It is produced during Step 6 (SEO and Publishing Assets) and verified during Step 7 (Final QA). No article ships without it.

## The Core Rule — No Self-Reported Counts

**Every count in this table must be verified, not estimated or recalled from memory.**

The AI must not generate the keyword count table from memory or by estimating how many times it believes it used a keyword. Counts generated from memory are systematically inaccurate — they overcount keywords that were intended but undercount or misclaim exact phrase variants. This produces a false audit record that misleads the content team and makes the table worthless for SEO quality control.

**How to produce verified counts:**

After the article body is finalized and stable, produce counts using this exact method:

1. Take the complete finalized article body text
2. For each keyword in the table, perform a literal case-insensitive string search across the full body
3. Count only exact-match and close-variant occurrences (plurals, verb forms for primary keyword only; exact-match for all others)
4. Record the actual count — if a keyword was planned but not inserted, its count is 0 and it must be listed in the "Not present" section, not given a fabricated count of 1 or 2
5. Calculate density from that verified count divided by the confirmed body word count

**If the verified count for a keyword is 0, it must not appear in the main table with a count of 1 or 2.** List it honestly in the "Keywords not present" section at the bottom.

---

## Keyword Coverage Standard — 50 Tracked Terms Minimum

Every {{PUBLICATION_NAME}} article must track a minimum of 50 keyword terms across all types. This does not mean inserting 50 keywords — it means the keyword research from Step 2.5 must surface enough terms that the final tracking table covers the full semantic footprint of the article.

The 50-term target breaks down as follows.

| Type | Minimum tracked | Notes |
|---|---|---|
| Primary | 1 | The confirmed Step 2.5 primary keyword |
| Secondary | 4 to 6 | Sweet spot secondaries from Step 2.5 |
| LSI | 25 to 30 | Full semantic cluster including sub-variants |
| Question / AEO | 3 to 5 | PAA-sourced questions placed as H3 headings |
| Long-tail | 8 to 12 | Funnel-stage aligned long-tails from Step 2.5 |

**Important:** Tracking a keyword does not mean it must be in the article. A keyword can appear in the table with a count of 0 and a status of "Not present." This is the honest record. It tells the content team which targets were missed and need attention in a future revision.

---

## Keyword Density Thresholds

Keyword density is calculated as: (occurrences ÷ article body word count) × 100

| Keyword type | Healthy density range | Flag if above |
|---|---|---|
| Primary | 0.15% to 1.7% | 2.5% |
| Secondary | 0.05% to 1.2% | 2.0% |
| LSI terms | 0.02% to 0.8% | 1.5% |
| Question / AEO | 1 occurrence (heading) | 2 occurrences |
| Long-tail | 1 to 2 occurrences | 3 occurrences |

**Over-optimised keywords must be revised before delivery.** A density above the flag threshold is a hard bloat signal and the article must be revised before the table can pass QA.

---

## Table Format

Use this exact format. Article body word count goes in the header row, not repeated per row to reduce noise.

**Article body word count: [INSERT VERIFIED WORD COUNT]**

| # | Keyword | Type | Verified count | Density % | Status | Placements in article |
|---|---|---|---|---|---|---|
| 1 | [keyword] | Primary | [count] | [density] | Healthy / Low / Over-optimised | H1, Intro, Section X H2, Section X body |
| 2 | [keyword] | Secondary | [count] | [density] | | |
| ... | | | | | | |

**Keywords tracked but not present in this draft (targets for future revision):**
- [keyword] (Type)
- [keyword] (Type)

---

## Completed Table Example

**Article:** How to evaluate an AI software development company in 2026
**Article body word count:** 2,507

| # | Keyword | Type | Verified count | Density % | Status | Placements |
|---|---|---|---|---|---|---|
| 1 | AI software development company | Primary | 7 | 0.279% | Healthy | H1, Intro sent 1, S1 H2, S1 body x2, S2 H2, Conclusion |
| 2 | AI development company | Secondary | 3 | 0.120% | Healthy | Intro, S1 H2, S3 body |
| 3 | AI development partner | Secondary | 7 | 0.279% | Healthy | Intro, S1 body x3, S2 H2, S4 body, S5 body |
| 4 | Generative AI development services | Secondary | 1 | 0.040% | Healthy | S2 body (hyperlinked) |
| 5 | Enterprise AI development | Secondary | 2 | 0.080% | Healthy | S1 body, S4 body |
| 6 | Data architecture | LSI | 8 | 0.319% | Healthy | Intro, S2 H3 x2, S2 body x4, comparison table |
| 7 | AI governance | LSI | 7 | 0.279% | Healthy | Intro, S2 H3, S2 body x3, comparison table, S3 AEO |
| 8 | Retraining | LSI | 7 | 0.279% | Healthy | S1 body x2, S2 body, S3 H3 x2, S5 body |

**Keywords tracked but not present in this draft (targets for future revision):**
- AI software development company in USA (Long-tail)
- AI vendor evaluation (Long-tail)
- Model monitoring (LSI)

---

## Step 7 QA Checklist for This Table

- [ ] Table is present and appended after the article body and CTA
- [ ] Counts were produced by verified string search, not estimated from memory
- [ ] Every sweet spot keyword from Step 2.5 has a row in the table
- [ ] Article body word count is confirmed and correct
- [ ] Density is calculated from the verified count, not estimated
- [ ] No keyword shows a density above the flag threshold for its type
- [ ] Keywords with 0 occurrences are listed in the "Not present" section, not given a fabricated count
- [ ] Primary keyword row shows a density between 0.15% and 1.7%
- [ ] At least one question-type keyword appears as an H3 heading in the article
- [ ] Total tracked keywords reaches minimum 50
- [ ] Table does not appear in the published article body — it is a production record only

---

*Document version: 2.0 — {{PUBLICATION_NAME}} Editorial Standards*
*Updated: May 2026 — Rebuilt to address systematic count fabrication. Added verified-count-only rule, 50-term minimum coverage standard, explicit prohibition on estimated counts, and honest "not present" tracking requirement.*

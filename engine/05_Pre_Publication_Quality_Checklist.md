<!-- ENGINE DOC - brand-agnostic. {{TOKENS}} are filled by generator/build_brand.py from brand-profile.json. Topical examples in this document are illustrative only. -->

# {{PUBLICATION_NAME}} — Pre-Publication Quality Checklist

## How to Use This Checklist

Run every article through this checklist in full before it moves to editorial review or publication. Every single item must pass. If any item fails, the article goes back for revision. It does not move forward until all items are confirmed.

This checklist applies to all {{PUBLICATION_NAME}} content: pillar articles, supporting blog posts, and refreshes of existing content.

The checklist is divided into nine sections. Run them in order. Do not skip sections for shorter articles.

---

## Section 1 — Citation Artifact Sanitization

This section must be run first. Artifact leakage from web research citations is a hard publication blocker. One leaked reference string makes the article unpublishable.

- [ ] Zero web search citation markers anywhere in article body copy — no [^1_1], [^2_3], [cite:N], or equivalent
- [ ] Zero footnote artifact strings embedded in paragraphs — no pmapstest+1, v3staffing+1, economictimes.indiatimes+1, or similar
- [ ] Zero reference tag leakage in any heading, paragraph, bullet point, or table cell
- [ ] Zero source attribution code strings that were not intentionally placed as clean inline citations
- [ ] All intentional citations are clean named references written as natural prose — e.g. "according to Gartner 2025" or "Forrester research from 2025 confirms" — never code artifacts
- [ ] Search the full article for the characters [^, +1, [cite, [^_ and confirm zero results before proceeding

---

## Section 2 — Introduction Diagnostic

Run this section as a standalone gate. The introduction fails as a unit if any single item fails. Rewrite the introduction until all six items pass, then continue.

- [ ] Primary keyword appears within the first 15 words of the very first sentence — count the words and confirm
- [ ] Introduction word count is between 150 and 180 words — count and confirm the exact number
- [ ] Introduction follows this exact four-beat structure in order: Hook, then Pain Point Validation, then Solution Preview, then Content Promise — identify each beat and confirm its presence
- [ ] No single sentence in the introduction exceeds 20 words — count every sentence individually
- [ ] At least one sentence in the introduction is structured as a direct, standalone, quotable answer that an AI answer engine could extract without surrounding context
- [ ] Secondary keywords appear in the first paragraph but not in the first sentence
- [ ] 3 to 5 LSI terms from the confirmed Step 2.5 keyword cluster are distributed naturally in the introduction
- [ ] Active voice used exclusively — zero passive constructions anywhere in the introduction

---

## Section 3 — AEO Compliance

Every article must contain at least one AEO target paragraph that meets all criteria below. Check each item individually.

- [ ] At least one AEO target paragraph exists in the article body
- [ ] The AEO paragraph is between 40 and 60 words — count and confirm
- [ ] The AEO paragraph answers one specific, clearly stated question completely and without requiring surrounding context to understand
- [ ] The AEO paragraph is placed immediately below an H2 or H3 heading — not buried mid-section
- [ ] The AEO paragraph contains no jargon that requires prior reading to understand
- [ ] The AEO paragraph uses active voice and no vague qualifiers
- [ ] At least one H3 heading in the article is phrased as a question to signal FAQ-style snippet eligibility
- [ ] A comparison table is included where the topic covers two or more comparable options — MoFU and BoFU articles require this by default
- [ ] No major H2 section relies exclusively on dense prose — at least one scannable element (list or table) exists per H2

---

## Section 4 — SEO and Keyword Compliance

### Introduction keyword rules

- [ ] Primary keyword density in the introduction falls between 1.1% and 1.7%
- [ ] No keyword stuffing — every instance reads naturally in context with no forced insertion

### Full article keyword rules

- [ ] Primary keyword appears 3 to 5 times across the full article
- [ ] At least one H2 heading includes the primary keyword or a close semantic variant
- [ ] LSI terms from the Step 2.5 confirmed cluster appear throughout the body naturally
- [ ] Sweet spot secondary keywords from Step 2.5 are each used at least once in the article body
- [ ] No section is keyword-free for more than 300 consecutive words
- [ ] SEO title is distinct from the H1 unless a documented reason exists for them to match

### Internal linking

- [ ] At least one internal link to a {{BRAND_NAME}} service page or pillar article is included
- [ ] Anchor text is descriptive and contextually relevant — not "click here" or "learn more"
- [ ] The primary internal link appears in the first half of the article

### SEO Keywords Used Table

- [ ] The SEO Keywords Used Table is complete and appended to the delivery
- [ ] Every sweet spot keyword from Step 2.5 appears in the table
- [ ] Density column is populated with a calculated percentage for each keyword
- [ ] No keyword in the table exceeds 2.5% density — flag and address any that do
- [ ] Placement column accurately reflects where in the article each keyword appears

---

## Section 5 — CTA Validation

The CTA is the only commercial moment in the article. It must be correct in placement, format, tone, and content.

- [ ] The CTA appears exactly once — in the conclusion only
- [ ] Zero micro-CTAs appear anywhere in the article body before the conclusion
- [ ] The CTA is not phrased as a question — it is a declarative directional statement
- [ ] The CTA contains a clear directional verb — explore, discover, or find — not contact, buy, or request
- [ ] The CTA names a specific link destination or {{BRAND_NAME}} pillar page — it does not say "our website" generically
- [ ] The CTA tone is educational and continues the strategic conversation — it does not sell a service
- [ ] The CTA uses one of the approved framing patterns: "Explore our comprehensive guide to [topic]," "Discover proven methodologies for [challenge]," or "Find practical frameworks that show how enterprise teams [achieve outcome]"
- [ ] The conclusion does not mechanically summarize the article — it closes the argument and creates a natural bridge to the CTA

---

## Section 6 — Voice, Tone and Language

### Active voice

- [ ] Zero passive voice constructions anywhere in the article
- [ ] Every sentence identifies a clear subject performing an action

### Sentence rules

- [ ] All introduction sentences are 20 words or fewer
- [ ] No body sentence exceeds 25 words
- [ ] No sentence requires rereading to understand its meaning

### Banned language — hard check

- [ ] No em-dashes (—) anywhere in the article — search and confirm zero results
- [ ] No colons (:) in article body copy — search and confirm zero results
- [ ] "Leverage," "synergies," "paradigm shift," "disruptive innovation," "digital transformation journey" are absent
- [ ] "Best-in-class," "world-class," "cutting-edge," "next-generation" are absent
- [ ] "Drive results," "deliver value," "enable success" without attached specifics are absent
- [ ] "Transform," "revolutionize," "strategic" used as standalone superlatives are absent
- [ ] Vague qualifiers — "typically," "generally," "often," "usually" — are absent
- [ ] AI vocabulary cluster words from 10_Human_Writing_Anti_AI_Detection_Guide are absent — pivotal, crucial, underscores, testament, vibrant, robust, comprehensive as filler adjectives

### Paragraph rules

- [ ] No paragraph exceeds 4 lines
- [ ] Each paragraph opens with its main point — no preamble sentences
- [ ] No paragraph opens with "It is important to note that" or equivalent throat-clearing
- [ ] No paragraph could apply equally to any company in any industry — each one is specific

---

## Section 7 — Content Integrity

### Data and evidence

- [ ] Every specific statistic cites a named, verifiable source written as clean prose
- [ ] No synthetic, estimated, or fabricated data appears anywhere
- [ ] All data and research is from 2024 to 2026 where available
- [ ] No vague attributions — "studies show," "research suggests" — without naming the source

### Structural integrity

- [ ] No duplicate content or copy-paste from external sources
- [ ] No broken or abrupt transitions between sections
- [ ] No filler paragraphs — every paragraph advances the argument or the reader's understanding
- [ ] Logical progression from introduction through to conclusion — no section feels misplaced

### Content boundaries

- [ ] No direct promotion of {{BRAND_NAME}} services in the article body
- [ ] No mention of {{BRAND_NAME}} alongside specific regulations or certifications unless independently verified
- [ ] No mention of unreleased {{BRAND_NAME}} products or features
- [ ] No controversial positioning on competitors or industry debates
- [ ] Consistent authoritative tone maintained from first sentence to last

---

## Section 8 — Formatting and Structure

### Headings

- [ ] One H1 used — the article title — containing the primary keyword
- [ ] H2 marks all major section shifts
- [ ] H3 marks subsections and AEO-targeted question headings
- [ ] No heading levels skipped — no H1 directly to H3
- [ ] No generic headings: "Overview," "Introduction," "Summary," "Conclusion" are not acceptable H2 labels
- [ ] No gerund-opening headings: "Understanding...," "Exploring...," "Building..." are not acceptable
- [ ] All headings use sentence case — only the first word and proper nouns are capitalised

### Visual structure

- [ ] Bold text used for key terms and critical data points — maximum 2 to 3 instances per section
- [ ] No entire sentences bolded
- [ ] Lists used only for 3 or more parallel items — never fewer than 3
- [ ] All list items are parallel in grammatical structure
- [ ] Tables include descriptive header rows — no blank column headers

---

## Section 9 — Final Read-Through

Read the article aloud or use a text-to-speech tool. Confirm all of the following before signing off.

- [ ] The opening sentence immediately engages a C-suite reader — it does not open with a definition or a statistic in isolation
- [ ] The article takes a clear, defensible position — it does not hedge every claim
- [ ] Every section connects back to the reader's specific business challenge
- [ ] The article would be genuinely useful to a decision-maker who has never heard of {{BRAND_NAME}}
- [ ] No sentence in the article body sounds like marketing copy
- [ ] The article stands alone as a complete, credible piece of thought leadership
- [ ] The humanization layer has been applied — the article reads like a senior consultant, not a polished AI draft
- [ ] The article passes the specificity test — no paragraph could be lifted and applied generically to any company

---

## Sign-Off Record

| Review stage | Reviewer | Date | Status |
|---|---|---|---|
| Citation artifact scan | | | |
| Introduction diagnostic | | | |
| AEO compliance check | | | |
| SEO and keyword review | | | |
| CTA validation | | | |
| Voice and language check | | | |
| Content integrity review | | | |
| Formatting check | | | |
| Final read-through | | | |
| Cleared for publication | | | |

---

*Document version: 2.0 — {{PUBLICATION_NAME}} Editorial Standards*
*Updated: May 2026 — Added citation artifact sanitization, introduction diagnostic, AEO compliance, CTA validation, SEO Keywords Used Table check*

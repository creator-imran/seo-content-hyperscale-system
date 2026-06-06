<!-- ENGINE DOC - brand-agnostic. {{TOKENS}} are filled by generator/build_brand.py from brand-profile.json. Topical examples in this document are illustrative only. -->

# {{PUBLICATION_NAME}} — SEO & AEO Technical Optimization Handbook

## Framework Overview

{{PUBLICATION_NAME}} content follows Koray Tuğberk Gübür's Holistic SEO methodology combined with Answer Engine Optimization (AEO) principles. The goal is dual visibility — ranking organically in traditional search and being cited directly by AI answer engines including Perplexity, Google SGE, ChatGPT Search, and Bing Copilot.

These two goals are structurally compatible. Content built for AI citation tends to be comprehensive, well-sourced, clearly structured, and direct — which also satisfies modern search engine quality signals.

This handbook covers five areas: DataForSEO keyword research protocol, the SEO authority window, keyword architecture, AEO optimization with explicit paragraph standards, and header and linking strategy.

---

## Part 1 — DataForSEO Keyword Research Protocol

### Why this step is mandatory

Every {{PUBLICATION_NAME}} article must be built on a real keyword research foundation, not assumed keyword clusters. The DataForSEO MCP is connected to the Claude project for this purpose. Skipping this step produces articles that target the wrong keywords, miss long-tail opportunities, and fail to surface the question-based terms that generate AEO placement.

This protocol is executed at Step 2.5 in the editorial workflow — after the knowledge base is complete and before the outline is built. It must be completed for every article, including fast-draft requests, which may complete it internally without pausing for user review.

Refer to the SEO_skills.md file in the Claude library for the correct DataForSEO query methods and MCP call structure.

### Research dimension 1 — Primary keyword validation

Query the proposed primary keyword using DataForSEO's keyword data endpoint. Confirm the following before proceeding.

- Search volume — confirm meaningful volume exists for the target geography and audience
- Keyword difficulty score — assess competitive landscape and confirm {{BRAND_NAME}} can realistically rank
- Search intent classification — confirm the intent matches the article's funnel stage
- SERP feature eligibility — identify whether featured snippets, PAA boxes, or knowledge panels are active for this keyword

If a better-performing primary keyword exists for the same topic, surface it and flag it for the user with the specific data supporting the recommendation.

### Research dimension 2 — Secondary keyword opportunities

Identify 3 to 5 secondary keywords that share search intent with the primary keyword and address adjacent angles or specific audience segments. For each secondary keyword, record search volume, keyword difficulty, and intent classification.

Priority criteria for secondary keyword selection:
- Shares the same audience intent as the primary keyword
- Covers a distinct angle or sub-topic that the article will address
- Has a manageable difficulty score relative to {{BRAND_NAME}}'s domain authority
- Maps to a specific section in the planned outline

### Research dimension 3 — LSI and semantic cluster

Generate 8 to 12 semantically related terms that signal topical depth. Cross-reference the DataForSEO output against the relevant cluster in 04_Service_LSI_Keyword_Reference. Add any DataForSEO-surfaced terms that do not already appear in the existing cluster.

These are not keywords to target directly. They are terms whose presence in the article signals to search engines that the content covers the topic with genuine depth and breadth.

### Research dimension 4 — Question-based and People Also Ask keywords

Pull the top 6 to 10 question-format keywords associated with the primary keyword. Use DataForSEO's SERP data and PAA extraction to find these. These questions become AEO targets in the article — they are placed as H3 headings with a direct answer paragraph immediately below.

Each question keyword must meet two criteria to be included:
- It reflects a question a real C-suite or Director-level reader would search
- It can be answered completely in 40 to 60 words

### Research dimension 5 — Long-tail keyword opportunities

Identify 4 to 6 long-tail keyword variants with lower competition and clear buyer intent that align to the article's funnel stage. Long-tail keywords are placed in body paragraphs where they fit topically — never forced.

ToFU articles prioritise informational long-tail terms.
MoFU articles prioritise comparison and evaluation long-tail terms.
BoFU articles prioritise implementation and decision-stage long-tail terms.

### Research dimension 6 — Geography and ICP filter

Where geography or ICP is specified at intake, filter all keyword research to that context.

- For India-market content, run location-specific queries and note volume differences between global and India-specific search data
- For C-suite audiences, prioritise informational and evaluative intent over transactional
- For specific verticals such as financial services, healthcare, or technology, note any vertical-specific keyword variants that outperform generic equivalents

### Sweet spot keyword identification

After completing all six research dimensions, identify the sweet spot keywords — those that simultaneously meet all three criteria.

1. Meaningful search volume for the target audience and geography
2. Keyword difficulty that is manageable relative to {{BRAND_NAME}}'s domain authority
3. Clear alignment to {{BRAND_NAME}}'s service positioning and the article's ICP

Sweet spot keywords receive the most intentional placement in the article. They appear in headings, in the introduction, and at the opening of key sections.

### Step 2.5 output format

Present keyword research in this structure before moving to the outline.

**Primary keyword confirmed or updated:** [keyword] — [volume] — [difficulty] — [intent]
**Sweet spot secondary keywords:** ranked list with volume and difficulty for each
**LSI cluster for this article:** final confirmed list of 8 to 12 terms
**Question-based AEO targets:** top 6 questions with source (PAA or DataForSEO)
**Long-tail opportunities:** 4 to 6 terms with funnel stage alignment noted
**Placement notes:** which keywords belong in which sections of the outline

---

## Part 2 — The 200-Word SEO Authority Window

The introduction is the highest-value real estate in every article. Search engines and AI models weight the first 150 to 180 words heavily when determining topical authority and content relevance.

**Target introduction length: 150 to 180 words — count and confirm every time**

Every introduction must follow this exact four-beat structural sequence. Do not deviate.

1. **Hook** — A verified data point, a market observation, or a scenario the reader already recognises. Do not open with a dry statistic in isolation. Open with something that creates immediate recognition.
2. **Pain Point Validation** — Name the specific business pressure or strategic challenge the reader is actually dealing with. Do not generalise.
3. **Solution Preview** — Signal that this article contains the framework or insight that resolves that challenge. Do not reveal the full answer.
4. **Content Promise** — Tell the reader exactly what they will understand or be able to do by the end of the article.

Every introduction that follows this pattern is both reader-engaging and SEO-optimized from the first sentence.

**Winning first sentence formula**

[Primary Keyword] + [Strategic Business Context] + [C-Suite Relevance] + [2025 to 2026 Market Context]

**Example applying the formula**
"GCC talent acquisition in India demands a different operating model than most enterprise teams expect, especially as the market adds hundreds of new centers annually."

---

## Part 3 — Keyword Architecture

### Primary keyword rules

- Must appear within the first 15 words of the first sentence
- Target density in the introduction: 1.1% to 1.7%
- Total mentions across the full article: 3 to 5 instances
- Must appear in the H1 title and in at least one H2 heading
- Never force the primary keyword into a sentence where it reads unnaturally — restructure the sentence instead

### Secondary keyword rules

- Place within the first paragraph but not in the first sentence
- Target 1 to 2 mentions in the introduction
- Distribute additional mentions naturally throughout the body
- Never cluster multiple secondary keywords in the same sentence
- Each secondary keyword should appear in a heading or at the opening of a section at least once

### LSI term rules

- Integrate 3 to 5 LSI terms across the introduction naturally
- LSI terms account for approximately 10% of total keyword volume in the introduction
- LSI terms do not need to be exact-match phrases — semantic proximity signals topical depth
- Use LSI terms wherever they fit the argument throughout the full article

### Question-based keyword placement

Question-based keywords from Step 2.5 become H3 headings in AEO-targeted sections. Place the direct answer paragraph immediately below the H3 heading. The heading is the question. The paragraph is the answer.

### Long-tail keyword placement

Embed long-tail keywords in body paragraphs where topically relevant. They do not need to appear in headings. They add semantic richness to sections where the topic naturally calls for the more specific phrase.

### Keyword density summary

| Keyword type | Introduction density | Placement rule | Total article mentions |
|---|---|---|---|
| Primary keyword | 1.1% to 1.7% | First sentence, first 15 words | 3 to 5 total |
| Secondary keywords | 1 to 2 mentions | First paragraph, not first sentence | 2 to 4 total each |
| LSI terms | 3 to 5 terms | Natural distribution | Throughout body |
| Question keywords | Not in introduction | H3 headings in AEO sections | 1 per AEO section |
| Long-tail keywords | Not in introduction | Body paragraphs, topical fit | 1 to 2 each |

---

## Part 4 — AEO Optimization

### Why AEO matters alongside SEO

AI answer engines extract content at the paragraph level. They favour articles that contain paragraphs which answer a specific question completely, without requiring the reader to understand surrounding context. An article that ranks well in traditional search but lacks AEO-structured paragraphs will be outperformed in AI citation by a less well-ranked article that does.

Every {{PUBLICATION_NAME}} article must contain at least one AEO target paragraph. This is not optional.

### The AEO paragraph — explicit specification

An AEO target paragraph must meet all of the following criteria simultaneously. A paragraph that meets only some of these criteria does not qualify.

**Criterion 1 — Word count**
The paragraph must be between 40 and 60 words. Count the words. A paragraph under 40 words is not complete enough. A paragraph over 60 words is too long to extract cleanly.

**Criterion 2 — Standalone completeness**
The paragraph must answer one specific question completely without requiring the reader to have read any surrounding content. Read the paragraph in isolation. If it makes complete sense and answers a clear question without context, it qualifies. If it depends on any prior sentence or heading to be understood, it does not qualify.

**Criterion 3 — Heading placement**
The AEO paragraph must be placed immediately below an H2 or H3 heading. No other text, list, or paragraph should appear between the heading and the AEO paragraph. The heading above it should either be phrased as a direct question or state the topic clearly enough that the AEO paragraph reads as its direct answer.

**Criterion 4 — Plain language**
The paragraph must contain no jargon that requires prior context to understand. If the paragraph uses a term that only makes sense to someone who has read the introduction, replace it with a self-explanatory equivalent.

**Criterion 5 — Active voice, no hedging**
The paragraph must use active voice throughout. It must make direct declarative statements. No vague qualifiers, no passive constructions, no hedged claims.

**AEO paragraph example — what it looks like**

H3 heading (question): "What is a Global Capability Center and why are enterprises building them in India?"

AEO paragraph (40 to 60 words): "A Global Capability Center is a company-owned offshore operating unit that delivers core functions including technology, analytics, finance, and operations for the parent organization. Enterprises build GCCs in India because the country offers a workforce of nearly two million GCC professionals, a mature recruitment ecosystem, and operating costs that are meaningfully lower than equivalent functions in high-wage markets."

That paragraph is 57 words. It answers the heading question completely. It requires no prior reading. It contains no jargon without explanation. It uses active voice throughout.

### Additional AEO-optimized article elements

Beyond the mandatory AEO paragraph, include at least one of the following in every article.

**Comparison table**
A table comparing two or more entities across shared attributes. AI engines and Google both surface structured tables prominently for comparative queries. Required by default in all MoFU and BoFU articles.

**FAQ-structured subsection**
A subsection built around a specific question that enterprise buyers actually search. The question is the H3 heading. The first two sentences of the answer paragraph must be complete enough to stand alone as a direct answer.

**Process or decision framework**
A numbered list or structured breakdown of a decision, process, or evaluation model. These surface prominently for "how to" and "how do I" queries.

### AEO placement strategy

Place AEO-targeted elements in these positions for maximum extraction probability.

- AEO definition paragraph — in the first major H2 section of the article
- FAQ-structured subsections — in the middle sections where question-based keywords are concentrated
- Comparison tables — in the evaluation or framework sections
- Process frameworks — in the implementation or decision sections

---

## Part 5 — Header Tag and Internal Linking Strategy

### Header tag rules

- H1 is the article title — one per article — contains the primary keyword
- H2 marks all major content section shifts — naturally includes primary or secondary keyword where it fits
- H3 marks subsections — use for specific angles, subtopics, and AEO-targeted question headings
- H4 is used for granular breakdowns — use sparingly, only when content genuinely requires that depth
- Never use a heading to break up visual space — every heading must signal a genuine content shift
- All headings use sentence case — only the first word and proper nouns are capitalised

### Internal linking rules

- Every article must include at least one internal link to a {{BRAND_NAME}} service page or related {{PUBLICATION_NAME}} pillar article
- Link from contextually relevant anchor text — not "click here" or "learn more"
- The anchor text must describe what the linked content covers
- Place the most important internal link in the first half of the article, not only in the CTA

### Featured snippet optimization checklist

For every AEO target paragraph, confirm all five conditions before finalising.

- [ ] Opens with a direct answer in the first sentence
- [ ] Total paragraph length is 40 to 60 words
- [ ] Uses plain, declarative language with no hedging
- [ ] The H2 or H3 heading above it frames the question the paragraph answers
- [ ] Contains no promotional language

---

## E-E-A-T Signal Framework

Build all four E-E-A-T signals into every article.

**Experience** — Include specific, practical examples from real enterprise environments. Generic advice signals low experience. Name the context even when you cannot name the company.

**Expertise** — Reference recognised industry sources, analyst firms, and specific named research. Cite sources inline as clean prose — "according to Gartner's 2025 analysis" not as code artifacts.

**Authoritativeness** — Take clear positions based on evidence. Hedged, both-sides writing signals low authority. Every article should have a defensible thesis.

**Trustworthiness** — Never overstate. Acknowledge limitations in data. Correct and specific language builds trust faster than superlatives.

---

## Performance Metrics to Track

| Metric | What it measures |
|---|---|
| Primary keyword ranking position | Core SEO visibility for the article's main topic |
| Semantic relevance score | Depth of LSI and topical coverage |
| Organic click-through rate | Effectiveness of title and meta description |
| Average dwell time | How long target readers engage with the content |
| Featured snippet appearances | AEO visibility in traditional search |
| AI citation frequency | How often the article is sourced by AI answer engines |
| Internal link click rate | Navigation depth from article to {{BRAND_NAME}} service pages |
| Sweet spot keyword rankings | Specific ranking positions for DataForSEO-identified sweet spot keywords |

---

*Document version: 2.0 — {{PUBLICATION_NAME}} Editorial Standards*
*Updated: May 2026 — Added DataForSEO keyword research protocol, explicit AEO paragraph specification with word count and placement criteria, keyword density table expanded for question and long-tail types*

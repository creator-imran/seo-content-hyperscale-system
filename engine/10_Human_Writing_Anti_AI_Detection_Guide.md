<!-- ENGINE DOC - brand-agnostic. {{TOKENS}} are filled by generator/build_brand.py from brand-profile.json. Topical examples in this document are illustrative only. -->

# {{PUBLICATION_NAME}} — Human Writing & Anti-AI Detection Guide

## Why This Document Exists

AI-generated content has become detectable — not just by automated tools, but by experienced readers, editors, and increasingly by search engines and AI answer models that penalize generic, statistically averaged writing. Wikipedia's own editorial community maintains a live reference document cataloguing the specific patterns that signal AI-generated text. The patterns are well-documented and consistent across models.

{{PUBLICATION_NAME}} content must not trigger these signals. This document pulls directly from established AI writing detection research and translates it into actionable writing rules for the {{PUBLICATION_NAME}} content system.

The goal is not to hide that the content was assisted by AI. The goal is to write content that reads like it was written by a real senior consultant who has genuine opinions, specific knowledge, and a distinctive voice. That is both the ethical standard and the quality standard.

---

## Hard Prohibition: No Em Dashes

Em dashes (—) are one of the most consistently identified markers of AI-generated text. Research and editorial analysis have documented that LLM output uses em dashes far more frequently than nonprofessional human writing of the same genre, and uses them in places where human writers would use commas, parentheses, or periods.

**The rule is absolute.** No em dashes appear anywhere in {{PUBLICATION_NAME}} content — not in headings, not in body copy, not in captions, not in lists.

**When you want to use an em dash, do this instead**

| Intended use | Replace with |
|---|---|
| Adding a parenthetical comment | Use actual parentheses or a new sentence |
| Creating a pause or emphasis | End the sentence and start a new short one |
| Setting off a clause for contrast | Use a comma or restructure the sentence |
| Separating a list item label from its description | Use a period, then begin the explanation as a new sentence |

**Example before (AI pattern)**
"India's talent pool — one of the deepest in the world for GCC hiring — makes this market unlike any other."

**Example after (human pattern)**
"India's talent pool is one of the deepest in the world for GCC hiring. That depth makes this market unlike any other."

---

## The AI Vocabulary Blacklist

Research tracking LLM output across millions of documents has identified a consistent set of words that AI models overuse regardless of topic. When these words appear in clusters, they strongly signal AI-generated content. {{PUBLICATION_NAME}} content must eliminate these words entirely.

### Prohibited AI Vocabulary (Full List)

**Significance-inflating words**
- Pivotal, crucial, vital, significant (as filler emphasis)
- Underscores, highlights, showcases (as verbs meaning "shows")
- Testament, indelible mark, enduring legacy
- Stands as, serves as, marks a shift, represents a shift

**Vague connective tissue**
- Additionally (especially at the start of a sentence)
- Furthermore, moreover (formal connectors that signal AI structure)
- It is worth noting that, it is important to remember that
- This underscores the importance of

**Promotional puffery**
- Vibrant, rich tapestry, nestled, in the heart of
- Robust, comprehensive, dynamic, innovative (as filler adjectives)
- Groundbreaking, renowned, cutting-edge, next-generation
- Boasts (as a replacement for "has")

**Superficial analysis markers**
- Fostering, cultivating, aligning with, resonating with
- Contributing to, highlighting its importance
- Ensuring, emphasizing (attached to the end of a sentence)
- Reflects broader, symbolizing its ongoing

**What to use instead**
Be specific. Every word on this list is a symptom of a sentence that lacks a specific, concrete claim. Replace them with the actual detail that makes the point.

**Example before (AI pattern)**
"India's GCC ecosystem is vibrant and robust, showcasing the nation's pivotal role in global capability development, underscoring its enduring significance."

**Example after (human pattern)**
"India now hosts more than 1,800 active GCCs generating roughly $65 billion in annual revenue. That scale does not happen by accident."

---

## Structural AI Tells to Eliminate

### The "Despite... Challenges" Formula

AI models consistently produce a "challenges" section that opens with "Despite its [positive trait], [subject] faces several challenges..." and closes with vague optimism. This formula is recognizable and signals AI output immediately.

**What to do instead**
Name the specific risk, explain the root cause, and be honest about the impact. Do not wrap every challenge section in a "but the future is bright" close.

**Banned structure**
"Despite its impressive growth, the India GCC market faces several challenges, including talent shortages and salary inflation. However, with the right approach, these challenges can be overcome."

**Approved approach**
"Two risks deserve specific attention. First, salary inflation for GCC roles in India ran at 9.5% in 2026, well ahead of the broader market. Second, the talent pool for AI, platform engineering, and cloud infrastructure roles is thin relative to demand. Neither of these makes the market unworkable. But both affect the timeline and cost assumptions in most planning models."

### The "Not Just X, But Y" Parallelism

AI models frequently use "not just... but also..." constructions to make points seem more layered than they are. These read as formulaic.

**Banned pattern**
"India is not just a cost destination. It is also a center of innovation and capability."

**Approved approach**
"The cost narrative was accurate five years ago. Today, most enterprise teams with India GCCs run full product and platform portfolios from those centers. The cost story is still real. The capability story is bigger."

### The Rule of Three (Overused)

AI models default to grouping things in threes regardless of whether three is the natural number. If two factors matter, name two. If four matter, name four. Never pad to reach a triple.

### Title Case in Headings

AI models capitalize every major word in headings. {{PUBLICATION_NAME}} headings use sentence case only. Only the first word and proper nouns are capitalized.

**Banned:** "Why India Became The World's Leading GCC Destination"
**Approved:** "Why India became the world's leading GCC destination"

### Elegant Variation (Synonym Cycling)

AI models use repetition-penalty algorithms that force them to cycle through synonyms rather than repeating a term. This creates awkward variation. If the right word is "GCC," use "GCC" again. Do not rotate between "global capability center," "offshore center," "delivery hub," and "capability unit" in the same paragraph.

---

## Human Writing Patterns to Apply Deliberately

The following techniques are drawn from the observed voice in {{BRAND_NAME}}'s pre-approved content samples. Use them intentionally.

### Contractions Signal Human Voice

Use contractions freely in conversational and analytical sections. Contractions make the prose accessible without sacrificing authority.

- Isn't, doesn't, aren't, won't, you're, it's, that's, here's, they've
- "Your hiring process isn't broken because India is hard. It's broken because the model doesn't match the market."

### Single-Sentence Paragraphs for Emphasis

A single sentence standing alone in its own paragraph signals emphasis. Use sparingly — one or two times per article.

"That is the part most planning documents skip."

"The numbers don't lie."

"Sound familiar?"

### Rhetorical Questions Mid-Paragraph

Drop a rhetorical question into the middle of a paragraph to interrupt the reader's passive reading and create active engagement. Do not answer the question immediately.

"Build a GCC from scratch? Take two years to reach steady-state delivery? Divert leadership attention you already don't have? Some organizations are ready for that. Most aren't."

### Parenthetical Personality

Short parenthetical asides add voice without breaking analytical flow.

"That timeline holds for most setups — which is usually longer than the initial business case assumed (mostly because the compliance setup takes longer than anyone plans for)."

"The talent pool in Bengaluru is deep. It is also the most competitive hiring market in the country (which is not a coincidence — those two things are inseparable)."

### Conversational Acknowledgment of Tension

Phrases that validate the reader's real-world pressure create trust and reduce the sterile distance of corporate content.

- "Here's where good intentions meet harsh reality."
- "Let's be honest about what you're dealing with."
- "But here's the catch."
- "Think about your current reality for a moment."

### Vivid Analogies for Complex Concepts

One well-placed metaphor makes a complex operational concept memorable. Use no more than one per article.

**Examples from approved content**
- "Standing up a GCC while your core business already runs at full speed can feel like trying to rewire a plane mid-flight."
- "Every extra week in the interview cycle increases drop-off risk. Good candidates don't wait."

---

## Statistical Specificity Over Vague Claims

One of the strongest markers of AI content is the replacement of specific facts with generic importance statements. The antidote is specificity.

**AI pattern (banned)**
"Industry data shows that companies that invest in structured hiring models see significantly better outcomes."

**Human pattern (required)**
"Replacement hiring accounted for roughly 40% of GCC recruitment activity in one 2026 period, according to Quess data. That rate signals a retention problem, not just a sourcing challenge."

The rule: every claim that implies data should either name the data or acknowledge that the specific figure is not available. Vague authority claims ("experts say," "research shows," "industry data indicates") are prohibited.

---

## The Specificity Test

Before publishing any paragraph, run this test. Ask: "Could this paragraph apply equally well to any company in any industry?" If the answer is yes, the paragraph is too generic and needs more specificity.

**Generic (fails the test)**
"Organizations that prioritize talent strategy see better outcomes across their global delivery footprint."

**Specific (passes the test)**
"GCCs that define role requirements before sourcing begins, rather than writing job descriptions after interviews start, consistently reach shortlist stage in fewer rounds. The difference is usually two to three weeks of hiring time per role."

---

## Pre-Publication Human Voice Check

Run these questions before submitting any article.

- [ ] Are there any em dashes anywhere in the article? (Zero tolerance)
- [ ] Does any paragraph contain three or more prohibited AI vocabulary words?
- [ ] Does the article use a "Despite... challenges... but the future is bright" section?
- [ ] Does any heading use title case instead of sentence case?
- [ ] Does the article cycle through synonyms for a core term instead of repeating it?
- [ ] Are there contractions in the conversational and analytical sections?
- [ ] Does the article contain at least one single-sentence paragraph for emphasis?
- [ ] Does the article have at least one rhetorical question mid-paragraph?
- [ ] Is every vague claim replaced with a specific, sourced statement or an honest acknowledgment?
- [ ] Would a senior consultant reading this feel like a peer wrote it?

---

*Document version: 1.0 — {{PUBLICATION_NAME}} Editorial Standards*
*Source research: Wikipedia — Signs of AI Writing; {{PUBLICATION_NAME}} Chat Log Analysis; Approved Article Voice Samples*

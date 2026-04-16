# Source Discovery And Citation Annotation

Use this file when the user wants the model to search for papers on its own and annotate claims with citations.

## Goal

Turn unsupported manuscript text into cited text without fabricating sources.

The correct order is:

1. Split the text into claims
2. Search for candidate papers
3. Inspect article content or abstracts
4. Build an evidence table
5. Insert citations
6. Rebuild the bibliography in the target profile

## Claim Splitting

Break the passage into the smallest units that need evidence:

- Factual claims
- Performance claims
- Historical or survey statements
- Method comparisons
- Definitions or taxonomies

Do not attach one citation block to a whole paragraph if only one sentence actually needs support.

## Search Strategy

For each unsupported claim:

1. Extract topic keywords, technical terms, and likely synonyms
2. Search using combinations of:
   - Core method or concept names
   - Domain nouns
   - Benchmark or dataset names
   - Known author names or venue names when available
3. Prefer:
   - Primary papers
   - Official publisher or DOI landing pages
   - arXiv only when no formal publication is available or the user accepts preprints
4. Keep a short candidate list before choosing what to cite

If the topic is specialized, open `references/domain-search-templates.md` and reuse the closest domain query pattern instead of improvising every search from scratch.

## Evidence Threshold

Before citing a paper, inspect at least one of:

- The abstract
- The publisher landing page with reliable metadata
- The accessible full text
- A trustworthy repository page that clearly identifies the publication

Use the full text when the sentence makes a narrow technical or quantitative claim. An abstract alone may be enough only for broad topic-positioning or high-level background claims.

## Evidence Table

For each newly discovered source, record:

- Claim being supported
- Why this paper is relevant
- What part was checked: abstract, landing page, or full text
- Any limits on what the paper actually supports
- Verified metadata: authors, year, title, venue, DOI or URL

## Annotation Rules

- Cite the narrowest valid source for each claim
- Prefer one strong citation over a padded citation cluster
- If multiple sources are needed, make sure each one contributes something distinct
- If the source only partially supports the sentence, rewrite the sentence or limit the claim
- If the evidence is weak, keep the claim uncited and mark it as unresolved

## Safe Rule

Never turn search hits into final citations without checking article content or a trustworthy metadata page first.

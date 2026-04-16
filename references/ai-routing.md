# Multi-AI Citation Routing

Use this file to keep citation work portable across multiple AI systems without changing the citation policy itself.

## Shared Rule

Keep one stable task packet and swap only the thin provider wrapper.

The shared packet should always include:

1. The citation task
2. The target journal or style profile
3. The manuscript excerpt or bibliography
4. The normalized source inventory, if any already exists
5. The required output schema
6. The no-fabrication rule
7. Whether the provider is allowed to run live literature search or must emit a search packet

## Search Modes

### Live Search Mode

Use this when the provider can browse or search directly.

- Break the passage into claims that need support
- Search for candidate papers
- Open the landing page, abstract, or full text before citing
- Build a compact evidence table before rewriting the paragraph

### Search Packet Mode

Use this when the provider cannot browse.

- Emit search queries for each unsupported claim
- Suggest likely paper titles, venues, or keywords to verify
- Mark which claims still require real article inspection
- Do not pretend the search has already been completed

## Provider Routing

### Codex or ChatGPT

- Good default for inline manuscript edits and structured reference cleanup
- Prefer when the user wants revised prose plus matched bibliography entries
- When browsing is available, use them for live source discovery plus citation insertion

### Claude

- Useful when the user wants conservative claim-to-source matching and long-form source reasoning
- Prefer when uncertainty handling matters more than aggressive completion
- If browsing is unavailable, use Claude to produce a careful search packet and evidence map

### Gemini

- Useful when the source material includes PDFs, screenshots, or mixed visual-text inputs
- Prefer strongly labeled output sections so the result stays comparable to other providers
- Useful when search results include screenshots, PDFs, or article figures that need inspection

### DeepSeek, Qwen, or similar reasoning models

- Useful for metadata normalization, duplicate detection, and consistency sweeps
- Keep the prompt packet short and explicit
- If they cannot browse, use them after search for ranking candidates, deduplicating sources, and checking claim coverage

## Cross-Provider Comparison

When the same task is run across multiple AI assistants, compare results in this order:

1. Metadata accuracy
2. Match between in-text citations and bibliography entries
3. Match between the cited sentence and what the article content actually supports
4. Match to the selected journal or style profile
5. Handling of unresolved metadata
6. Formatting polish

If outputs disagree, prefer the version better grounded in the provided source metadata.

## Safe Rule

Do not let provider-specific phrasing change the citation standard, source inventory, search evidence boundary, or uncertainty policy.

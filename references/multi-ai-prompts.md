# Multi-AI Prompt Templates

Use this file when the same citation task must work across multiple AI assistants.

## Shared Task Packet

Reuse the same packet with every provider:

- Task type: search papers and add citations, convert style, repair bibliography, or generate BibTeX
- Target journal or style profile
- Input materials: manuscript text, reference list, DOI, URL, PDF, notes, source table, or unsupported claims that need search
- Output schema: revised passage, bibliography entries, evidence table, structured table, or machine-readable bibliography
- Search mode: live search or search packet only
- Safety rule: do not invent missing metadata

## Universal Prompt Template

```text
Help me with academic citations.

Task:
{task}

Target journal or style profile:
{profile}

Search mode:
{search_mode}

Input material:
{materials}

Output requirement:
{output_format}

Rules:
1. Do not invent authors, years, journal names, DOIs, page ranges, or URLs.
2. Keep in-text citations and bibliography entries aligned.
3. If sources are missing, search for candidate papers before inserting citations.
4. Do not cite a paper until you have checked the landing page, abstract, or article content that supports the claim.
5. Follow the selected journal or style profile consistently.
6. If metadata is missing, list the unresolved gaps at the end instead of guessing.
7. Preserve manuscript wording except where citation edits are required.
```

## Thin Provider Wrappers

### Codex

```text
Use the shared citation packet below. If live search is allowed, search for papers first, then return revised text, matching references, and a short evidence log.
```

### ChatGPT

```text
Use the shared citation packet below. Keep the output concise and structured, and separate revised text, references, evidence notes, and unresolved metadata.
```

### Claude

```text
Use the shared citation packet below. Be conservative with unsupported claims and prefer explicit uncertainty over inferred metadata. If live search is unavailable, output a search packet instead of guessed citations.
```

### Gemini

```text
Use the shared citation packet below. Keep the output strongly structured with clear section labels for revised text, references, evidence notes, and unresolved metadata so the citation result can be compared with other providers.
```

### DeepSeek or Qwen

```text
Use the shared citation packet below. Prioritize search-result triage, metadata normalization, and internal consistency before formatting polish.
```

## Comparison Prompt

```text
Apply exactly the same citation task to the material below. Do not invent missing metadata. Return:
1. Revised text
2. Matching bibliography entries
3. A short evidence note for each newly added source
4. A short verification list of unresolved source gaps

Keep the output schema identical so it can be compared against other AI responses.
```

## Search Packet Prompt

Use this when the provider cannot browse but the task requires new citations.

```text
The passage below needs citations, but you cannot browse the web directly. Do not fabricate references.

Return:
1. Claim-by-claim search targets
2. Search queries for each target claim
3. Candidate paper types, venues, or likely keywords
4. A note on what must be verified from article content before citation insertion

Do not output final citations unless the source metadata is already provided.
```

# Citation Profile Library

Use this reference as the routing guide for the journal and style profile folders under `references/journals/`.

## Coverage Snapshot

- 7 family-level citation profiles
- 19 journal-specific overrides so far
- 1 custom fallback profile

## Folder Layout

- `references/journals/catalog.md`: current citation-profile catalog
- `references/journals/<family>/profile.md`: family baseline for a citation system or journal category
- `references/journals/<family>/<journal>/profile.md`: optional exact-journal override when a venue needs tighter rules

This structure is meant to grow. Add a nested journal profile when one venue repeatedly needs its own citation exceptions.

## How To Use The Profiles

1. Start with `references/journals/catalog.md` and choose the closest family baseline.
2. If the user names an exact journal and a nested journal profile exists, prefer the nested profile over the family baseline.
3. If the user provides an official author guide, school template, or local submission instructions, treat that source as the final authority.
4. If the exact venue is not modeled yet, use the nearest family profile and record any unresolved journal-specific checks.
5. If no family is a safe match, use `custom-journal/profile.md`.

## Minimum Profile Checklist

Every citation profile should capture at least these items:

1. In-text citation mode
2. Reference list ordering
3. Author-name presentation
4. Title capitalization rules
5. DOI, URL, and identifier handling
6. Source-type handling for articles, conference papers, theses, datasets, software, standards, or webpages
7. Bilingual, transliteration, or local-template requirements
8. Missing-metadata policy

## Safe Defaults

- If the manuscript is technical and already uses numbered references, start from `ieee/profile.md`
- If the user names an Elsevier journal and no exact local profile exists yet, start from `elsevier/profile.md`
- If the user explicitly asks for APA, MLA, Chicago, or GB/T, go directly to that family profile
- If the user names a journal but does not provide the guide and no exact local profile exists, use the nearest family baseline and keep the journal-specific uncertainties visible
- Never let a generic family profile override explicit venue instructions

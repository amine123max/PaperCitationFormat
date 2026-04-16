# Official Citation Assets

This folder stores downloadable citation-format assets that help the skill get closer to real submission-facing formatting behavior.

## Design Goal

Use this asset layer when "format realism" matters more than a purely prompt-based citation rewrite.

The repository intentionally separates:

- small citation assets that are safe to vendor locally, such as CSL files
- larger or more frequently changing upstream packages that should be refreshed from official sources

## What Lives Here

- `FAMILY_ASSET_INDEX.md`: human-readable overview of the current asset library
- `citation-asset-index.json`: machine-readable manifest for refresh or validation workflows
- `csl/`: locally cached CSL styles from the official Citation Style Language style repository
- `templates/`: locally cached family-level bibliography/template packages from official sources when practical

## Current Scope

- CSL assets:
  - IEEE
  - APA
  - Chicago Author-Date
  - MLA
  - GB/T 7714-2015 numeric
  - GB/T 7714-2015 author-date
- template packages:
  - IEEEtran
  - elsarticle

## Why This Helps

- CSL files provide closer style rendering for processors that support CSL
- official template packages provide real `.bst`, bibliography, or journal-package assets instead of relying only on prose descriptions
- the manifest makes it clear which assets come from official or curated upstream sources and what still requires manual journal verification

## Refresh Workflow

Use:

```powershell
python scripts/download_citation_assets.py
```

To refresh only one family:

```powershell
python scripts/download_citation_assets.py --family ieee
python scripts/download_citation_assets.py --family elsevier
```

If your environment uses a TLS-inspecting proxy and certificate verification fails:

```powershell
python scripts/download_citation_assets.py --allow-insecure-fallback
```

## Safe Rule

These assets improve formatting realism, but they do not replace journal-specific author-guide checks. A local asset can help reproduce a style more faithfully; it does not prove full submission compliance by itself.

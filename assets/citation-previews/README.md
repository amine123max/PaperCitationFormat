# Citation Preview Assets

This folder contains LaTeX-based preview assets for the README gallery.

## Generated Folders

Each preview folder now follows the same pattern used by `Journal-manuscript`:

- `official_preview.tex`
- `official_preview.pdf`
- `official_preview.png`

Current folders:

- `search-showcase/`
- `ieee/single-column/`
- `ieee/double-column/`
- `apa/single-column/`
- `apa/double-column/`
- `chicago-author-date/single-column/`
- `chicago-author-date/double-column/`
- `mla/single-column/`
- `mla/double-column/`
- `gbt-7714-numeric/single-column/`
- `gbt-7714-numeric/double-column/`
- `gbt-7714-author-date/single-column/`
- `gbt-7714-author-date/double-column/`

## Source Of Truth

The preview assets are generated from:

- `assets/citation-previews/showcase-data/paper-search-showcase.csl.json`
- local CSL files under `assets/official-citation-assets/csl/`
- `scripts/render_citation_previews.py`

All citation-style previews are rendered from the same 20-paper showcase bibliography.

## Regenerate

```powershell
python scripts/render_citation_previews.py
```

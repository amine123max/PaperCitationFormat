# Paper Citation Format

[English](README.md) | [Chinese](README.zh-CN.md)

![openai](https://img.shields.io/badge/openai-0A0A0A?style=flat-square&logo=openai&logoColor=white) ![citations](https://img.shields.io/badge/citation-format-0F766E?style=flat-square) ![multi-ai](https://img.shields.io/badge/multi--ai-routing-1D4ED8?style=flat-square) ![latex](https://img.shields.io/badge/latex-preview-166534?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-7C3AED?style=flat-square)

## Description

Paper Citation Format is a Codex skill package for active literature search, claim-to-source citation mapping, bibliography cleanup, and journal-aware reference formatting.

It is designed for workflows where the user may provide only a paragraph, a claim list, an incomplete bibliography, or a target journal, and the skill must:

- search for relevant papers
- verify what each source actually supports
- rewrite in-text citations and reference entries together
- keep the output aligned with the selected style or journal profile

The repository also includes:

- local CSL assets for higher-fidelity citation rendering
- family and journal citation profiles
- LaTeX-based official preview artifacts stored as `official_preview.tex`, `official_preview.pdf`, and `official_preview.png`

## Quick Start

Typical prompts:

- `Use $paper-citation-format to search papers for this paragraph and add IEEE citations.`
- `Use $paper-citation-format to convert these references to APA 7.`
- `Use $paper-citation-format for journal=automatica and keep the bibliography consistent with the journal profile.`
- `Use $paper-citation-format to clean this reference list and remove duplicate entries.`

## Usage

Recommended usage flow:

1. State the task clearly:
   - search for sources
   - add missing citations
   - convert a citation style
   - clean a bibliography
   - generate BibTeX or another structured format
2. Lock the target format:
   - `journal=ieee-tro`
   - `journal=automatica`
   - `journal=elsevier`
   - `style=APA 7`
   - `style=GB/T 7714-2015`
3. Provide the working material:
   - manuscript paragraph
   - existing references
   - DOI, URL, or PDFs
   - claim list or notes
4. Request the output form you want:
   - revised paragraph
   - reference list only
   - evidence table
   - BibTeX

## Official Preview Gallery

The repository ships LaTeX-based preview artifacts for the paper-search showcase and the supported citation styles.

All citation-style previews below are rendered from the same 20-paper showcase bibliography. Each style is exported in both `single-column` and `double-column` form.

<table>
  <tr>
    <td align="center" valign="top">
      <strong>Search Showcase</strong><br/>
      <img src="assets/citation-previews/search-showcase/official_preview.png" alt="Search showcase preview" width="420"/><br/>
      20 searched-paper examples rendered as a LaTeX overview page.
    </td>
    <td></td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>IEEE Single-Column</strong><br/>
      <img src="assets/citation-previews/ieee/single-column/official_preview.png" alt="IEEE single-column citation preview" width="420"/><br/>
      IEEE preview rendered from all 20 showcase entries in single-column layout.
    </td>
    <td align="center" valign="top">
      <strong>IEEE Double-Column</strong><br/>
      <img src="assets/citation-previews/ieee/double-column/official_preview.png" alt="IEEE double-column citation preview" width="420"/><br/>
      IEEE preview rendered from all 20 showcase entries in double-column layout.
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>APA 7 Single-Column</strong><br/>
      <img src="assets/citation-previews/apa/single-column/official_preview.png" alt="APA single-column citation preview" width="420"/><br/>
      APA 7 preview rendered from all 20 showcase entries in single-column layout.
    </td>
    <td align="center" valign="top">
      <strong>APA 7 Double-Column</strong><br/>
      <img src="assets/citation-previews/apa/double-column/official_preview.png" alt="APA double-column citation preview" width="420"/><br/>
      APA 7 preview rendered from all 20 showcase entries in double-column layout.
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>Chicago Author-Date Single-Column</strong><br/>
      <img src="assets/citation-previews/chicago-author-date/single-column/official_preview.png" alt="Chicago single-column citation preview" width="420"/><br/>
      Chicago Author-Date preview rendered in single-column layout.
    </td>
    <td align="center" valign="top">
      <strong>Chicago Author-Date Double-Column</strong><br/>
      <img src="assets/citation-previews/chicago-author-date/double-column/official_preview.png" alt="Chicago double-column citation preview" width="420"/><br/>
      Chicago Author-Date preview rendered in double-column layout.
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>MLA 9 Single-Column</strong><br/>
      <img src="assets/citation-previews/mla/single-column/official_preview.png" alt="MLA single-column citation preview" width="420"/><br/>
      MLA 9 preview rendered in single-column layout.
    </td>
    <td align="center" valign="top">
      <strong>MLA 9 Double-Column</strong><br/>
      <img src="assets/citation-previews/mla/double-column/official_preview.png" alt="MLA double-column citation preview" width="420"/><br/>
      MLA 9 preview rendered in double-column layout.
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>GB/T 7714-2015 Numeric Single-Column</strong><br/>
      <img src="assets/citation-previews/gbt-7714-numeric/single-column/official_preview.png" alt="GB/T numeric single-column citation preview" width="420"/><br/>
      GB/T 7714-2015 numeric preview rendered in single-column layout.
    </td>
    <td align="center" valign="top">
      <strong>GB/T 7714-2015 Numeric Double-Column</strong><br/>
      <img src="assets/citation-previews/gbt-7714-numeric/double-column/official_preview.png" alt="GB/T numeric double-column citation preview" width="420"/><br/>
      GB/T 7714-2015 numeric preview rendered in double-column layout.
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>GB/T 7714-2015 Author-Date Single-Column</strong><br/>
      <img src="assets/citation-previews/gbt-7714-author-date/single-column/official_preview.png" alt="GB/T author-date single-column citation preview" width="420"/><br/>
      GB/T 7714-2015 author-date preview rendered in single-column layout.
    </td>
    <td align="center" valign="top">
      <strong>GB/T 7714-2015 Author-Date Double-Column</strong><br/>
      <img src="assets/citation-previews/gbt-7714-author-date/double-column/official_preview.png" alt="GB/T author-date double-column citation preview" width="420"/><br/>
      GB/T 7714-2015 author-date preview rendered in double-column layout.
    </td>
  </tr>
</table>

## Installation

Use the folder name `paper-citation-format`.

### Codex / OpenAI Native Skill Path

1. Copy this repository into your Codex skills directory.
2. Restart Codex if the skill does not appear immediately.

- Windows: `C:\Users\<username>\.codex\skills\paper-citation-format`
- macOS/Linux: `~/.codex/skills/paper-citation-format`

### Other AI Skill Libraries Or Wrapper-Based Runtimes

1. Place the same repository in the local skill or prompt-library path used by your wrapper.
2. Point the wrapper or gateway at the repository root.
3. Load the matching provider config under `agents/`.

Suggested shared install path if you maintain one local multi-AI skill library:

- Windows: `C:\Users\<username>\AI-Skills\paper-citation-format`
- macOS/Linux: `~/ai-skills/paper-citation-format`

Provider portability entry points:

- Claude wrappers: `agents/anthropic.yaml`
- Gemini wrappers: `agents/gemini.yaml`
- OpenRouter adapters: `agents/openrouter.yaml`
- Local LLM gateways: `agents/local-llm.yaml`
- Shared loading contract: `agents/shared-citation-loading.yaml`

Optional maintenance:

```powershell
python scripts/download_citation_assets.py
python scripts/download_citation_assets.py --allow-insecure-fallback
python scripts/render_citation_previews.py
```

## License

This repository is released under the MIT License. See [LICENSE](LICENSE) for the full text.

#!/usr/bin/env python3
"""Build LaTeX-based citation preview assets."""

from __future__ import annotations

import json
import pathlib
import re
import subprocess
import tempfile


ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "assets" / "citation-previews" / "showcase-data" / "paper-search-showcase.csl.json"
OUTPUT_DIR = ROOT / "assets" / "citation-previews"
CSL_DIR = ROOT / "assets" / "official-citation-assets" / "csl"

STYLE_SPECS = [
    ("ieee", "IEEE", CSL_DIR / "ieee.csl", "0F766E"),
    ("apa", "APA 7", CSL_DIR / "apa.csl", "1D4ED8"),
    ("chicago-author-date", "Chicago Author-Date", CSL_DIR / "chicago-author-date.csl", "92400E"),
    ("mla", "MLA 9", CSL_DIR / "modern-language-association.csl", "7C2D12"),
    ("gbt-7714-numeric", "GB/T 7714-2015 Numeric", CSL_DIR / "china-national-standard-gb-t-7714-2015-numeric.csl", "166534"),
    ("gbt-7714-author-date", "GB/T 7714-2015 Author-Date", CSL_DIR / "china-national-standard-gb-t-7714-2015-author-date.csl", "14532D"),
]


def load_entries() -> list[dict]:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def sanitize_entries(entries: list[dict]) -> list[dict]:
    allowed = {
        "id",
        "type",
        "title",
        "author",
        "issued",
        "container-title",
        "page",
        "volume",
        "issue",
        "DOI",
        "URL",
        "publisher",
        "event-place",
    }
    return [{k: v for k, v in entry.items() if k in allowed} for entry in entries]


def render_bibliography(csl_path: pathlib.Path, entries: list[dict]) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp_dir_name:
        tmp_dir = pathlib.Path(tmp_dir_name)
        bib_path = tmp_dir / "showcase.json"
        md_path = tmp_dir / "showcase.md"
        bib_path.write_text(json.dumps(sanitize_entries(entries), ensure_ascii=False, indent=2), encoding="utf-8")
        nocite_lines = "\n".join(f"  @{entry['id']}" for entry in entries)
        md_path.write_text(f"---\nnocite: |\n{nocite_lines}\n---\n", encoding="utf-8")
        result = subprocess.run(
            [
                "pandoc",
                str(md_path),
                "--citeproc",
                "--csl",
                str(csl_path),
                "--bibliography",
                str(bib_path),
                "--columns=95",
                "--to=plain",
            ],
            capture_output=True,
            check=True,
        )
    text = result.stdout.decode("utf-8", errors="replace").strip()
    if text.lower().startswith("references"):
        text = text.split("\n", 1)[1].strip()
    blocks = []
    current: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            if current:
                blocks.append(" ".join(current))
                current = []
            continue
        current.append(stripped)
    if current:
        blocks.append(" ".join(current))
    if len(blocks) != len(entries):
        raise ValueError(f"Expected {len(entries)} bibliography entries, but rendered {len(blocks)} using {csl_path.name}.")
    return blocks


def escape_latex(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(ch, ch) for ch in text)


def latexify_text(text: str) -> str:
    url_pattern = re.compile(r"https?://\S+")
    parts = []
    last = 0
    for match in url_pattern.finditer(text):
        parts.append(escape_latex(text[last:match.start()]))
        parts.append(r"\url{" + match.group(0) + "}")
        last = match.end()
    parts.append(escape_latex(text[last:]))
    return "".join(parts)


def normalize_preview_text(text: str) -> str:
    replacements = {
        "等.": "et al.",
        "等": "et al.",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def style_preview_tex(title: str, accent_hex: str, bibliography_blocks: list[str], layout_mode: str) -> str:
    normalized_blocks = [normalize_preview_text(block) for block in bibliography_blocks]
    body = "\n\n".join(r"\noindent " + latexify_text(block) + r"\par" for block in normalized_blocks)
    if layout_mode == "single-column":
        docclass = r"\documentclass[8pt]{article}"
        geometry = r"\usepackage[a4paper,margin=0.35in]{geometry}"
        layout_settings = r"""
\pagestyle{empty}
\setlength{\parskip}{0.14em}
\setlength{\parindent}{0pt}
\raggedright
\sloppy
\emergencystretch=1em
\fontsize{5.6pt}{6.0pt}\selectfont
"""
    elif layout_mode == "double-column":
        docclass = r"\documentclass[8pt,twocolumn]{article}"
        geometry = r"\usepackage[a4paper,margin=0.35in,columnsep=0.2in]{geometry}"
        layout_settings = r"""
\pagestyle{empty}
\setlength{\parskip}{0.08em}
\setlength{\parindent}{0pt}
\raggedright
\sloppy
\emergencystretch=1em
\fontsize{5.2pt}{5.7pt}\selectfont
"""
    else:
        raise ValueError(f"Unsupported layout mode: {layout_mode}")

    masthead = title
    layout_label = "Single-column" if layout_mode == "single-column" else "Double-column"
    return rf"""{docclass}
{geometry}
\usepackage{{fontspec}}
\usepackage{{xeCJK}}
\usepackage{{hyperref}}
\usepackage{{xurl}}
\usepackage{{fancyhdr}}
\setmainfont{{Times New Roman}}
\setCJKmainfont{{SimSun}}
\hypersetup{{hidelinks}}
{layout_settings}
\pagestyle{{fancy}}
\fancyhf{{}}
\fancyhead[L]{{\textsc{{{escape_latex(masthead)}}}}}
\fancyhead[R]{{{escape_latex(layout_label)}}}
\renewcommand{{\headrulewidth}}{{0.4pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\begin{{document}}
\thispagestyle{{fancy}}
\vspace*{{0.6em}}
\begin{{center}}
{{\large\bfseries References\par}}
\vspace{{0.15em}}
{{\normalsize Rendered from local CSL assets with pandoc citeproc and XeLaTeX\par}}
\end{{center}}
\vspace{{0.25em}}
\hrule
\vspace{{0.45em}}
{body}
\end{{document}}
"""


def showcase_tex(entries: list[dict]) -> str:
    rows = []
    for idx, entry in enumerate(entries, start=1):
        title = escape_latex(entry["title"])
        domain = escape_latex(entry["domain"])
        year = entry["issued"]["date-parts"][0][0]
        source = escape_latex(entry["source_label"])
        rows.append(rf"{idx} & {domain} & {title} & {year} & {source} \\")
    table_rows = "\n".join(rows)
    return rf"""\documentclass[10pt]{{article}}
\usepackage[a4paper,landscape,margin=1.2cm]{{geometry}}
\usepackage{{fontspec}}
\usepackage{{xeCJK}}
\usepackage{{fancyhdr}}
\usepackage{{tabularx}}
\usepackage{{array}}
\usepackage{{booktabs}}
\setmainfont{{Times New Roman}}
\setCJKmainfont{{SimSun}}
\pagestyle{{fancy}}
\fancyhf{{}}
\fancyhead[L]{{\textsc{{Paper Search Showcase}}}}
\fancyhead[R]{{Representative Literature Set}}
\renewcommand{{\headrulewidth}}{{0.4pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\renewcommand{{\arraystretch}}{{1.18}}
\begin{{document}}
\thispagestyle{{fancy}}
\vspace*{{0.8em}}
\noindent{{\Huge\bfseries Representative Literature Set\par}}
\vspace{{0.25em}}
{{\large 20 searched-paper citation examples used to render the README gallery\par}}
\vspace{{0.9em}}
\small
\begin{{tabularx}}{{\linewidth}}{{>{{\raggedright\arraybackslash}}p{{0.6cm}} >{{\raggedright\arraybackslash}}p{{2.6cm}} X >{{\centering\arraybackslash}}p{{1.1cm}} >{{\raggedright\arraybackslash}}p{{2.1cm}}}}
\toprule
\textbf{{\#}} & \textbf{{Domain}} & \textbf{{Paper}} & \textbf{{Year}} & \textbf{{Source}} \\
\midrule
{table_rows}
\bottomrule
\end{{tabularx}}
\end{{document}}
"""


def build_preview(tex_content: str, out_dir: pathlib.Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    tex_path = out_dir / "official_preview.tex"
    pdf_path = out_dir / "official_preview.pdf"
    png_path = out_dir / "official_preview.png"
    tex_path.write_text(tex_content, encoding="utf-8")

    subprocess.run(
        ["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name],
        cwd=out_dir,
        capture_output=True,
        check=True,
    )
    subprocess.run(
        ["pdftoppm", "-singlefile", "-png", "-r", "180", pdf_path.name, "official_preview"],
        cwd=out_dir,
        capture_output=True,
        check=True,
    )
    if not png_path.exists():
        raise FileNotFoundError(f"Expected preview image not found: {png_path}")

    for suffix in (".aux", ".log", ".out"):
        extra = out_dir / f"official_preview{suffix}"
        if extra.exists():
            extra.unlink()


def remove_flat_preview_files(style_dir: pathlib.Path) -> None:
    for suffix in (".tex", ".pdf", ".png"):
        old = style_dir / f"official_preview{suffix}"
        if old.exists():
            old.unlink()


def main() -> None:
    entries = load_entries()
    build_preview(showcase_tex(entries), OUTPUT_DIR / "search-showcase")
    for slug, title, csl_path, accent in STYLE_SPECS:
        style_root = OUTPUT_DIR / slug
        style_root.mkdir(parents=True, exist_ok=True)
        remove_flat_preview_files(style_root)
        blocks = render_bibliography(csl_path, entries)
        build_preview(style_preview_tex(title, accent, blocks, "single-column"), style_root / "single-column")
        build_preview(style_preview_tex(title, accent, blocks, "double-column"), style_root / "double-column")
    print(f"Built LaTeX citation preview assets under {OUTPUT_DIR}")


if __name__ == "__main__":
    main()

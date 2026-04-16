#!/usr/bin/env python3
"""Download or refresh citation assets declared in the local manifest."""

from __future__ import annotations

import argparse
import json
import pathlib
import ssl
import sys
import urllib.request
import urllib.error


ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "assets" / "official-citation-assets" / "citation-asset-index.json"


def load_manifest() -> list[dict]:
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return data["assets"]


def download(url: str, dest: pathlib.Path, allow_insecure_fallback: bool = False) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        with urllib.request.urlopen(url) as response:
            content = response.read()
    except urllib.error.URLError as exc:
        reason = getattr(exc, "reason", None)
        if not allow_insecure_fallback or not isinstance(reason, ssl.SSLCertVerificationError):
            raise
        context = ssl._create_unverified_context()
        with urllib.request.urlopen(url, context=context) as response:
            content = response.read()
    dest.write_bytes(content)


def main() -> int:
    parser = argparse.ArgumentParser(description="Download citation assets for PaperCitationFormat.")
    parser.add_argument("--family", help="Only download assets for one family, e.g. ieee or elsevier.")
    parser.add_argument("--category", help="Only download one category, e.g. csl or template-package.")
    parser.add_argument("--dry-run", action="store_true", help="Print selected assets without downloading them.")
    parser.add_argument(
        "--allow-insecure-fallback",
        action="store_true",
        help="Retry with an unverified TLS context when certificate verification fails, useful behind intercepting proxies.",
    )
    args = parser.parse_args()

    assets = load_manifest()
    selected = []
    for asset in assets:
        if args.family and asset["family"] != args.family:
            continue
        if args.category and asset["category"] != args.category:
            continue
        selected.append(asset)

    if not selected:
        print("No assets matched the requested filters.", file=sys.stderr)
        return 1

    for asset in selected:
        rel_path = pathlib.Path(asset["local_path"])
        dest = ROOT / rel_path
        if args.dry_run:
            print(f"[dry-run] {asset['id']} -> {dest}")
            continue
        print(f"Downloading {asset['id']} -> {dest}")
        download(asset["download_url"], dest, allow_insecure_fallback=args.allow_insecure_fallback)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

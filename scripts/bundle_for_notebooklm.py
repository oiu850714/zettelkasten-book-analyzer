#!/usr/bin/env python3
"""Bundle a Zettelkasten vault into a flat folder of merged Markdown files for NotebookLM.

Default (--mode grouped):
  - 00_Meta_Docs.md          : Root-level Markdown files (README, AGENTS, SKILL, STYLE_GUIDE, ...)
  - 00_Master_Index.md       : 00_Index/Index.md (and any other non-MOC files in 00_Index/)
  - 02_Synthesis.md          : 02_Synthesis/SYN_Index.md + all synthesis notes
  - MOC_<Topic>.md           : Matching 00_Index/MOC/MOC_<Topic>.md + all cards in 01_Cards/<Topic>/
  - 99_Sources_Markdown.md   : Markdown files inside 99_Sources/ (optional, included by default)

Single-file (--mode single):
  - Zettelkasten_All_In_One.md : Everything merged into a single Markdown file.

Usage:
  python3 scripts/bundle_for_notebooklm.py
  python3 scripts/bundle_for_notebooklm.py --mode single
  python3 scripts/bundle_for_notebooklm.py --output /tmp/zk_export --no-sources
"""

from __future__ import annotations

import argparse
import re
import shutil
from datetime import datetime
from pathlib import Path


def natural_sort_key(path: Path) -> list[int | str]:
    """Sort filenames naturally (e.g., J01, J02, ..., J10)."""
    parts = re.split(r"(\d+)", str(path).lower())
    return [int(p) if p.isdigit() else p for p in parts]


def estimate_word_count(text: str) -> int:
    """Roughly estimate word count across English words and CJK characters."""
    cjk_chars = len(re.findall(r"[\u4e00-\u9fff\u3400-\u4dbf]", text))
    non_cjk_words = len(re.findall(r"[A-Za-z0-9_]+", text))
    return cjk_chars + non_cjk_words


def build_bundle_content(
    bundle_title: str,
    files: list[Path],
    vault_root: Path,
) -> str:
    """Concatenate files with a header, file index, and clear per-file delimiters."""
    rel_paths = [f.relative_to(vault_root).as_posix() for f in files]
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines: list[str] = [
        f"# {bundle_title}",
        "",
        f"> Exported for NotebookLM on {generated_at} | Total files: {len(files)}",
        "",
        "## Included Files",
        "",
    ]
    for rel in rel_paths:
        lines.append(f"- `{rel}`")
    lines.append("")

    for file_path, rel in zip(files, rel_paths):
        content = file_path.read_text(encoding="utf-8").strip()
        lines.extend(
            [
                "",
                "================================================================================",
                f"FILE: {rel}",
                "================================================================================",
                "",
                content,
                "",
            ]
        )

    return "\n".join(lines).rstrip() + "\n"


def collect_groups(vault_root: Path, include_sources: bool) -> tuple[list[tuple[str, str, list[Path]]], list[Path]]:
    """Discover vault structure and return ordered (output_filename, title, [files]) groups."""
    groups: list[tuple[str, str, list[Path]]] = []
    skipped_non_md_sources: list[Path] = []

    # 1. Root-level meta docs (README, AGENTS, SKILL, STYLE_GUIDE, etc.)
    preferred_order = ["README.md", "AGENTS.md", "SKILL.md", "STYLE_GUIDE.md"]
    root_mds = [p for p in vault_root.glob("*.md") if p.is_file()]
    root_mds.sort(
        key=lambda p: (
            preferred_order.index(p.name) if p.name in preferred_order else len(preferred_order),
            natural_sort_key(p),
        )
    )
    if root_mds:
        groups.append(("00_Meta_Docs.md", "Vault Meta Docs (README / AGENTS / SKILL / STYLE_GUIDE)", root_mds))

    # 2. Master index files directly inside 00_Index/
    index_dir = vault_root / "00_Index"
    if index_dir.is_dir():
        index_mds = sorted([p for p in index_dir.glob("*.md") if p.is_file()], key=natural_sort_key)
        if index_mds:
            groups.append(("00_Master_Index.md", "Master Index (00_Index)", index_mds))

    # 3. Synthesis notes (02_Synthesis/)
    syn_dir = vault_root / "02_Synthesis"
    if syn_dir.is_dir():
        syn_mds = [p for p in syn_dir.rglob("*.md") if p.is_file()]
        syn_mds.sort(key=lambda p: (0 if p.name == "SYN_Index.md" else 1, natural_sort_key(p)))
        if syn_mds:
            groups.append(("02_Synthesis.md", "Cross-Work Synthesis Notes (02_Synthesis)", syn_mds))

    # 4. Pair each MOC in 00_Index/MOC/ with its matching folder in 01_Cards/
    moc_dir = vault_root / "00_Index" / "MOC"
    cards_dir = vault_root / "01_Cards"

    moc_map: dict[str, Path] = {}
    if moc_dir.is_dir():
        for moc_file in moc_dir.glob("*.md"):
            if moc_file.is_file():
                stem = moc_file.stem
                topic = stem[4:] if stem.startswith("MOC_") else stem
                moc_map[topic] = moc_file

    card_topics: dict[str, Path] = {}
    if cards_dir.is_dir():
        for sub in cards_dir.iterdir():
            if sub.is_dir() and not sub.name.startswith("."):
                card_topics[sub.name] = sub

    all_topics = sorted(set(moc_map.keys()) | set(card_topics.keys()), key=lambda s: natural_sort_key(Path(s)))
    for topic in all_topics:
        topic_files: list[Path] = []
        if topic in moc_map:
            topic_files.append(moc_map[topic])
        if topic in card_topics:
            cards = sorted([p for p in card_topics[topic].rglob("*.md") if p.is_file()], key=natural_sort_key)
            topic_files.extend(cards)
        if topic_files:
            groups.append((f"MOC_{topic}.md", f"MOC & Cards: {topic}", topic_files))

    # Catch any loose .md directly under 01_Cards/
    if cards_dir.is_dir():
        loose_cards = sorted([p for p in cards_dir.glob("*.md") if p.is_file()], key=natural_sort_key)
        if loose_cards:
            groups.append(("01_Cards_Loose.md", "Uncategorized Cards (01_Cards)", loose_cards))

    # 5. Optional Markdown files inside 99_Sources/
    sources_dir = vault_root / "99_Sources"
    if include_sources and sources_dir.is_dir():
        source_mds = sorted([p for p in sources_dir.rglob("*.md") if p.is_file()], key=natural_sort_key)
        skipped_non_md_sources = sorted(
            [p for p in sources_dir.rglob("*") if p.is_file() and p.suffix.lower() != ".md" and not p.name.startswith(".")],
            key=natural_sort_key,
        )
        if source_mds:
            groups.append(("99_Sources_Markdown.md", "Reference Markdown Sources (99_Sources)", source_mds))

    return groups, skipped_non_md_sources


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Flatten a Zettelkasten vault into merged Markdown bundles for NotebookLM."
    )
    parser.add_argument(
        "--vault",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to the Zettelkasten vault root (default: parent of scripts/).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output flat directory (default: <vault>/export_notebooklm).",
    )
    parser.add_argument(
        "--mode",
        choices=["grouped", "single"],
        default="grouped",
        help="grouped = one file per MOC+Cards/Synthesis/Meta; single = one mega-file for the whole vault.",
    )
    parser.add_argument(
        "--no-sources",
        action="store_true",
        help="Exclude Markdown files in 99_Sources/.",
    )
    args = parser.parse_args()

    vault_root = args.vault.resolve()
    out_dir = (args.output or (vault_root / "export_notebooklm")).resolve()

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    groups, skipped_non_md = collect_groups(vault_root, include_sources=not args.no_sources)

    written_stats: list[tuple[str, int, int, int]] = []

    if args.mode == "single":
        all_files: list[Path] = []
        for _, _, files in groups:
            all_files.extend(files)
        out_name = "Zettelkasten_All_In_One.md"
        content = build_bundle_content("Zettelkasten Complete Vault", all_files, vault_root)
        out_path = out_dir / out_name
        out_path.write_text(content, encoding="utf-8")
        written_stats.append((out_name, len(all_files), estimate_word_count(content), out_path.stat().st_size))
    else:
        for out_name, title, files in groups:
            content = build_bundle_content(title, files, vault_root)
            out_path = out_dir / out_name
            out_path.write_text(content, encoding="utf-8")
            written_stats.append((out_name, len(files), estimate_word_count(content), out_path.stat().st_size))

    # Print summary report
    total_src_files = sum(s[1] for s in written_stats)
    total_words = sum(s[2] for s in written_stats)
    total_bytes = sum(s[3] for s in written_stats)

    print(f"Vault  : {vault_root}")
    print(f"Output : {out_dir}")
    print(f"Mode   : {args.mode}\n")
    print(f"{'Output File':<32} {'Src':>5} {'~Words':>10} {'Size':>10}")
    print("-" * 62)
    for name, count, words, size in written_stats:
        size_kb = f"{size / 1024:.1f} KB"
        flag = "  [!] >450k words" if words > 450_000 else ""
        print(f"{name:<32} {count:>5} {words:>10,} {size_kb:>10}{flag}")
    print("-" * 62)
    print(f"{'TOTAL (' + str(len(written_stats)) + ' files)':<32} {total_src_files:>5} {total_words:>10,} {total_bytes / 1024:.1f} KB")

    if len(written_stats) > 50:
        print("\n[!] Warning: Output exceeds NotebookLM Free tier limit of 50 sources. Consider --mode single.")

    if skipped_non_md:
        print("\nNon-Markdown files in 99_Sources/ (not merged; upload separately if needed):")
        for p in skipped_non_md:
            print(f"  - {p.relative_to(vault_root).as_posix()}")


if __name__ == "__main__":
    main()

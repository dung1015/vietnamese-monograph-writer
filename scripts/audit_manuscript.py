#!/usr/bin/env python3
"""First-pass structural and readability audit for Vietnamese Markdown monograph manuscripts."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from statistics import mean

SENTENCE_SPLIT = re.compile(r"(?<=[.!?。！？])\s+|(?<=[.!?])\n+")
WORD_RE = re.compile(r"\b[\wÀ-ỹ]+\b", re.UNICODE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$", re.MULTILINE)
PLACEHOLDER_PATTERNS = ["[CẦN NGUỒN]", "[CẦN KIỂM CHỨNG", "[CẦN DOI", "TODO", "FIXME"]
CAUSAL_TERMS = ["gây ra", "dẫn đến", "tác động đến", "ảnh hưởng đến", "quyết định", "làm cho", "khiến"]
FILLER_TERMS = ["có thể thấy rằng", "trong bối cảnh hiện nay", "vấn đề đặt ra là", "mang tính cấp thiết", "có vai trò quan trọng"]


def words(text: str) -> list[str]:
    return WORD_RE.findall(text)


def sentences(text: str) -> list[str]:
    cleaned = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    parts = [s.strip() for s in SENTENCE_SPLIT.split(cleaned) if s.strip()]
    return [s for s in parts if len(words(s)) > 3]


def audit_file(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    sent = sentences(text)
    lengths = [len(words(s)) for s in sent]
    headings = HEADING_RE.findall(text)
    placeholders = {p: text.count(p) for p in PLACEHOLDER_PATTERNS if p in text}
    causal_hits = {t: len(re.findall(re.escape(t), text, flags=re.IGNORECASE)) for t in CAUSAL_TERMS if re.search(re.escape(t), text, flags=re.IGNORECASE)}
    filler_hits = {t: len(re.findall(re.escape(t), text, flags=re.IGNORECASE)) for t in FILLER_TERMS if re.search(re.escape(t), text, flags=re.IGNORECASE)}
    long_sentences = [s for s in sent if len(words(s)) > 40]
    very_short_sections = []
    chunks = re.split(r"^#{2,6}\s+.+$", text, flags=re.MULTILINE)
    for chunk in chunks[1:]:
        if 0 < len(words(chunk)) < 80:
            very_short_sections.append(len(words(chunk)))
    return {
        "path": str(path),
        "word_count": len(words(text)),
        "sentence_count": len(sent),
        "avg_sentence_words": round(mean(lengths), 1) if lengths else 0,
        "long_sentence_count": len(long_sentences),
        "heading_count": len(headings),
        "placeholder_hits": placeholders,
        "causal_hits": causal_hits,
        "filler_hits": filler_hits,
        "very_short_section_count": len(very_short_sections),
    }


def render_report(results: list[dict[str, object]]) -> str:
    total_words = sum(int(r["word_count"]) for r in results)
    lines = [
        "# Manuscript Audit Report",
        "",
        f"Files audited: {len(results)}",
        f"Total words: {total_words}",
        "",
        "## Summary by file",
        "",
        "| File | Words | Avg sentence words | Long sentences | Placeholders | Causal terms | Filler terms |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in results:
        lines.append(
            f"| {Path(str(r['path'])).name} | {r['word_count']} | {r['avg_sentence_words']} | {r['long_sentence_count']} | {sum(dict(r['placeholder_hits']).values())} | {sum(dict(r['causal_hits']).values())} | {sum(dict(r['filler_hits']).values())} |"
        )
    lines.extend(["", "## Review notes", ""])
    for r in results:
        lines.append(f"### {Path(str(r['path'])).name}")
        if int(r["long_sentence_count"]) > 0:
            lines.append(f"- Split {r['long_sentence_count']} sentence(s) longer than 40 words.")
        if dict(r["placeholder_hits"]):
            lines.append(f"- Resolve placeholders: {dict(r['placeholder_hits'])}.")
        if dict(r["causal_hits"]):
            lines.append(f"- Check whether causal language is justified: {dict(r['causal_hits'])}.")
        if dict(r["filler_hits"]):
            lines.append(f"- Consider removing filler or administrative phrases: {dict(r['filler_hits'])}.")
        if int(r["very_short_section_count"]) > 0:
            lines.append(f"- {r['very_short_section_count']} section(s) may be underdeveloped.")
        if not any([int(r["long_sentence_count"]), dict(r["placeholder_hits"]), dict(r["causal_hits"]), dict(r["filler_hits"]), int(r["very_short_section_count"])]):
            lines.append("- No major first-pass issues detected by the heuristic audit.")
        lines.append("")
    lines.append("## Important limitation")
    lines.append("")
    lines.append("This is a heuristic audit. It cannot verify factual accuracy, citation validity, theoretical novelty, or methodological rigor. Use it before a substantive scholarly review, not instead of one.")
    return "\n".join(lines).strip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Vietnamese Markdown monograph manuscripts.")
    parser.add_argument("manuscript_path", help="Markdown file or folder containing .md files")
    parser.add_argument("--out", default="", help="Optional output report path")
    args = parser.parse_args()

    target = Path(args.manuscript_path)
    if not target.exists():
        raise SystemExit(f"Path not found: {target}")

    files = [target] if target.is_file() else sorted(target.glob("*.md"))
    if not files:
        raise SystemExit("No Markdown files found")

    results = [audit_file(p) for p in files]
    report = render_report(results)

    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report, encoding="utf-8")
        print(f"Audit report written to {out}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

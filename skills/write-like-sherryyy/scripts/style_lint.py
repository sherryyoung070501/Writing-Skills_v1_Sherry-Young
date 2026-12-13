#!/usr/bin/env python3
"""
Sherry Writing Skill - Style & Anti-AI Linter
Zero-dependency Python 3 checker for Chinese drafts.
Checks:
  1. Banned AI-isms, corporate buzzwords, and fence-sitting cliches
  2. Exclamation mark inflation
  3. Sentence-length variance & short-sentence breathing rhythm
  4. Mechanical paragraph opener repetition

Usage:
  python scripts/style_lint.py path/to/draft.md
  python scripts/style_lint.py path/to/draft.md --json
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

BANNED_AI_OPENERS = [
    "随着社会的不断发展",
    "随着时代的不断发展",
    "在这个快节奏的时代",
    "在当今信息爆炸的背景下",
    "在当今这个",
    "不可否认的是",
    "众所周知",
    "值得注意的是",
    "需要指出的是",
    "不难发现",
    "显而易见",
]

BANNED_BUZZWORDS = [
    "赋能",
    "抓手",
    "底层逻辑",
    "降维打击",
    "闭环",
    "颗粒度",
    "破圈",
    "干货满满",
    "一文读懂",
    "深度拆解",
    "天花板",
    "绝绝子",
    "狠狠爱了",
    "全方位",
    "多维度",
    "深层次",
    "高质量推进",
]

FENCE_SITTING_CLICHES = [
    "各有利弊",
    "相辅相成",
    "辩证地看待",
    "没有绝对的对错",
    "关键在于找到平衡点",
    "取长补短",
    "有机结合起来",
]

MOTIVATIONAL_SLOGANS = [
    "遇见更好的自己",
    "奔赴山海",
    "绽放属于自己的光芒",
    "向阳而生",
    "让我们一起拥抱未来",
    "活出真正的自己",
]

MECHANICAL_CONNECTORS = [
    "总而言之",
    "综上所述",
    "此外",
    "与此同时",
    "由此可见",
    "归根结底",
]


def split_sentences(text: str) -> list[str]:
    cleaned = re.sub(r"^#+\s.*$", "", text, flags=re.MULTILINE)
    cleaned = re.sub(r"`[^`]*`", "", cleaned)
    parts = re.split(r"[。！？!?…\n]+", cleaned)
    return [p.strip() for p in parts if len(p.strip()) >= 2]


def find_hits(lines: list[str], terms: list[str]) -> list[dict]:
    hits = []
    for idx, line in enumerate(lines, start=1):
        for term in terms:
            if term in line:
                hits.append({"line": idx, "term": term, "excerpt": line.strip()[:80]})
    return hits


def analyze_text(text: str) -> dict:
    lines = text.splitlines()
    non_empty_lines = [l.strip() for l in lines if l.strip() and not l.strip().startswith("#")]

    ai_opener_hits = find_hits(lines, BANNED_AI_OPENERS)
    buzzword_hits = find_hits(lines, BANNED_BUZZWORDS)
    fence_hits = find_hits(lines, FENCE_SITTING_CLICHES)
    slogan_hits = find_hits(lines, MOTIVATIONAL_SLOGANS)
    connector_hits = find_hits(lines, MECHANICAL_CONNECTORS)

    excl_count = text.count("！") + text.count("!")
    char_count = len(re.sub(r"\s+", "", text))
    sentences = split_sentences(text)
    sent_lengths = [len(s) for s in sentences]

    short_sentences = [l for l in sent_lengths if l <= 12]
    long_sentences = [l for l in sent_lengths if l >= 35]
    short_ratio = round(len(short_sentences) / len(sent_lengths), 3) if sent_lengths else 0.0
    stdev = round(statistics.pstdev(sent_lengths), 1) if len(sent_lengths) > 1 else 0.0

    warnings = []
    if ai_opener_hits:
        warnings.append(f"Detected {len(ai_opener_hits)} AI-style opener/filler phrase(s).")
    if buzzword_hits:
        warnings.append(f"Detected {len(buzzword_hits)} corporate/internet buzzword(s).")
    if fence_hits:
        warnings.append(f"Detected {len(fence_hits)} fence-sitting compromise cliche(s).")
    if slogan_hits:
        warnings.append(f"Detected {len(slogan_hits)} forced motivational ending cliche(s).")
    if len(connector_hits) >= 3:
        warnings.append(f"High density of mechanical connectors ({len(connector_hits)} hits).")
    if char_count > 300 and excl_count > max(4, char_count // 400):
        warnings.append(
            f"Exclamation mark density is high ({excl_count} in {char_count} chars); "
            "Sherry's voice prefers calm restraint."
        )
    if len(sent_lengths) >= 8 and short_ratio < 0.12:
        warnings.append(
            f"Low short-sentence breathing ratio ({short_ratio:.0%}); "
            "consider inserting crisp 2-12 char pauses to break up uniform blocks."
        )
    if len(sent_lengths) >= 8 and stdev < 7.0:
        warnings.append(
            f"Sentence length variance is low (stdev={stdev}); "
            "prose may feel rhythmically monotonous."
        )

    score = 100
    score -= len(ai_opener_hits) * 8
    score -= len(buzzword_hits) * 10
    score -= len(fence_hits) * 10
    score -= len(slogan_hits) * 10
    score -= max(0, len(connector_hits) - 2) * 4
    if char_count > 300 and excl_count > max(4, char_count // 400):
        score -= 6
    if len(sent_lengths) >= 8 and short_ratio < 0.12:
        score -= 6
    score = max(0, score)

    return {
        "stats": {
            "chars": char_count,
            "paragraphs": len(non_empty_lines),
            "sentences": len(sent_lengths),
            "short_sentence_ratio": short_ratio,
            "long_sentence_count": len(long_sentences),
            "sentence_length_stdev": stdev,
            "exclamation_marks": excl_count,
        },
        "style_health_score": score,
        "warnings": warnings,
        "hits": {
            "ai_openers": ai_opener_hits,
            "buzzwords": buzzword_hits,
            "fence_sitting": fence_hits,
            "motivational_slogans": slogan_hits,
            "mechanical_connectors": connector_hits,
        },
    }


def print_report(result: dict, path: str) -> None:
    s = result["stats"]
    print(f"=== Sherry Writing Style Lint: {path} ===")
    print(
        f"Stats: {s['chars']} chars | {s['paragraphs']} paras | {s['sentences']} sents | "
        f"short-beat ratio: {s['short_sentence_ratio']:.0%} | stdev: {s['sentence_length_stdev']} | "
        f"exclamations: {s['exclamation_marks']}"
    )
    print(f"Style Health Score: {result['style_health_score']}/100")
    print()

    if not result["warnings"]:
        print("[PASS] No obvious AI-isms, buzzwords, or rhythm warnings detected.")
    else:
        print("Warnings:")
        for w in result["warnings"]:
            print(f"  - {w}")

    for category, items in result["hits"].items():
        if items:
            print(f"\n[{category}]")
            for item in items:
                print(f"  L{item['line']}: '{item['term']}' -> {item['excerpt']}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lint a Chinese draft against Sherry Young's writing style & Anti-AI rules."
    )
    parser.add_argument("file", help="Path to markdown or text draft")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"Error: file not found: {p}", file=sys.stderr)
        return 2

    text = p.read_text(encoding="utf-8")
    result = analyze_text(text)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_report(result, str(p))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

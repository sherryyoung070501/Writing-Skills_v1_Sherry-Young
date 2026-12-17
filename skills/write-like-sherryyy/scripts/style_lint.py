#!/usr/bin/env python3
"""
Sherry Writing Skill v2.0 - Track-Aware Style & Anti-AI Linter
Zero-dependency Python 3 checker for Chinese drafts across all 5 genre tracks:
  - academic   : Track 1 Humanities Paper & Close-Reading Book Report
  - proposal   : Track 2 Social Science Empirical Paper & Research Proposal
  - commentary : Track 3 Public Commentary & Cross-Time Epistolary
  - essay      : Track 4 Personal Essay & Cultural Prose
  - thought    : Track 5 Personal Thoughts & Reading Notes

Checks:
  1. Banned AI-isms, corporate buzzwords, fence-sitting cliches, motivational slogans
  2. Track-aware exclamation mark inflation
  3. Track-aware rhythm: breathing ratio for expressive tracks vs. anti-staccato check for academic tracks
  4. Academic & Proposal hard guardrails:
     - Zero bold (**...**) inside body paragraphs
     - Zero colons (: / ：) in Markdown headings
     - Telegraph classicalisms ("文绉绉" archaisms)
     - Grant-proposal bloat & suspicious pre-pilot "pseudo-precise" parameter hints (proposal track)

Usage:
  python scripts/style_lint.py path/to/draft.md --track academic
  python scripts/style_lint.py path/to/draft.md --track proposal --json
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

VALID_TRACKS = ("academic", "proposal", "commentary", "essay", "thought")
ACADEMIC_TRACKS = {"academic", "proposal"}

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
    "毋庸置疑",
]

BANNED_BUZZWORDS = [
    "赋能",
    "抓手",
    "底层逻辑",
    "降维打击",
    "闭环",
    "颗粒度",
    "赛道",
    "破圈",
    "生态位",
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
    "重要意义与深远影响",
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
    "不仅如此，更在于",
]

TELEGRAPH_ARCHAISMS = [
    "主凭",
    "系以",
    "旋即",
    "然则",
    "唯此",
    "对照观之",
    "终致",
    "终无",
    "方能",
    "故以",
    "所求乃",
    "细辨其理便知",
]

GRANT_FLUFF_TERMS = [
    "甘特图",
    "经费预算明细",
    "统计功效分析",
    "G*Power",
    "拟申请经费",
]

# Heuristic pattern for pre-pilot hyper-precise decimals/thresholds in proposals
PSEUDO_PRECISE_PATTERN = re.compile(
    r"(?:\d+\.\d+\s*(?:元|题|秒|%|分)|误差在\s*\d+(?:\.\d+)?\s*(?:题|分|秒)内|提升\s*\d+%\s*以上)"
)

BOLD_PATTERN = re.compile(r"\*\*[^*\n]+?\*\*")
HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.+)$")
QUOTED_SPAN_PATTERN = re.compile(r"“[^”]*”|「[^」]*」|\"[^\"]*\"")


def strip_style_blocks(text: str) -> str:
    return re.sub(r"<style[\s\S]*?</style>", "", text, flags=re.IGNORECASE)


def split_sentences(text: str) -> list[str]:
    cleaned = strip_style_blocks(text)
    cleaned = re.sub(r"^#+\s.*$", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"^\|.*\|$", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"`[^`]*`", "", cleaned)
    parts = re.split(r"[。！？!?…\n]+", cleaned)
    return [p.strip() for p in parts if len(p.strip()) >= 2]


def find_hits(lines: list[str], terms: list[str]) -> list[dict]:
    hits = []
    in_style = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.lower().startswith("<style"):
            in_style = True
            continue
        if in_style:
            if "</style>" in stripped.lower():
                in_style = False
            continue
        for term in terms:
            if term in line:
                hits.append({"line": idx, "term": term, "excerpt": stripped[:80]})
    return hits


def find_heading_colons(lines: list[str]) -> list[dict]:
    hits = []
    for idx, line in enumerate(lines, start=1):
        m = HEADING_PATTERN.match(line.strip())
        if not m:
            continue
        title = m.group(2)
        if "：" in title or ":" in title:
            hits.append({"line": idx, "term": "heading_colon", "excerpt": line.strip()[:80]})
    return hits


def find_body_bold(lines: list[str]) -> list[dict]:
    hits = []
    in_style = False
    in_code = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if stripped.lower().startswith("<style"):
            in_style = True
            continue
        if in_style:
            if "</style>" in stripped.lower():
                in_style = False
            continue
        if not stripped or stripped.startswith("#") or stripped.startswith("|") or stripped == "---":
            continue
        for m in BOLD_PATTERN.finditer(stripped):
            hits.append({"line": idx, "term": m.group(0), "excerpt": stripped[:80]})
    return hits


def find_staccato_slogans(lines: list[str]) -> list[dict]:
    """Detect 2+ consecutive short declarative slogan fragments (2-8 chars each) in academic prose."""
    hits = []
    pattern = re.compile(r"([\u4e00-\u9fff]{2,8}。[\u4e00-\u9fff]{2,8}。)")
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("|"):
            continue
        for m in pattern.finditer(stripped):
            hits.append({"line": idx, "term": m.group(1), "excerpt": stripped[:80]})
    return hits


def find_pseudo_precise(lines: list[str]) -> list[dict]:
    hits = []
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        for m in PSEUDO_PRECISE_PATTERN.finditer(stripped):
            hits.append({"line": idx, "term": m.group(0), "excerpt": stripped[:80]})
    return hits


def count_unquoted_exclamations(text: str) -> int:
    cleaned = strip_style_blocks(text)
    cleaned = QUOTED_SPAN_PATTERN.sub("", cleaned)
    return cleaned.count("！") + cleaned.count("!")


def analyze_text(text: str, track: str = "essay") -> dict:
    text = text.lstrip("\ufeff")
    lines = text.splitlines()
    body_text = strip_style_blocks(text)
    non_empty_lines = [
        l.strip()
        for l in body_text.splitlines()
        if l.strip() and not l.strip().startswith("#") and not l.strip().startswith("|")
    ]

    ai_opener_hits = find_hits(lines, BANNED_AI_OPENERS)
    buzzword_hits = find_hits(lines, BANNED_BUZZWORDS)
    fence_hits = find_hits(lines, FENCE_SITTING_CLICHES)
    slogan_hits = find_hits(lines, MOTIVATIONAL_SLOGANS)
    connector_hits = find_hits(lines, MECHANICAL_CONNECTORS)

    heading_colon_hits = find_heading_colons(lines) if track in ACADEMIC_TRACKS else []
    body_bold_hits = find_body_bold(lines) if track in ACADEMIC_TRACKS else []
    archaism_hits = find_hits(lines, TELEGRAPH_ARCHAISMS) if track in ACADEMIC_TRACKS else []
    staccato_hits = find_staccato_slogans(lines) if track in ACADEMIC_TRACKS else []
    grant_fluff_hits = find_hits(lines, GRANT_FLUFF_TERMS) if track == "proposal" else []
    pseudo_precise_hits = find_pseudo_precise(lines) if track == "proposal" else []

    excl_total = body_text.count("！") + body_text.count("!")
    excl_unquoted = count_unquoted_exclamations(body_text)
    char_count = len(re.sub(r"\s+", "", body_text))
    sentences = split_sentences(body_text)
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

    if track in ACADEMIC_TRACKS:
        if body_bold_hits:
            warnings.append(
                f"[ACADEMIC RED LINE] Found {len(body_bold_hits)} bold (**...**) span(s) inside body paragraphs."
            )
        if heading_colon_hits:
            warnings.append(
                f"[ACADEMIC RED LINE] Found {len(heading_colon_hits)} heading(s) containing colons (: / ：)."
            )
        if archaism_hits:
            warnings.append(
                f"Detected {len(archaism_hits)} stiff telegraph classicalism(s) ('文绉绉')."
            )
        if staccato_hits:
            warnings.append(
                f"Detected {len(staccato_hits)} consecutive staccato slogan fragment(s) unsuitable for academic prose."
            )
        if excl_unquoted > 0:
            warnings.append(
                f"Found {excl_unquoted} unquoted exclamation mark(s); academic papers should keep exclamations near zero."
            )
    else:
        if char_count > 300 and excl_total > max(4, char_count // 400):
            warnings.append(
                f"Exclamation mark density is high ({excl_total} in {char_count} chars); "
                "Sherry's voice prefers calm restraint."
            )
        if len(sent_lengths) >= 8 and short_ratio < 0.10:
            warnings.append(
                f"Low short-sentence breathing ratio ({short_ratio:.0%}) for {track} track; "
                "consider inserting natural short pauses to break up uniform blocks."
            )

    if track == "proposal":
        if grant_fluff_hits:
            warnings.append(
                f"Detected {len(grant_fluff_hits)} grant-proposal bloat term(s) unsuitable for course proposals."
            )
        if pseudo_precise_hits:
            warnings.append(
                f"[ADVISORY] Found {len(pseudo_precise_hits)} hyper-precise numeric threshold(s); "
                "verify whether backed by real pilot data or replace with pilot-calibration principle."
            )

    if len(sent_lengths) >= 8 and stdev < 6.5:
        warnings.append(
            f"Sentence length variance is low (stdev={stdev}); prose may feel rhythmically monotonous."
        )

    score = 100
    score -= len(ai_opener_hits) * 8
    score -= len(buzzword_hits) * 10
    score -= len(fence_hits) * 10
    score -= len(slogan_hits) * 10
    score -= max(0, len(connector_hits) - 2) * 4
    if track in ACADEMIC_TRACKS:
        score -= min(24, len(body_bold_hits) * 8)
        score -= len(heading_colon_hits) * 8
        score -= len(archaism_hits) * 6
        score -= len(staccato_hits) * 6
        score -= min(10, excl_unquoted * 5)
    else:
        if char_count > 300 and excl_total > max(4, char_count // 400):
            score -= 6
        if len(sent_lengths) >= 8 and short_ratio < 0.10:
            score -= 5
    if track == "proposal":
        score -= len(grant_fluff_hits) * 8
        score -= min(10, len(pseudo_precise_hits) * 3)
    score = max(0, score)

    return {
        "track": track,
        "stats": {
            "chars": char_count,
            "paragraphs": len(non_empty_lines),
            "sentences": len(sent_lengths),
            "short_sentence_ratio": short_ratio,
            "long_sentence_count": len(long_sentences),
            "sentence_length_stdev": stdev,
            "exclamation_marks": excl_total,
            "unquoted_exclamations": excl_unquoted,
        },
        "style_health_score": score,
        "warnings": warnings,
        "hits": {
            "ai_openers": ai_opener_hits,
            "buzzwords": buzzword_hits,
            "fence_sitting": fence_hits,
            "motivational_slogans": slogan_hits,
            "mechanical_connectors": connector_hits,
            "body_bold": body_bold_hits,
            "heading_colons": heading_colon_hits,
            "telegraph_archaisms": archaism_hits,
            "staccato_slogans": staccato_hits,
            "grant_fluff": grant_fluff_hits,
            "pseudo_precise_advisory": pseudo_precise_hits,
        },
    }


def print_report(result: dict, path: str) -> None:
    s = result["stats"]
    print(f"=== Sherry Writing Style Lint v2.0 [{result['track']}]: {path} ===")
    print(
        f"Stats: {s['chars']} chars | {s['paragraphs']} paras | {s['sentences']} sents | "
        f"short-beat ratio: {s['short_sentence_ratio']:.0%} | stdev: {s['sentence_length_stdev']} | "
        f"exclamations: {s['exclamation_marks']} (unquoted: {s['unquoted_exclamations']})"
    )
    print(f"Style Health Score: {result['style_health_score']}/100")
    print()

    if not result["warnings"]:
        print("[PASS] No AI-isms, formatting red-line violations, or track rhythm warnings detected.")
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
        description="Track-aware linter for Chinese drafts under Sherry Young's v2.0 writing workflow."
    )
    parser.add_argument("file", help="Path to markdown or text draft")
    parser.add_argument(
        "--track",
        choices=VALID_TRACKS,
        default="essay",
        help="Genre track to lint against (default: essay)",
    )
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"Error: file not found: {p}", file=sys.stderr)
        return 2

    text = p.read_text(encoding="utf-8-sig")
    result = analyze_text(text, track=args.track)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_report(result, str(p))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

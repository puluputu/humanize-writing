#!/usr/bin/env python3
"""Transparent heuristic linter for writing patterns. Not an AI detector."""
from __future__ import annotations
import argparse
import json
import re
import statistics
import sys
from pathlib import Path

PATTERNS = {
    "contrastive_pivots": re.compile(
        r"\b(?:not just|not merely|not simply|rather than merely|less like|"
        r"not only)\b", re.I),
    "trailing_participial_clauses": re.compile(
        r",\s+(?:highlighting|underscoring|ensuring|reflecting|"
        r"demonstrating|showcasing|reinforcing|contributing to)\b", re.I),
    "stock_phrases": re.compile(
        r"\b(?:in today's (?:fast-paced|rapidly evolving)|delve into|"
        r"plays a pivotal role|testament to|in the ever-evolving|"
        r"multifaceted|it is worth noting)\b", re.I),
    "chat_wrappers": re.compile(
        r"(?im)^\s*(?:certainly!?|of course!?|sure[,!]|i hope this helps|"
        r"let me know if you)\s*"),
    "bot_artifacts": re.compile(
        r"(?i)(?:utm_source=chatgpt\.com|contentReference\[oaicite:\d+\]|"
        r"as an ai language model)"),
}
TRIAD = re.compile(r"\b([A-Za-z]{3,})\s*,\s*([A-Za-z]{3,})\s*,\s*and\s+([A-Za-z]{3,})\b")
BULLET = re.compile(r"^\s*[-*+]\s+\S")
LABELED = re.compile(r"^\s*[-*+]\s+\*\*[^*\n]{1,60}\*\*\s*[:—-]")
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(\[])")

def prose_only(text: str) -> str:
    text = re.sub(r"```[\s\S]*?```", " ", text)
    return re.sub(r"`[^`\n]+`", "CODE", text)

def analyze(text: str) -> dict:
    prose = prose_only(text)
    sentences = [s.strip() for s in SENTENCE_SPLIT.split(re.sub(r"\s+", " ", prose))
                 if re.search(r"\w", s)]
    lengths = [len(re.findall(r"\b[\w']+\b", s)) for s in sentences]
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", prose) if p.strip()]
    para_lengths = [len(re.findall(r"\b[\w']+\b", p)) for p in paragraphs]
    lines = text.splitlines()
    bullets = [line for line in lines if BULLET.search(line)]
    labeled = [line for line in lines if LABELED.search(line)]
    openings = []
    for s in sentences:
        words = re.findall(r"\b[\w']+\b", s.lower())
        if words:
            openings.append(" ".join(words[:2]))
    repeated_openings = {k: v for k, v in
                         ((x, openings.count(x)) for x in set(openings)) if v > 1}
    hits = {}
    for name, pattern in PATTERNS.items():
        matches = list(pattern.finditer(prose))
        if matches:
            hits[name] = {
                "count": len(matches),
                "examples": [re.sub(r"\s+", " ", m.group(0)).strip()[:100]
                             for m in matches[:6]]
            }
    triads = list(TRIAD.finditer(prose))
    def stats(values):
        if not values:
            return {"count": 0, "mean": 0, "stdev": 0}
        return {"count": len(values), "mean": round(statistics.mean(values), 2),
                "stdev": round(statistics.pstdev(values), 2)}
    return {
        "notice": "Heuristic counts only. Not an AI detector or authorship verdict.",
        "word_count": len(re.findall(r"\b[\w']+\b", prose)),
        "sentence_lengths": stats(lengths),
        "paragraph_lengths": stats(para_lengths),
        "repeated_two_word_sentence_openings": repeated_openings,
        "pattern_hits": hits,
        "inline_triads": {"count": len(triads),
                          "examples": [m.group(0) for m in triads[:6]]},
        "bullets": {"total": len(bullets), "bold_labeled": len(labeled)},
        "em_dash_count": prose.count("—"),
    }

def report(data: dict) -> str:
    lines = [
        "Writing pattern review (not an AI-authorship assessment)",
        f"Words: {data['word_count']}",
        f"Sentences: {data['sentence_lengths']}",
        f"Paragraphs: {data['paragraph_lengths']}",
        f"Bullets: {data['bullets']['total']} total; "
        f"{data['bullets']['bold_labeled']} bold-labeled",
        f"Em dashes: {data['em_dash_count']}",
    ]
    if data["repeated_two_word_sentence_openings"]:
        lines.append("Repeated sentence openings: " +
                     json.dumps(data["repeated_two_word_sentence_openings"]))
    for name, item in data["pattern_hits"].items():
        lines.append(f"{name}: {item['count']} — " + "; ".join(item["examples"]))
    if data["inline_triads"]["count"]:
        lines.append("Inline three-part lists: " +
                     "; ".join(data["inline_triads"]["examples"]))
    lines.append("Review these patterns in context. None proves AI authorship.")
    return "\n".join(lines)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?")
    parser.add_argument("--stdin", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.stdin:
        content = sys.stdin.read()
    elif args.path:
        path = Path(args.path)
        if not path.is_file():
            print(f"File not found: {path}", file=sys.stderr)
            return 2
        content = path.read_text(encoding="utf-8")
    else:
        parser.error("provide a file path or --stdin")
    result = analyze(content)
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else report(result))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

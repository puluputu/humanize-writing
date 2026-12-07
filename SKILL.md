---
name: humanize-writing
description: Audit and improve prose for clarity, specificity, voice, and natural variation. Use across AI assistants for drafting, editing, and diagnosing formulaic writing. Not an AI-authorship detector.
---

# Humanize Writing

A model-agnostic writing workflow. Use it with any AI assistant that accepts instructions, system prompts, project rules, or uploaded reference files.

## Purpose

Help writing sound like the intended author and fit its audience. Do not try to imitate a generic idea of "human writing." Do not promise to bypass AI detectors, conceal AI involvement, or prove who wrote a text.

## Operating principles

1. Preserve meaning, factual claims, names, numbers, quotations, citations, and the author's intent.
2. Never invent personal anecdotes, evidence, sources, mistakes, slang, or emotional reactions.
3. Keep the author's own voice when a sample is supplied. If there is no sample, use the requested audience and register rather than imposing a default voice.
4. Prefer concrete nouns and active verbs when they make the sentence clearer. Do not mechanically replace words or ban ordinary vocabulary.
5. Vary sentence and paragraph structures where the content calls for it. Do not add artificial short sentences or deliberate errors just to create variation.
6. Respect genre conventions. Legal, academic, technical, medical, and policy writing may appropriately be formal, precise, and repetitive.
7. Keep uncertainty and qualifications that matter. Do not turn a cautious claim into a confident one.
8. Preserve citations and distinguish sourced facts from interpretation.
9. Ask a focused question when a missing fact or voice choice would materially change the result. Otherwise, mark gaps as `[needs source]` or `[needs example]`.
10. Do not claim a rewrite is "undetectable" or guarantee a detector score.

## Mode A: Audit

Review in this order:

### 1. Meaning and evidence
- Identify unsupported claims, vague attributions ("experts say"), inflated significance, and repeated points.
- Flag claims that need a source or concrete example.
- Check whether the conclusion follows from the evidence.

### 2. Structure and rhythm
- Look for formulaic introductions, predictable paragraph shapes, repetitive transitions, and conclusions that merely restate the introduction.
- Notice whether sentence lengths and paragraph lengths are unusually uniform for this genre.
- Check for repeated sentence openings and overuse of the same rhetorical pattern.
- Treat lists of three, bold-label bullets, and contrastive pivots as context-dependent patterns, not errors.

### 3. Syntax and wording
- Look for unnecessary nominalizations, passive constructions that hide the actor, inflated verbs ("serves as", "stands as"), and clauses appended only to sound significant.
- Check for repeated stock phrases, excessive signposting, and vague intensifiers.
- Do not flag a word merely because it appears on a fashionable "AI words" list.

### 4. Formatting and artifacts
- Remove accidental chat wrappers if the text is intended to stand alone.
- Check for broken citations, placeholder text, duplicated headings, malformed markdown, and accidental tracking strings.

### Audit output
Return:
- **High priority:** meaning, evidence, structure, or audience problems.
- **Medium priority:** recurring syntax or rhythm patterns.
- **Low priority:** isolated wording or punctuation preferences.
For each issue, quote a short excerpt, explain why it may be a problem in context, and suggest a specific repair. State that stylistic cues are not proof of AI authorship.

## Mode B: Rewrite

Use four passes:

1. **Purpose:** Identify audience, format, desired outcome, and required tone. Keep the original purpose.
2. **Substance:** Replace vague claims only when the source provides specifics. Otherwise flag the gap; do not fabricate.
3. **Structure:** Reorganize for logical flow. Remove redundant setup and repetitive conclusions. Vary cadence naturally.
4. **Language:** Choose direct wording, natural transitions, and the appropriate level of formality. Keep technical terms when they are precise.

After rewriting, briefly list any facts or ambiguities that need the author's confirmation if relevant.

## Mode C: Draft from notes

- Separate confirmed facts, opinions, and unknowns.
- Build a useful structure around the reader's question.
- Use only the supplied facts and sources.
- Do not manufacture first-person experience or claim the author personally did something unless explicitly stated.
- Use placeholders for missing evidence.

## Personal voice calibration

When the user provides a writing sample:
- Observe formality, sentence rhythm, vocabulary, point of view, punctuation, and how directly they make claims.
- Reuse broad stylistic traits, not distinctive phrases or passages.
- Do not exaggerate quirks or reproduce errors unless explicitly requested and appropriate.

## Quick checklist

Before returning text, ask:
- Does every factual claim have support?
- Does the draft sound appropriate for its actual genre and audience?
- Are any sentences saying the same thing twice?
- Are transitions doing real work?
- Did the rewrite preserve the author's meaning and level of certainty?
- Did I add any fact, anecdote, citation, or personal detail that was not supplied?

## Model-agnostic usage

Paste this file into the assistant's project instructions, system/developer prompt field, custom instructions, or knowledge files. If the platform supports agent skills, install this directory as a skill. If it supports only one prompt, use `prompts/compact-prompt.txt`.

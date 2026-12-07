# Research notes

This project is an editorial aid, not an authorship detector. Research supports checking multiple linguistic and structural dimensions, but does not support treating a handful of words or punctuation marks as proof that a text came from an AI system.

## What the research suggests

### 1. LLM-assisted rewriting can homogenize style

A 2026 *Nature Human Behaviour* paper analyzed more than 880,000 texts across seven datasets and reported reduced variation in writing complexity after LLM rewriting, with reported reductions of 21–50% across the studied settings. This supports checking whether an edit has flattened an author's distinctive range. It does not mean that every polished or uniform text is AI-written, and the result should not be generalized beyond the studied data without validation.

### 2. Instruction-tuned models can show systematic stylistic tendencies

A 2025 PNAS study found that instruction-tuned models exhibited a noun-heavy, informationally dense style, even when prompted to imitate informal writing. This supports reviewing information density and rhetorical style in context, rather than relying only on lists of supposedly suspicious words.

### 3. Detection systems have substantial reliability and fairness limitations

Weber-Wulff et al. (2023) evaluated multiple AI-text detection tools and reported that the tested tools were not sufficiently accurate or reliable for consequential authorship judgments. Liang et al. (2023) found that several detectors disproportionately flagged essays written by non-native English writers. Their reported average false-positive rate on the TOEFL essays was 61.3% in that study's sample. This is a warning about those evaluated tools and data, not a universal rate for all current detectors.

### 4. Stylometry can find patterns in controlled settings, but transfer is difficult

Recent stylometry studies use combinations of lexical, grammatical, syntactic, punctuation, and distributional features. Strong benchmark performance on a specific dataset or genre does not establish reliable performance on a different genre, language, model generation, or mixed-authorship text. Any classifier intended for real-world use needs representative held-out evaluation, calibration, and subgroup analysis.

### 5. Text watermarking and provenance are distinct from style editing

Watermarking/provenance systems attempt to provide machine-verifiable signals under particular technical conditions. They are not the same thing as noticing vocabulary or sentence patterns. Availability and coverage vary by provider and format.

## Practical implications for this repository

- Treat lexical lists as weak review prompts, never as forbidden-word lists.
- Prioritize meaning, evidence, organization, repetitive structure, and audience fit.
- Keep genre and language in view. Academic writing, technical documentation, and second-language writing may be formal or syntactically regular for legitimate reasons.
- Do not generate an "AI probability" or "human score."
- Do not recommend adding typos, fake anecdotes, or arbitrary punctuation changes.
- Preserve author voice by using a user-provided sample where available.
- Describe scanner results as counts of patterns, not detection results.

## References

1. Reinhart, A. (2025). "Do LLMs write like humans? Variation in grammatical and rhetorical styles." *Proceedings of the National Academy of Sciences*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11874169/
2. Weber-Wulff, D. et al. (2023). "Testing of detection tools for AI-generated text." *International Journal for Educational Integrity*. https://doi.org/10.1007/s40979-023-00146-z
3. Liang, W. et al. (2023). "GPT detectors are biased against non-native English writers." *Patterns*. https://doi.org/10.1016/j.patter.2023.100779
4. "The shrinking landscape of linguistic diversity in the age of large language models." (2026). *Nature Human Behaviour*. https://www.nature.com/articles/s41562-026-02550-0
5. "Stylometry recognizes human and LLM-generated texts in short samples." (2025). *Expert Systems with Applications*. https://www.sciencedirect.com/science/article/pii/S0957417425026181
6. Microsoft. "Content provenance and disclosure." Documentation on supported watermark/provenance signals and limitations. https://learn.microsoft.com/azure/foundry/responsible-ai/content-safety/provenance-disclosure

## Scope and limitations

The sources above study different datasets, genres, languages, models, and tasks. They do not establish a universal checklist of AI writing tells. The project deliberately avoids claiming that em dashes, triads, transition words, or any individual lexical item identifies AI authorship. The scanner is deterministic and transparent, but its regexes and approximate sentence splitting can miss context and produce false positives.

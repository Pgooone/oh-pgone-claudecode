# Structured text parsing

Goal: a faithful structural mirror of the source that later stages can rely on without re-reading the original.

## What to capture

- **Section hierarchy** — preserve the source own numbering (for example 1, 2.3). If the source has none, impose a stable one and say so.
- **Every explicit requirement** — anything phrased as must/shall/should/required. Keep the modal verb; it signals priority later.
- **Quantitative thresholds** — numbers, units, rates, timeouts, capacities, dates. These become acceptance criteria, so capture them exactly.
- **Tables and figures** — re-express tables as structured rows; describe figures in text.
- **Lists of supported items** — models, formats, protocols, environments.

## Conventions

- Keep source-language terms in parentheses on first mention so the glossary and translation stay anchored, for example: remote reading (releve).
- Mark anything suspicious inline with a clear tag, for example [TODO: contradicts 7.2] or [MT-ARTIFACT?]. Do not resolve it here — just flag it.
- Do not editorialize. Parsing records what the document says, not what you think it should say.

## Output shape

A nested outline that mirrors the source, one bullet per atomic fact or requirement, with a short open-questions list at the end collecting every inline flag you raised.

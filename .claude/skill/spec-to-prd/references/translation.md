# Translation

Produce a complete, faithful translation into the target language — not a summary.

## Rules

- **Preserve structure and numbering.** The translation should be navigable side-by-side with the source.
- **Use the glossary.** Translate key terms exactly as the glossary fixes them. On first use of a critical term, keep the original in parentheses.
- **Keep names and identifiers verbatim.** Product names, model numbers, standards, codes — do not translate or alter them.
- **Normalize mangled symbols.** If the source is itself machine-translated, comparison and math symbols may be corrupted; restore the intended symbol and flag if unsure.
- **Do not silently correct the source.** If a sentence is contradictory or wrong, translate it faithfully and add a translator note rather than rewriting it.

## Output shape

Section-by-section translation matching the parse hierarchy, with translator notes set apart (for example as call-outs or bracketed notes) so they are never confused with source text.

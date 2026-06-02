# Workflow

## Intake (confirm before producing anything)

Three things determine everything downstream:

1. **Source** — the document(s) to process. Read the whole thing first; do not start parsing page 1 before you have seen the structure.
2. **Target language** — the language for the translation and for the artifacts themselves. They can differ (for example, analysis in the working language, translation into another).
3. **Output location/format** — files on disk, wiki pages, a single document, etc. This decides how you assemble the deliverables.

If the user already implied answers (for example, translate this into Chinese and write a PRD), confirm briefly and move on. Do not over-interview.

## Order of operations

The default order is parse, then glossary, then technical analysis, then translation, then PRD, because:

- Parsing first gives you the skeleton everything else hangs on.
- Building the glossary early keeps the translation and analysis terminologically consistent.
- The PRD comes last because it depends on a settled translation and a clear analysis.

This order is a default, not a cage. If the user only wants a translation, do that and offer the rest. If a stage is irrelevant to the document, say so and skip it.

## Scale to the document

A 2-page datasheet does not need a 10-section technical analysis. Match the depth of each artifact to the density of the source. Exhaustive describes the PRD coverage of requirements, not artificial length.

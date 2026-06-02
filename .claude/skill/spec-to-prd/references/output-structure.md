# Output structure

Assemble the five artifacts as a navigable set, not five orphan files.

## One container, five artifacts

Create a container (a folder, a parent page, or a top section) that:

- States the source document, its version, and the target language.
- Links the five artifacts in pipeline order.
- Notes that the artifacts cross-reference each other.

## Naming

Number the artifacts so their order is obvious:

1. 01-text-parse
2. 02-glossary
3. 03-technical-analysis
4. 04-translation
5. 05-prd

Adapt the extension/format to the output target (.md files, wiki pages, etc.).

## Cross-references

- The PRD traceability matrix points at the parse section numbers.
- The PRD and analysis open-items tables should be the same set of issues.
- The translation and glossary must agree on every key term.

When these line up, a reader can enter at any artifact and navigate to the others without getting lost.

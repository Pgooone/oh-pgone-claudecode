# Requirements PRD

The PRD converts the (translated) source into something buildable and verifiable. Exhaustive means every requirement in the source is represented — each with an ID, a priority, and an acceptance check — not that the prose is long.

## Structure

Use this template; drop sections that do not apply:

1. **Document info** — product name, source reference and version, target users, status.
2. **Background and goals** — why this exists; the few north-star metrics that double as acceptance red lines.
3. **Scope and roles** — in-scope / out-of-scope; user roles and their permissions.
4. **Functional requirements (FR)** — grouped by area, each a table row.
5. **Non-functional requirements (NFR)** — performance, data/storage, security, deployment.
6. **Acceptance criteria** — mapped to the source acceptance section.
7. **Delivery phases** — mapped to the source phasing, with the deliverable per phase.
8. **Traceability matrix** — source section to PRD requirement IDs.
9. **Open items** — everything still to confirm (carried from parsing and analysis).

## Requirement IDs and priority

- IDs: FR-AREA-NN and NFR-AREA-NN (for example FR-API-03). Stable IDs let everyone reference requirements unambiguously.
- Priority: P0 (hard requirement from the source), P1 (important), P2 (optional / nice-to-have). P0 should map to something the source actually mandates.

## Requirement row format

Each functional requirement is a row:

| ID | Requirement | Priority | Acceptance check |
| --- | --- | --- | --- |

- **Requirement** — one testable statement. If it needs the word and, consider splitting it.
- **Acceptance check** — how you would objectively verify it is met. If you cannot write one, the requirement is too vague — sharpen it.

## Open items

Reuse the risks/ambiguities table from the analysis. The PRD is where contradictions and undefined terms must be visible, because they block estimation and acceptance.

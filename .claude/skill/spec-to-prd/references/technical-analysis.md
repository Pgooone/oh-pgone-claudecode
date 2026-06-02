# Technical analysis

Where parsing records *what* the document says, the analysis explains *how it hangs together* and *where it is risky*. This is the artifact a solution architect reads.

## Suggested sections (use what applies)

- **Architecture and stack** — the major components and how they communicate; protocol stack if relevant.
- **Data model and governance** — what data is produced/stored, formats, metadata, retention, quality/lineage.
- **Monitoring and operations** — health checks, alerting, failure detection, recovery.
- **Integration and interfaces** — APIs, import/export, external systems.
- **Security** — auth, encryption, secrets, audit, access control.
- **Performance and scalability** — throughput, latency, capacity, availability targets.
- **Deployment and HA** — environments, redundancy, backup.

Drop sections the document does not touch; add ones it emphasizes.

## The most valuable section: risks and ambiguities

End with a table of issues that need resolution before building or bidding:

| ID | Issue | Why it matters | Source ref |
| --- | --- | --- | --- |

Pull every flag raised during parsing into here, plus anything the analysis surfaces (contradictions, unspecified units, undefined terms, gaps, unrealistic targets). This section is often what the user values most.

[← All studies](README.md)

# 03 · Two blank fields, two different fixes

A property feasibility report needs to distinguish what zoning might allow from what someone is likely to build. I organized a Claude Code pilot with three parallel research tasks, a separate fact audit and human approval before editing and export.

## What happened in the pilot

| Missing evidence | Investigation | Action |
| --- | --- | --- |
| Parcel details | A mapping service covered a county with the right name in the wrong state. | A downstream check caught the mismatch. The report excluded the records. |
| Zoning requirements | The ordinance existed and had readable text. The agent could fetch the PDF but could not extract its contents. | A human helped recover the evidence. The analysis could then use the ordinance. |

```mermaid
flowchart TD
    A[Candidate evidence] --> B{Correct jurisdiction?}
    B -->|No| C[Reject source]
    B -->|Unknown| D[Human review]
    B -->|Yes| E{Readable?}
    E -->|No| F[Request extraction help]
    E -->|Yes| G[Audit claims]
    G --> D
```

The auditor also flagged a discrepancy between the report's missing-data markers and the summary of unresolved items. The pilot reached document export after human review. It did not establish accuracy across jurisdictions or validate the development scenario against a completed project.

## Design implication

Give every unresolved claim a reason and an owner. A mismatched source, a missing tool and genuinely unavailable evidence should lead to different next actions. The [offline example](examples.py) uses fictitious jurisdiction codes and keeps ambiguous cases open for review.

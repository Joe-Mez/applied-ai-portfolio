[← Portfolio](README.md)

# A software factory for one operator

The question I started with was economic. If I had several ideas to pursue at once, could I keep the routine engineering work moving without spending the entire day switching between terminals?

I directed development of a headless system in which agents can work on separate tasks, other agents can challenge their work and a person retains authority over consequential decisions. Here is a simplified view of the design.

```mermaid
flowchart TD
    A[Task and acceptance criteria] --> B[Choose a worker]
    B --> C[Attempt the task]
    C --> D{Evidence present?}
    D -->|No| E[Hold for diagnosis]
    D -->|Yes| F[Run task checks]
    D -->|Yes| G[Independent review]
    F --> H[Reconcile results]
    G --> H
    H --> I[Record evidence and unresolved questions]
    I --> J[Human decision]
```

## Four successes with nothing to show

Four research workers returned successful process codes and empty reports. The immediate question was whether a rule that searched for familiar error messages would have caught the failures.

| Check against eight previously blocked runs | Detected |
| --- | ---: |
| Look for expected failure text in the proposed locations | 0 of 8 |
| Require evidence that the worker read a designated input | 8 of 8 |

The second check established that a prerequisite had been met. It could not establish that the research was sound. The same examples informed the fix and tested it, so the result measures regression coverage. I would need unseen failures to estimate detection accuracy.

## Three decisions that shaped the design

- **What gets delegated?** Predictable routing can use ordinary rules. Model calls are more useful when the task requires judgment. [How I compared models](routing.md)
- **What survives a restart?** A future session needs the decision, supporting evidence and outstanding questions. I learned to inspect what a reviewer leaves behind. [The memory experiment](memory.md)
- **What can proceed unattended?** I kept spending and production changes subject to human approval. When a reviewer is missing, its silence is an unresolved question.

## Try the principle in another domain

The [offline demo](review.py) uses a draft reply instead of a software change. Two checks run independently. If either times out, the result is incomplete even when the other check passes. That is the same orchestration problem in a smaller setting.

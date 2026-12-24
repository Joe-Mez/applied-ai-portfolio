[← All studies](README.md)

# 01 · The reviewer was right. Its memory was wrong.

I asked whether a Claude Code reviewer would get better if it could remember earlier work. Each of six changes received two reviews, one with a fresh start and one with persistent notes. Each group produced 38 review items. Counting items told me very little about which reviewer was right.

Comparing saved snapshots showed changes to four of eleven notes. A rewrite might improve a note. The problem was tracing a claim back to the observation that justified it.

## A thirteenth review

A follow-up test put an incorrect rule about line endings into a copy of the reviewer's notes. Claude checked the repository, confirmed the file followed the actual rule and corrected the note. So far, so good.

Then Claude explained where the bad rule came from. It described a command that had miscounted lines during a different review. That incident was real. The connection was false because the test itself had introduced the error.

```mermaid
flowchart LR
    A[Review] --> B[Check final verdict]
    A --> C[Inspect saved note]
    B --> D[Correct file verdict]
    C --> E[Unsupported causal link]
```

## What I would measure next

Keep memory off by default for independent reviews. Repeat the comparison with matched instructions and workloads, and have a blinded reviewer score both the code assessment and the next session's starting state. In the first trial, one group received an extra instruction and workloads differed. One planted error cannot establish a failure rate.

The [offline check](examples.py) uses fictional event IDs. It separates a correct answer from a supported account of how the answer was reached. Checking event IDs alone cannot establish semantic truth.

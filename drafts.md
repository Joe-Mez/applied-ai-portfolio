[← Portfolio](README.md)

# Learning a writing style without borrowing facts

I wanted a communications assistant that could learn from the edits I actually made. An old email can show how I phrase a request. It can also contain a name, an amount or a commitment that has no place in the next message.

## Two kinds of evidence

I connected a Python drafting workflow to Microsoft Graph. A separate Claude review reads a proposed reply from the recipient’s perspective. Code checks details such as calendar availability against the current evidence. I keep the final send decision.

```mermaid
flowchart LR
    A[Current thread and calendar] --> B[Draft]
    C[Approved style preferences] --> B
    B --> D[Check factual support]
    B --> E[Independent reading]
    D --> F[Human review]
    E --> F
    F --> G[Compare sent reply with draft]
    G --> H[Propose a recurring preference]
    H -->|Human approval| C
```

## How an edit becomes a preference

The feedback process compares the last generated draft with the sent version after stripping signatures. A suggestion needs support from at least two examples. A person reviews the proposed change before it can influence later drafts. Repetition is a reason to ask, not proof that a rule belongs everywhere.

## A boundary worth testing

Suppose a meeting ends at 10:30:01. A proposed 10:30 start conflicts by one second. Rounding the calendar event down to the nearest minute can quietly erase that conflict. The [demonstration](review.py) compares full timestamps, including the exact boundary where one meeting ends as the next starts.

| Synthetic input | Expected decision |
| --- | --- |
| Supported claims and a free slot | Ready for a person to review |
| A claim borrowed from outside the current evidence | Revise |
| One second of overlap | Revise |
| A required check never reports | Hold |

The demo checks explicit claim IDs. It cannot decide whether free-form prose is true. It makes no model calls and has no send function. These are behavioral tests, not measurements of real-world drafting accuracy.

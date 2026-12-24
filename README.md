# Applied AI · How much can one operator delegate?

I started with a software factory. I wanted one person to be able to assign work to agents, step away and come back to decisions worth making. The hardest part was figuring out when a result deserved trust.

**Start with [the software factory](factory.md)** for the architecture, or [run the review demo](review.py) to see how a promising result can still end up on hold.

## Six case studies

| Question | What I learned |
| --- | --- |
| [How do you supervise unattended work?](factory.md) | Four agents reported success while returning empty reports. I changed what counted as completion. |
| [Can a reviewer trust its own memory?](memory.md) | In a follow-up to 12 reviews, Claude corrected a planted error but saved an unsupported explanation. |
| [Which tasks need the larger model?](routing.md) | Across six matched runs per model, the lighter option used 71.6% fewer estimated credits. |
| [Why is evidence missing?](research.md) | Two gaps in a property study required opposite decisions. Reject one source and recover the other. |
| [Can an assistant learn a writing style safely?](drafts.md) | Separate what a writer tends to say from what the current conversation supports. |
| [Can a model isolate the value of urban green space?](natural-capital.md) | A fictional housing market reveals an apparent park premium even when the planted effect is zero. |

## Try a failure case

Python 3.11+ · Standard library only · No accounts, network access or API keys

```sh
python review.py
python examples.py
python city.py --premium 0
python -m unittest -v
```

[Review simulation](review.py) · [Failure tests](test_review.py) · [Three smaller checks](examples.py) · [Unit tests](test_examples.py)

The simulation sends a fictional meeting proposal through concurrent checks. Change the proposed start time or remove the evidence and watch the decision change. A passing draft still needs human approval.

[Urban natural capital experiment](city.py) · [Regression tests](test_city.py)

## Scope

I set project goals, directed AI-assisted development and designed evaluations. These studies summarize observations from that work. The public code is a new, AI-assisted teaching implementation with fictional inputs and aggregate results. It does not contain the original systems, model transcripts or customer records.

# Joseph Mezner · Applied AI

**What should you check before giving an agent more responsibility?**

I direct AI-assisted engineering projects and design experiments around the decisions those systems make. My favorite example came from a code reviewer that got the answer right, then left the next reviewer a false explanation.

| Study | Decision | Evidence |
| --- | --- | --- |
| [01 · Agent memory](memory.md) | What should a reviewer carry into the next session? | 12 paired reviews and a follow-up with a planted error |
| [02 · Model economics](routing.md) | When is a smaller model worth using? | 18 scored runs, including 12 matched runs across two models |
| [03 · Research agents](research.md) | Should a missing fact trigger a retry or a human review? | A property feasibility pilot with two distinct source failures |

## Run the examples

Use Python 3.11 or newer from the repository root. No network, packages, model access or credentials are required.

```sh
python examples.py
python -m unittest -v
```

[examples.py](examples.py) demonstrates three checks using synthetic records and published aggregate results. [test_examples.py](test_examples.py) exercises failure cases, including a correct verdict with an unsupported explanation.

## What the examples establish

These are newly written, AI-assisted teaching examples. They illustrate how I evaluate agent behavior. They do not reproduce private model executions. The case studies use summarized observations and omit identifying details, private code and original records.

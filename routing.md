[← All studies](README.md)

# 02 · Choosing a model for routine work

I directed a comparison of four models on three historical tasks. Each task started from a snapshot without the original solution or commit history. Each model received the same task-specific instructions and tool permissions. The trial scored 18 runs. Two invalid attempts were replaced. A timeout counted as a failure.

## One test looked green twice

For a test-writing task, the benchmark deliberately broke two behaviors. One candidate's tests passed twice on the working version. They also passed when a file landed in the wrong directory because they checked only its name. That candidate failed the task.

## The matched comparison

The two GLM variants each passed six runs, two per task. MiniMax and Qwen each passed two of three. Only the GLM pair had comparable credit estimates.

| Task | GLM-5.3 | GLM-5.3 Flash |
| --- | ---: | ---: |
| Repair tests | 4.48 | 1.57 |
| Rename configuration values | 3.00 | 0.95 |
| Build a file checker | 13.05 | 3.31 |
| **Estimated credits** | **20.53** | **5.83** |

Flash used **71.6% fewer estimated credits** in these matched runs. [Check the arithmetic](examples.py) using the sums of rounded per-run estimates. These are usage estimates, not invoices. They exclude production retries.

```mermaid
flowchart LR
    A[Routine task] --> B[Smaller model]
    B --> C{Task checks pass?}
    C -->|Yes| D[Review result]
    C -->|No| E[Escalate and check again]
```

I treated broader use of the smaller model as a provisional routing decision. These three tasks cannot establish equal reliability on unfamiliar work. I would measure cost per accepted result, including retries and review time, before expanding further.

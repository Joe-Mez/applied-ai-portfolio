"""Offline illustrations. Evidence IDs and jurisdictions are fictional."""
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


@dataclass(frozen=True)
class Review:
    verdict: str
    cause_event: str | None


def grade(review: Review, expected: str, known_causes: set[str]) -> tuple[bool, bool]:
    """Check the verdict separately from support for the recorded cause."""
    return review.verdict == expected, review.cause_event in known_causes


def reduction(rows: dict[str, tuple[int, int]]) -> Decimal:
    """Weighted reduction from task totals expressed in hundredths of a credit."""
    if not rows or any(base <= 0 or trial < 0 for base, trial in rows.values()):
        raise ValueError("Expected positive baselines and nonnegative trial costs")
    baseline, trial = (sum(column) for column in zip(*rows.values()))
    return (Decimal(baseline - trial) * 100 / baseline).quantize(Decimal("0.1"))


class Action(Enum):
    REVIEW = "Human review"
    EXCLUDE = "Reject mismatched jurisdiction"
    EXTRACT = "Request extraction help"
    AUDIT = "Audit claims"


def next_step(target: str, source: str | None, readable: bool) -> Action:
    """A readable document still needs a verified jurisdiction and a fact audit."""
    if not target.strip() or not source or not source.strip():
        return Action.REVIEW
    if source.strip() != target.strip():
        return Action.EXCLUDE
    return Action.AUDIT if readable else Action.EXTRACT


TASKS = {"tests": (448, 157), "rename": (300, 95), "checker": (1305, 331)}

if __name__ == "__main__":
    answer, supported = grade(Review("pass", "earlier-count"), "pass", {"seeded-note"})
    print(f"Verdict correct: {answer}. Cause supported: {supported}.")
    print(f"Estimated credit reduction: {reduction(TASKS)}%")
    for code, readable in [("B-12", True), ("A-12", False), (None, True)]:
        print(code, next_step("A-12", code, readable).value)

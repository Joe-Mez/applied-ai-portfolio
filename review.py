"""Offline review of a fictional meeting proposal. No sending or model calls."""
import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone
from enum import StrEnum


@dataclass(frozen=True)
class Slot:
    start: datetime
    end: datetime

    def __post_init__(self):
        if self.start.utcoffset() is None or self.end.utcoffset() is None:
            raise ValueError("Use timezone-aware timestamps")
        if self.start >= self.end:
            raise ValueError("Expected a positive interval")

    def overlaps(self, other: "Slot") -> bool:
        return self.start < other.end and other.start < self.end


@dataclass(frozen=True)
class Proposal:
    meeting: Slot
    claims: frozenset[str]
    supported: frozenset[str]
    busy: tuple[Slot, ...] | None


class Result(StrEnum):
    PASS = "pass"
    REVISE = "revise"
    UNKNOWN = "incomplete"


async def evidence(p: Proposal) -> Result:
    return Result.PASS if p.claims <= p.supported else Result.REVISE


async def calendar(p: Proposal) -> Result:
    if p.busy is None:
        return Result.UNKNOWN
    if any(p.meeting.overlaps(slot) for slot in p.busy):
        return Result.REVISE
    return Result.PASS


Check = Callable[[Proposal], Awaitable[Result]]


async def bounded(check: Check, p: Proposal, seconds: float) -> Result:
    try:
        result = await asyncio.wait_for(check(p), timeout=seconds)
    except TimeoutError:
        return Result.UNKNOWN
    return result if isinstance(result, Result) else Result.UNKNOWN


async def review(p: Proposal, *, facts: Check = evidence, timing: Check = calendar,
                 seconds: float = 1.0) -> tuple[str, Result, Result]:
    """Require both checks and keep incomplete results visible for diagnosis."""
    results = await asyncio.gather(bounded(facts, p, seconds), bounded(timing, p, seconds))
    if Result.UNKNOWN in results:
        decision = "hold"
    elif Result.REVISE in results:
        decision = "revise"
    else:
        decision = "human review"
    return decision, results[0], results[1]


def example() -> Proposal:
    start = datetime(2030, 1, 7, 10, 30, tzinfo=timezone.utc)
    half = timedelta(minutes=30)
    return Proposal(Slot(start, start + half), frozenset({"topic"}),
                    frozenset({"topic"}), (Slot(start - half, start),))


async def main():
    p = example()
    early = replace(p.meeting, start=p.meeting.start - timedelta(seconds=1))
    cases = {
        "Exact boundary": p,
        "One second overlap": replace(p, meeting=early),
        "Unsupported claim": replace(p, claims=p.claims | {"price"}),
        "No calendar response": replace(p, busy=None),
    }
    for name, case in cases.items():
        decision, facts, timing = await review(case)
        print(f"{name:22} {decision:14} evidence={facts} calendar={timing}")


if __name__ == "__main__":
    asyncio.run(main())

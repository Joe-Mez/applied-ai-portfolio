import asyncio
import unittest
from dataclasses import replace
from datetime import timedelta, timezone

from review import Result, Slot, example, review


class ReviewTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.p = example()

    async def test_exact_boundary_still_requires_human(self):
        self.assertEqual(await review(self.p), ("human review", Result.PASS, Result.PASS))

    async def test_one_second_matters(self):
        event = self.p.busy[0]
        later = replace(event, end=event.end + timedelta(seconds=1))
        self.assertEqual((await review(replace(self.p, busy=(later,))))[0], "revise")

    async def test_empty_calendar_differs_from_unavailable(self):
        self.assertEqual((await review(replace(self.p, busy=())))[0], "human review")
        self.assertEqual((await review(replace(self.p, busy=None)))[0], "hold")

    async def test_wrong_context(self):
        self.assertEqual((await review(replace(self.p, supported=frozenset())))[0], "revise")

    async def test_timeout_does_not_hide_failed_check(self):
        async def blocked(_):
            await asyncio.Event().wait()
        p = replace(self.p, supported=frozenset())
        self.assertEqual(await review(p, timing=blocked, seconds=0.1),
                         ("hold", Result.REVISE, Result.UNKNOWN))

    async def test_empty_return_is_not_approval(self):
        async def empty(_):
            return None
        self.assertEqual((await review(self.p, facts=empty))[0], "hold")

    async def test_independent_checks_can_run_concurrently(self):
        first, second = asyncio.Event(), asyncio.Event()

        async def one(_):
            first.set()
            await second.wait()
            return Result.PASS

        async def two(_):
            second.set()
            await first.wait()
            return Result.PASS

        self.assertEqual((await review(self.p, facts=one, timing=two))[0], "human review")

    def test_different_offsets_same_instant(self):
        slot = self.p.meeting
        zone = timezone(timedelta(hours=5))
        self.assertTrue(slot.overlaps(Slot(slot.start.astimezone(zone), slot.end.astimezone(zone))))

    def test_invalid_intervals(self):
        t = self.p.meeting.start
        for start in (t, t + timedelta(seconds=1), t.replace(tzinfo=None)):
            with self.assertRaises(ValueError):
                Slot(start, t)

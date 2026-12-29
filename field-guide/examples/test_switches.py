"""Synthetic controls for switches.py. Run from this directory with unittest."""
import unittest
from dataclasses import replace

from switches import Event, review


def step(n, pair="AX", lane="a"):
    return Event(n, "t", "claim", str(n), lane, n, *pair)


def grant(n, account, handle, recipient=""):
    return Event(n, "t", "claim", str(n), committed=True,
                 account=account, handle=handle, recipient=recipient)


def results(*events, seconds=10, breadth=3):
    return review(events, seconds=seconds, breadth=breadth)


class Transitions(unittest.TestCase):
    def test_reversal_refines_second_change(self):
        self.assertEqual(results(step(1), step(2, "BY"), step(3)), [
            ("t", "claim", "2", ("S1",)), ("t", "claim", "3", ("S2",))])

    def test_adjacent_duplicates_and_delivery_order(self):
        self.assertEqual(results(step(5), step(4, "BY"), step(1), step(3, "BY"), step(2)), [
            ("t", "claim", "3", ("S1",)), ("t", "claim", "5", ("S2",))])

    def test_changing_one_component_is_quiet(self):
        self.assertEqual(results(step(1), step(2, "AY"), step(3, "BY")), [])

    def test_unknown_breaks_series(self):
        for field in ("client", "transport"):
            with self.subTest(field=field):
                mid = replace(step(2), **{field: ""})
                self.assertEqual(results(step(1), mid, step(3, "BY")), [])

    def test_missing_step_breaks_series(self):
        self.assertEqual(results(step(1), step(3, "BY")), [])

    def test_new_lane_after_handoff_or_second_tab(self):
        self.assertEqual(results(step(1), step(2, "BY", lane="b"), step(3)), [])

    def test_expiry_at_left_boundary(self):
        self.assertEqual(results(step(1), step(2, "BY"), seconds=1), [])
        self.assertEqual(results(step(1), step(2, "BY"), step(3), seconds=2)[-1][-1], ("S1",))

    def test_duplicate_step_with_different_event_is_ambiguous(self):
        with self.assertRaises(ValueError):
            results(step(1), replace(step(1), event_id="other"))

    def test_same_second_uses_server_step(self):
        self.assertEqual(results(replace(step(2, "BY"), at=1), step(1))[0][-1], ("S1",))


class Relationships(unittest.TestCase):
    def test_one_handle_many_accounts(self):
        self.assertEqual(results(*(grant(i, str(i), "h") for i in range(1, 5))),
                         [("t", "claim", "3", ("S3",))])

    def test_new_handles_per_account(self):
        self.assertEqual(results(*(grant(i, "a", str(i)) for i in range(1, 4))),
                         [("t", "claim", "3", ("S4",))])

    def test_accounts_converge_on_one_recipient(self):
        self.assertEqual(results(*(grant(i, str(i), str(i), "r") for i in range(1, 4))),
                         [("t", "claim", "3", ("S5",))])

    def test_joint_reasons_stay_in_one_case(self):
        self.assertEqual(results(grant(1, "a", "h", "r"), grant(2, "b", "h", "r"), breadth=2),
                         [("t", "claim", "2", ("S3", "S5"))])

    def test_same_account_and_retransmission_do_not_inflate_counts(self):
        first = grant(1, "a", "h", "r")
        self.assertEqual(results(first, replace(first, at=2), grant(3, "a", "h", "r"),
                                 grant(4, "b", "h", "r")), [])

    def test_duplicate_does_not_refresh_window(self):
        first = grant(1, "a", "h")
        self.assertEqual(results(first, replace(first, at=9), grant(11, "b", "h"), breadth=2), [])

    def test_unknown_links_do_not_form_a_shared_bucket(self):
        self.assertEqual(results(grant(1, "a", ""), grant(2, "b", ""), breadth=2), [])
        self.assertEqual(results(grant(1, "", "h1", "r"), grant(2, "", "h2", "r"), breadth=2), [])

    def test_attempts_are_not_completions(self):
        pending = replace(grant(1, "a", "h"), committed=False)
        self.assertEqual(results(pending, grant(2, "b", "h"), breadth=2), [])

    def test_scope_isolation(self):
        for field in ("tenant", "action"):
            with self.subTest(field=field):
                self.assertEqual(results(grant(1, "a", "h", "r"),
                                         replace(grant(2, "b", "h", "r"), **{field: "other"}),
                                         breadth=2), [])
                self.assertEqual(results(step(1), replace(step(2, "BY"), **{field: "other"})), [])

    def test_conflicting_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            results(grant(1, "a", "h"), grant(1, "b", "h"))

    def test_invalid_configuration_or_missing_scope(self):
        for field, value in (("seconds", 0), ("breadth", 1), ("breadth", True)):
            with self.assertRaises(ValueError):
                results(**{field: value})
        for field, value in (("tenant", ""), ("action", " "), ("step", 0), ("committed", "false")):
            with self.assertRaises(ValueError):
                replace(step(1), **{field: value})


if __name__ == "__main__":
    unittest.main()

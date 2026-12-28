"""Offline tests for statement_compare.compare(): pending rows replaced by the lines that post them.

    python -m unittest discover tests
"""
import os
import sys
import types
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
sys.modules.setdefault("dv", types.ModuleType("dv"))
import statement_compare as sc  # noqa: E402

SHOT = sc.O + sc.SOURCES.index("Screenshot")


def row(i, date, amount, desc, pending=True):
    return {"id": i, "date": date, "amount": amount, "description": desc, "balance": None, "source": SHOT,
            "ref": None, "posted": None, "pending": pending, "used": False}


def line(date, amount, desc):
    return {"date": date, "amount": amount, "description": desc}


def updated(res):
    return [(l["date"], l["amount"], r["id"]) for l, r in res["update"]]


class PendingRows(unittest.TestCase):
    def test_same_day_exact_clears_pending(self):
        res = sc.compare([line("2026-12-03", -10.0, "UBER")], [row("a", "2026-12-03", -10.0, "UBER")], False)
        self.assertEqual(updated(res), [("2026-12-03", -10.0, "a")])
        self.assertEqual(res["existing"], [])

    def test_posts_later_same_amount(self):
        res = sc.compare([line("2026-12-05", -10.0, "UBER *TRIP")], [row("a", "2026-12-03", -10.0, "Uber")], True)
        self.assertEqual(updated(res), [("2026-12-05", -10.0, "a")])
        self.assertEqual(res["new"], [])

    def test_amount_changed_same_description(self):
        res = sc.compare([line("2026-12-04", -55.0, "HOTEL X")], [row("a", "2026-12-02", -100.0, "Hotel X")], False)
        self.assertEqual(updated(res), [("2026-12-04", -55.0, "a")])

    def test_closest_date_first(self):
        rows = [row("a", "2026-12-01", -10.0, "A"), row("b", "2026-12-04", -10.0, "B")]
        res = sc.compare([line("2026-12-05", -10.0, "C")], rows, True)
        self.assertEqual(updated(res), [("2026-12-05", -10.0, "b")])

    def test_outside_window_is_new(self):
        res = sc.compare([line("2026-12-15", -10.0, "UBER")], [row("a", "2026-12-03", -10.0, "UBER")], True)
        self.assertEqual(res["update"], [])
        self.assertEqual(len(res["new"]), 1)

    def test_not_pending_row_unchanged(self):
        res = sc.compare([line("2026-12-05", -10.0, "UBER")], [row("a", "2026-12-03", -10.0, "UBER", False)], False)
        self.assertEqual(res["update"], [])
        self.assertEqual(len(res["new"]), 1)


if __name__ == "__main__":
    unittest.main()


class WiseConnectorRows(unittest.TestCase):
    """Lines typed from the Wise connector carry the Wise ID; the next app statement finalises them by reference."""

    def ref_row(self, pending):
        r = row("w", "2026-12-14", -415.56, "Agoda", pending)
        r["ref"] = "CARD_TRANSACTION-1"
        return r

    def ref_line(self):
        l = line("2026-12-15", -415.56, "Agoda")
        l.update(bank_reference="CARD_TRANSACTION-1", balance=100.0)
        return l

    def test_pending_with_reference_posts(self):
        res = sc.compare([self.ref_line()], [self.ref_row(True)], False)
        self.assertEqual(updated(res), [("2026-12-15", -415.56, "w")])

    def test_settled_screenshot_row_finalised_by_export(self):
        res = sc.compare([self.ref_line()], [self.ref_row(False)], False, over_screenshots=True)
        self.assertEqual(updated(res), [("2026-12-15", -415.56, "w")])

    def test_settled_screenshot_row_kept_by_another_screenshot(self):
        res = sc.compare([self.ref_line()], [self.ref_row(False)], False)
        self.assertEqual(updated(res), [])
        self.assertEqual(len(res["existing"]), 1)

    def test_other_wise_id_is_another_payment(self):  # two Grab trips on one day, the first still pending
        l = line("2026-12-14", -410.00, "Agoda")
        l["bank_reference"] = "CARD_TRANSACTION-2"
        res = sc.compare([l], [self.ref_row(True)], False)
        self.assertEqual((updated(res), res["possible"], res["new"]), ([], [], [l]))

    def test_same_wise_id_new_amount_posts(self):
        l = self.ref_line()
        l["amount"] = -410.00
        res = sc.compare([l], [self.ref_row(True)], False)
        self.assertEqual(updated(res), [("2026-12-15", -410.00, "w")])

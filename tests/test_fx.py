"""Offline tests for the first in, first out rule in scripts/fx.py (stub Dataverse data, no sign-in).

    python -m unittest discover tests
"""
import os
import sys
import types
import unittest

SCRIPTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts")
AUD, THB = "aud", "thb"


def load_fx(tables):
    saved = sys.modules.get("dv")
    sys.modules["dv"] = types.SimpleNamespace(get_all=lambda path: [dict(r) for r in tables.get(path.split("?")[0], [])])
    sys.path.insert(0, SCRIPTS)
    try:
        sys.modules.pop("fx", None)
        import fx
        return fx
    finally:
        sys.path.remove(SCRIPTS)
        sys.modules.pop("fx", None)
        if saved is None:
            sys.modules.pop("dv")
        else:
            sys.modules["dv"] = saved


def ft(i, day, foreign, aud, created="2026-12-23T01:00:00Z", acct="w", notes=None, status=None):
    return {"lzw_financetransactionid": i, "lzw_name": i, "lzw_transactiondate": f"{day}T02:00:00Z", "lzw_type": 859130000,
            "lzw_amount": aud, "lzw_originalamount": foreign, "lzw_notes": notes, "lzw_reconciliationstatus": status,
            "_lzw_paidfrom_value": acct, "_lzw_transferto_value": None, "_lzw_originalcurrency_value": THB, "createdon": created}


def line(i, day, amount, orig, cur, acct="w", name="", merchant=None, other=None, cat=None):
    return {"lzw_bankstatementlineid": i, "lzw_name": name, "lzw_merchant": merchant, "lzw_transactiondate": day,
            "lzw_amount": amount, "lzw_originalamount": orig, "lzw_bankcategory": cat, "_lzw_bankaccount_value": acct,
            "_lzw_originalcurrency_value": cur, "_lzw_transfercounterpart_value": other, "createdon": f"{day}T05:00:00Z"}


def tables(lines, fts, matches=(), name="Wise THB"):
    return {"transactioncurrencies": [{"transactioncurrencyid": AUD, "isocurrencycode": "AUD", "exchangerate": 1},
                                      {"transactioncurrencyid": THB, "isocurrencycode": "THB", "exchangerate": 25}],
            "lzw_bankaccounts": [{"lzw_bankaccountid": "w", "lzw_name": name, "_lzw_accountcurrency_value": THB,
                                  "lzw_lastrate": None if name.startswith("Wise") else 20},
                                 {"lzw_bankaccountid": "wa", "lzw_name": "Wise", "_lzw_accountcurrency_value": AUD, "lzw_lastrate": None}],
            "lzw_bankstatementlines": lines, "lzw_financetransactions": fts, "lzw_reconciliationmatchs": list(matches)}


class Fifo(unittest.TestCase):
    def changes(self, t, kind="changes"):
        r = load_fx(t).fifo()["w"]
        return {o.row["lzw_name"]: new for o, new in r[kind]}, r

    def test_batches_tally_exactly(self):
        b = load_fx({}).Batches([(3000, 138.63), (2185, 100.0)])
        got = [b.take(x) for x in (100, 200, 200, 200, 360, 209, 1000, 2000, 916)]
        self.assertEqual(round(sum(got), 2), 238.63)
        self.assertEqual(b.left(), (0, 0))

    def test_spend_across_two_batches(self):
        b = load_fx({}).Batches([(1000, 50.0), (1000, 40.0)])
        self.assertEqual(b.take(900), 45.0)
        self.assertEqual(b.take(200), 9.0)  # 100 at 20 and 100 at 25

    def test_cash_since(self):
        lines = [line("c1", "2026-12-01", 50.0, 1000, THB, cat="Conversion"), line("c2", "2026-12-24", 40.0, 1000, THB, cat="Conversion")]
        old = ft("old", "2026-12-02", 900, 44.0, created="2026-12-02T03:00:00Z")
        ch, _ = self.changes(tables(lines, [old, ft("new", "2026-12-25", 200, 8.0)], name="IDR Cash"))
        self.assertEqual(ch, {"new": 9.0})  # the old one keeps its AUD but used up its batch

    def test_split_bill_is_only_reported(self):
        lines = [line("c1", "2026-12-01", 50.0, 1000, THB, cat="Conversion")]
        t = tables(lines, [ft("bill", "2026-12-25", 800, 10.0, notes="44 - Friend 34")], name="THB Cash")
        self.assertEqual(self.changes(t)[0], {})
        self.assertEqual(self.changes(t, "kept")[0], {"bill": 40.0})

    def test_returned_deposit_is_a_batch(self):
        lines = [line("c1", "2026-12-01", 50.0, 1000, THB, cat="Conversion"), line("back", "2026-12-26", 25.0, 500, THB, cat="Refund")]
        t = tables(lines, [ft("deposit", "2026-12-23", 500, 0, notes="25 - 25 refund"), ft("lunch", "2026-12-25", 200, 9.0)], name="THB Cash")
        ch, r = self.changes(t)
        self.assertEqual(ch, {"lunch": 10.0})
        self.assertEqual(r["left"].left(), (800, 40.0))

    def test_wise_conversion_then_line_not_counted_twice(self):
        lines = [line("in", "2026-12-23", 1000, 50.0, AUD), line("out", "2026-12-25", -400, -400, THB)]
        ch, r = self.changes(tables(lines, [ft("lunch", "2026-12-24", 400, 18.0)]))
        self.assertEqual(ch, {"lunch": 20.0})
        self.assertEqual(r["left"].left(), (600, 30.0))

    def test_wise_refund_at_purchase_rate(self):
        t = tables([line("in", "2026-12-23", 1000, 1000, THB, name="Refund from Agoda", merchant="Agoda")],
                   [ft("lunch", "2026-12-24", 400, 18.0)])
        fx = load_fx(t)
        plain = fx.dv.get_all
        bought = [line("b", "2026-12-20", -100.0, -2000, THB, acct="wa", name="Agoda", merchant="Agoda")]
        fx.dv.get_all = lambda p: bought if "_lzw_bankaccount_value eq wa" in p else plain(p)
        self.assertEqual([n for _, n in fx.fifo()["w"]["changes"]], [20.0])

    def test_wise_payment_split_with_aud_balance(self):
        lines = [line("in", "2026-12-23", 1000, 50.0, AUD), line("out", "2026-12-25", -400, -400, THB)]
        ms = [{"lzw_allocatedamount": a, "_lzw_financetransaction_value": "lunch", "_lzw_bankstatementline_value": l,
               "_transactioncurrencyid_value": c} for a, l, c in ((-400, "out", THB), (-0.73, "x", AUD))]
        ch, _ = self.changes(tables(lines, [ft("lunch", "2026-12-25", 415, 18.0, status=859130002)], ms))
        self.assertEqual(ch, {"lunch": 20.73})


if __name__ == "__main__":
    unittest.main()

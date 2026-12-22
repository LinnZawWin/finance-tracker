"""Offline tests for scripts/reconcile.py: the script runs as a dry run against stub Dataverse data.

    python -m unittest discover tests
"""
import os
import runpy
import sys
import types
import unittest

SCRIPTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
AMEX, FLEX, EVERYDAY = "acc-amex", "acc-flex", "acc-everyday"
ACCOUNTS = [
    {"lzw_bankaccountid": AMEX, "lzw_name": "AMEX", "lzw_accountnumber": None},
    {"lzw_bankaccountid": FLEX, "lzw_name": "ANZ Plus Flex Saver", "lzw_accountnumber": "111-222 333444555"},
    {"lzw_bankaccountid": EVERYDAY, "lzw_name": "ANZ Plus Everyday", "lzw_accountnumber": "111-222 666777888"},
]


def line(i, account, date, amount, name):
    return {"lzw_bankstatementlineid": i, "lzw_name": name, "lzw_transactiondate": date, "lzw_amount": amount,
            "lzw_allocatedamount": 0, "lzw_originalamount": None, "lzw_merchant": None, "lzw_bankreference": None,
            "_lzw_bankaccount_value": account, "_transactioncurrencyid_value": None, "lzw_ispending": False,
            "_lzw_originalcurrency_value": None}


def run(lines, fts=()):
    """Run reconcile.py (dry run) on these rows; return what it reported."""
    out = []

    def get_all(url):
        for prefix, rows in (("lzw_bankaccounts", ACCOUNTS), ("lzw_bankstatementlines", lines),
                             ("lzw_financetransactions", list(fts)), ("lzw_bankrules", []),
                             ("lzw_financecategories", [])):
            if url.startswith(prefix):
                return [dict(r) for r in rows]
        raise AssertionError(url)

    stubs = {
        "dv": types.SimpleNamespace(get=lambda url: {"value": [{"transactioncurrencyid": "cur-aud"}]}, get_all=get_all),
        "lock": types.SimpleNamespace(),
        "report": types.SimpleNamespace(detail=out.append, need=lambda s, kind="item": out.append(s)),
        "fx": types.SimpleNamespace(fifo_run=lambda apply: 0),
        "cash_lines": types.SimpleNamespace(run=lambda apply: None),
        "recalc": types.SimpleNamespace(rollup=lambda *a: None),
    }
    saved_mods = {k: sys.modules.get(k) for k in stubs}
    saved_argv = sys.argv
    sys.modules.update(stubs)
    sys.argv = ["reconcile.py"]
    try:
        runpy.run_path(os.path.join(SCRIPTS, "reconcile.py"), run_name="__main__")
    except SystemExit:
        pass
    finally:
        sys.argv = saved_argv
        for k, v in saved_mods.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    return out


class CardPayment(unittest.TestCase):
    def test_named_card_payment_wins_over_same_amount_rival(self):
        """23/24 Nov: AMEX direct debit +1,000, Flex PAYMENT TO AMERICAN EXPRESS -1,000 and W Support -1,000."""
        out = run([
            line("l1", AMEX, "2026-11-23", 1000, "DIRECT DEBIT RECEIVED"),
            line("l2", FLEX, "2026-11-24", -1000, "PAYMENT TO AMERICAN EXPRESS 3712"),
            line("l3", FLEX, "2026-11-24", -1000, "PAYMENT TO W SUPPORT"),
        ])
        transfers = [s for s in out if s.lstrip().startswith("transfer:")]
        self.assertEqual(len(transfers), 1, out)
        self.assertIn("PAYMENT TO AMERICAN EXPRESS", transfers[0])
        self.assertIn("DIRECT DEBIT RECEIVED", transfers[0])
        self.assertFalse([s for s in out if "unsure" in s], out)

    def test_unnamed_rivals_stay_unsure(self):
        """No description names the card: two same-amount counterparts are still left for the owner."""
        out = run([
            line("l1", AMEX, "2026-11-23", 1000, "DIRECT DEBIT RECEIVED"),
            line("l2", FLEX, "2026-11-24", -1000, "PAYMENT TO W SUPPORT"),
            line("l3", EVERYDAY, "2026-11-24", -1000, "PAYMENT TO JOINT MAIN"),
        ])
        self.assertFalse([s for s in out if s.lstrip().startswith("transfer:")], out)
        self.assertTrue([s for s in out if "unsure" in s], out)

    def test_bank_direct_debit_is_not_a_transfer(self):
        """A plain DIRECT DEBIT on a bank account (a bill) is not a transfer description."""
        out = run([
            line("l1", FLEX, "2026-11-24", -122.22, "DIRECT DEBIT 123456 ALTOGETHER"),
            line("l2", EVERYDAY, "2026-11-24", 122.22, "TRANSFER FROM FLEX"),
        ])
        self.assertFalse([s for s in out if s.lstrip().startswith("transfer:")], out)


def ft(i, account, when, amount, name, payee):
    return {"lzw_financetransactionid": i, "lzw_name": name, "lzw_transactiondate": when, "lzw_type": 859130000,
            "lzw_payee": payee, "lzw_amount": amount, "lzw_actualamount": 0, "lzw_notes": None,
            "_lzw_paidfrom_value": account, "lzw_originalamount": None, "_lzw_originalcurrency_value": None}


class ExactAlone(unittest.TestCase):
    """Owner, 2026-12-13: an exact amount on the same account with no other candidate is linked though the payee differs."""

    def test_exact_amount_without_rival_is_confirmed(self):
        import contextlib, io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            out = run([line("l1", AMEX, "2026-12-11", -25.98, "DESTINATION BRISBANE BRISBANE")],
                      [ft("t1", AMEX, "2026-12-11T02:00:00Z", 25.98, "Beer x2", "Aloria")])
        printed = buf.getvalue().splitlines()
        self.assertTrue([s for s in out if s.lstrip().startswith("confirm:")], out)
        self.assertIn("confirm: FT 2026-12-11 Beer x2 25.98 <-> line 2026-12-11 DESTINATION BRISBANE BRISBANE -25.98",
                      "\n".join(printed))

    def test_exact_amount_with_rival_stays_for_owner(self):
        out = run([line("l1", AMEX, "2026-12-11", -25.98, "DESTINATION BRISBANE BRISBANE"),
                   line("l2", AMEX, "2026-12-12", -25.98, "SOME OTHER BAR")],
                  [ft("t1", AMEX, "2026-12-11T02:00:00Z", 25.98, "Beer x2", "Aloria")])
        self.assertFalse([s for s in out if s.lstrip().startswith("confirm:")], out)

if __name__ == "__main__":
    unittest.main()

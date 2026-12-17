"""Current balance of bank accounts, worked out like the web page's Balances section (no writes).

    python scripts/balance.py [short name ...] [--days N]

Balance = the latest known balance (running balance of the newest line, or the latest statement's closing balance),
plus the lines dated after it, plus the unreconciled Finance Transactions dated after it (Paid From out, Income in,
Transfer To in). Cash accounts have no balances: the sum of their cash lines plus the transactions with no cash line
yet. Foreign accounts are in their own currency. Default accounts: Wise. With --days, also lists the open Planned
Transactions paid from each account in the next N days (default 2), for the Wise top-up check
("Wise top-up check" in docs/planned-transactions.md).
"""
import argparse
import datetime as dt
import re
import sys
import urllib.parse
from collections import defaultdict
from zoneinfo import ZoneInfo

import dv

OPT = 859130000
LOCAL = ZoneInfo("Australia/Brisbane")


def q(path, flt):
    return dv.get_all(f"{path}&$filter={urllib.parse.quote(flt)}")


def day_end(day, opening, lv):
    """The balance at the end of a day of lines with running balances but no line numbers (Wise).

    Follow the chain from the opening balance (each line starts where the one before ended). A day that comes back to
    an earlier balance (money in and straight out again) has no line whose balance no other line starts from, so the
    chain needs the opening. If it does not cover the day (a merged card payment carries its last row's balance, or the
    export skipped a reversed card check), the opening plus the day's lines: every Wise line is imported.
    """
    rbv = lambda l: round(float(l["lzw_runningbalance"]), 2)
    left, cur = list(day), round(opening, 2)
    while left:
        nxt = next((l for l in left if round(rbv(l) - lv(l), 2) == cur), None)
        if nxt is None:
            break
        left.remove(nxt)
        cur = rbv(nxt)
    return cur if not left else round(opening + sum(lv(l) for l in day), 2)


def ft_day(t):
    return dt.datetime.fromisoformat(t["lzw_transactiondate"].replace("Z", "+00:00")).astimezone(LOCAL).date().isoformat()


def balances(names):
    accs = q("lzw_bankaccounts?$select=lzw_name,lzw_shortname,_lzw_accountcurrency_value,lzw_lastrate", "statecode eq 0")
    want = [a for a in accs if {s.strip().lower() for s in (a["lzw_shortname"] or "").split(";")} & {n.lower() for n in names}]
    curs = {c["transactioncurrencyid"]: c for c in dv.get_all("transactioncurrencies?$select=isocurrencycode,exchangerate")}
    aud = next(k for k, c in curs.items() if c["isocurrencycode"] == "AUD")
    out = []
    fts = q("lzw_financetransactions?$select=lzw_name,lzw_transactiondate,lzw_type,lzw_amount,lzw_originalamount,"
            "_lzw_originalcurrency_value,_lzw_paidfrom_value,_lzw_transferto_value", f"statecode eq 0 and lzw_reconciliationstatus eq {OPT}")
    for a in want:
        aid, cur = a["lzw_bankaccountid"], a["_lzw_accountcurrency_value"]
        foreign = bool(cur) and cur != aud
        rate = float(a["lzw_lastrate"] or 0) or (float(curs[cur]["exchangerate"]) if cur else 1.0)
        st = q("lzw_bankstatements?$select=lzw_periodend,lzw_closingbalance&$orderby=lzw_periodend desc&$top=1",
               f"statecode eq 0 and _lzw_bankaccount_value eq {aid} and lzw_closingbalance ne null and lzw_periodend ne null")
        base = {"date": st[0]["lzw_periodend"], "bal": float(st[0]["lzw_closingbalance"])} if st else None
        flt = f"statecode eq 0 and _lzw_bankaccount_value eq {aid}" + (f" and lzw_transactiondate gt {base['date']}" if base else "")
        ls = q("lzw_bankstatementlines?$select=lzw_name,lzw_status,lzw_bankcategory,lzw_transactiondate,lzw_amount,lzw_originalamount,_lzw_originalcurrency_value,"
               "lzw_runningbalance,lzw_linenumber,lzw_bankreference,createdon", flt)

        def lv(l):
            if foreign and l["_lzw_originalcurrency_value"] == cur and l["lzw_originalamount"] is not None:
                # cash lines keep Original Amount positive, so its sign comes from Amount
                return abs(float(l["lzw_originalamount"])) * (-1 if float(l["lzw_amount"] or 0) < 0 else 1)
            return float(l["lzw_amount"] or 0)

        def fv(t):
            if not foreign:
                return float(t["lzw_amount"] or 0)
            if t["_lzw_originalcurrency_value"] == cur and t["lzw_originalamount"] is not None:
                return float(t["lzw_originalamount"])
            return float(t["lzw_amount"] or 0) * rate

        rb = [l for l in ls if l["lzw_runningbalance"] is not None]
        if rb:
            last = max(l["lzw_transactiondate"] for l in rb)
            if not base or last >= base["date"]:
                day = [l for l in rb if l["lzw_transactiondate"] == last]
                if any(l["lzw_linenumber"] is not None for l in day):
                    end = max(day, key=lambda l: l["lzw_linenumber"] if l["lzw_linenumber"] is not None else -1)
                    end = float(end["lzw_runningbalance"])
                else:   # no line numbers (Wise): see day_end()
                    opening = (base["bal"] if base else 0) + sum(
                        lv(l) for l in ls if (not base or l["lzw_transactiondate"] > base["date"]) and l["lzw_transactiondate"] < last
                        and not (l["lzw_runningbalance"] is None and l["lzw_bankcategory"] == "Interest"))
                    end = day_end(day, opening, lv)
                base = {"date": last, "bal": end, "rb": True, "chain": not any(l["lzw_linenumber"] is not None for l in day)}
        # Wise interest returns (Bank Category Interest, no running balance) are left out of Wise's running balance.
        # A Wise line on the base day with no running balance (typed from the Wise connector or an app screenshot,
        # not yet finalised by an app statement) is not in the running balance either.
        after = [l for l in ls if not base or l["lzw_transactiondate"] > base["date"]
                 or (base.get("rb") and l["lzw_runningbalance"] is None and l["lzw_bankcategory"] == "Interest")
                 or (base.get("chain") and l["lzw_transactiondate"] == base["date"] and l["lzw_runningbalance"] is None)]
        bal = (base["bal"] if base else 0) + sum(lv(l) for l in after)
        has_line = {m.group(1).lower() for l in ls if (m := re.match(r"FT-([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})(-in|-out)?$", l["lzw_bankreference"] or "", re.I))}
        frm, pend = base["date"] if base else "", []
        day_amts = {f"{abs(float(l['lzw_amount'] or 0)):.2f}" for l in ls if l["lzw_transactiondate"] == frm}
        for t in fts:
            if t["lzw_financetransactionid"].lower() in has_line or ft_day(t) < frm:
                continue
            # On the day of a running balance (Wise) the day's lines are known: count it unless one has its amount.
            if ft_day(t) == frm and not (base.get("rb") and f"{abs(float(t['lzw_amount'] or 0)):.2f}" not in day_amts):
                continue
            if t["_lzw_paidfrom_value"] == aid:
                pend.append((t, (1 if t["lzw_type"] == OPT + 1 else -1) * fv(t)))
            if t["lzw_type"] == OPT + 2 and t["_lzw_transferto_value"] == aid:
                pend.append((t, fv(t)))
        bal = round(bal + sum(v for _, v in pend), 2)
        as_of = base["date"] if base else max((l["lzw_transactiondate"] for l in ls), default="")
        out.append({"acc": a, "code": curs[cur]["isocurrencycode"] if foreign else "AUD", "rate": rate,
                    "bal": bal, "as_of": as_of, "pend": pend, "from": frm, "lines": ls})
    # Wise top-ups come from Flex (owner, 2026-12-13): an Unmatched Wise "Money added" line dated after Flex's starting
    # balance has no Flex line yet, so it is taken off Flex. Needs both accounts in the list.
    short = lambda r: {x.strip().lower() for x in (r["acc"]["lzw_shortname"] or "").split(";")}
    flex = next((r for r in out if "flex" in short(r)), None)
    wise = next((r for r in out if "wise" in short(r)), None)
    if flex and wise:
        for l in wise["lines"]:
            if (l["lzw_status"] == OPT and float(l["lzw_amount"] or 0) > 0 and (l["lzw_name"] or "").lower().startswith("money added from")
                    and l["lzw_transactiondate"] > flex["from"]):
                v = -float(l["lzw_amount"])
                flex["pend"].append(({"lzw_name": "Wise top-up (Flex line not imported yet)",
                                      "lzw_transactiondate": l["lzw_transactiondate"] + "T02:00:00Z"}, v))
                flex["bal"] = round(flex["bal"] + v, 2)
    return out


def planned(aid, days):
    today = dt.datetime.now(LOCAL).date()
    end = dt.datetime.combine(today + dt.timedelta(days=days + 1), dt.time(), LOCAL).astimezone(dt.timezone.utc)
    start = dt.datetime.combine(today, dt.time(), LOCAL).astimezone(dt.timezone.utc)
    return q("appointments?$select=subject,scheduledstart,lzw_amount&$orderby=scheduledstart",
             f"statecode ne 1 and statecode ne 2 and _lzw_paidfrom_value eq {aid} and "
             f"scheduledstart ge {start:%Y-%m-%dT%H:%M:%SZ} and scheduledstart lt {end:%Y-%m-%dT%H:%M:%SZ}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*", default=["Wise"])
    ap.add_argument("--days", type=int, default=2)
    args = ap.parse_args()
    for r in balances(args.names):
        a = r["acc"]
        aud = "" if r["code"] == "AUD" else f" (~AUD {r['bal'] / r['rate']:,.2f})"
        print(f"{a['lzw_name']}: {r['code']} {r['bal']:,.2f}{aud}, as of {r['as_of']}")
        for t, v in r["pend"]:
            print(f"  not on statement: {ft_day(t)} {t['lzw_name']} {v:,.2f}")
        for p in planned(a["lzw_bankaccountid"], args.days):
            print(f"  planned: {p['scheduledstart'][:10]} {p['subject']} {p['lzw_amount']}")


if __name__ == "__main__":
    sys.exit(main())

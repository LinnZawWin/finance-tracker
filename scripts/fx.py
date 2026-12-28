"""Exchange rates of foreign cash-type accounts, by date ("Exchange rate of a foreign cash account" in
docs/entering-notes.md).

    python scripts/fx.py [account ...]            each account's exchange history and the rate in use now
    python scripts/fx.py --fifo [--apply]          revalue by first in, first out (below; dry run by default)
    python scripts/fx.py --sync [--apply]          set Last Rate / Last Rate Date to the latest exchange (dry run by default)

A rate account is an active Bank Account with a foreign Account Currency and a Last Rate (CNY Cash, THB Cash,
TAGTHAi Easy Pay, ...). Wise <CCY> balances and ANZ NZ Go have no Last Rate: their spends stay at the platform rate
(Reconciliation rule 5), so they are not rate accounts.

An exchange into a rate account (units of its currency per 1 AUD = foreign / AUD) is:
- a "Converted from AUD" line on it (cash_exchange.py: Bank Category Conversion, row currency AUD, Original Amount
  the foreign notes), or
- a Transfer Finance Transaction into it (Transfer To) from an AUD account, with Original Currency = its currency
  (an ATM withdrawal on a card, cash bought from a friend), unless its AUD is the foreign amount at the rate already
  in use (a friend paying back in cash, valued at Last Rate).
The latest rate (now only for Income; expenses are below) on day D is that of the latest exchange dated on or before D (several on one day:
the last one written). With none on or before D, the account's Last Rate (if dated on or before D, or undated),
else the earliest exchange. AUD = foreign amount / rate, rounded to cents.

First in, first out (owner, 2026-12-22; replaces the latest-rate rule for expenses): each amount put into a foreign
account is a batch with its own AUD, and money going out uses up the oldest batch before the next one, so a spend across
two batches is part at each rate. Each AUD is the difference between two rounded running totals, so the AUD of what a
batch paid for adds up to exactly the AUD of that batch (equal amounts may differ by a cent).
- Accounts: every rate account and every "Wise <CCY>" balance; not ANZ NZ Go. THB Cash and EDC 2026 Wristband are valued
  this way from their first day (FULL), the others for Finance Transactions created since SINCE (older ones keep their AUD
  but use up their batches). Wise spends charged from the AUD balance keep the AUD Wise charged.
- Cash accounts. In: positive Conversion and Refund lines, Transfers into the account, Income Paid From it. Out: Expenses and
  Transfers Paid From it and negative Conversion lines (a top-up of the wristband from THB Cash).
- Wise <CCY>. In: money added or converted from AUD at its AUD; a card refund at the rate of the purchase it refunds (the
  latest Wise line from the AUD balance with that merchant and currency); anything else at the currency's exchange rate.
  Out: its lines, and transactions Paid From it whose line has not arrived yet.
- Revalued: Expenses, and top-up line pairs between two of these accounts (the batch the other one receives). Money that
  leaves for any other account keeps its recorded AUD, and a split bill whose AUD would change is only reported.
- Order of what goes out: the date and time; a line has only a date, so it goes before the first transaction of that day
  that was created after it.
reconcile.py runs --fifo first, so entries made on the web page (latest rate) or out of order are corrected there.
"""
import datetime as dt
import os
import re
import sys
from collections import namedtuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dv

EXPENSE, INCOME, TRANSFER = 859130000, 859130001, 859130002
RECONCILED = 859130002
FULL = ("THB Cash", "EDC 2026 Wristband")  # first in, first out from their first day; the first tops up the second
SINCE = "2026-12-22T11:54:43Z"  # the other accounts: Finance Transactions created from here on
SPLIT_TOTAL = re.compile(r"^\s*(\d[\d,]*(?:\.\d+)?)\s*[-\u2212]")  # as cash_lines.TOTAL
TZ = dt.timezone(dt.timedelta(hours=10))  # Brisbane, as create_transactions.py


def local_day(value):
    """The Brisbane date of a Dataverse date (yyyy-mm-dd) or date-time (UTC) value."""
    if len(value) == 10:
        return dt.date.fromisoformat(value)
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(TZ).date()


def load():
    """{account id: {name, short, cur, code, last, last_on, events: [(day, rate, aud, foreign, what, created, kind)]}}"""
    curs = {c["transactioncurrencyid"]: c["isocurrencycode"] for c in dv.get_all("transactioncurrencies?$select=isocurrencycode")}
    aud = next(k for k, v in curs.items() if v == "AUD")
    accs = dv.get_all("lzw_bankaccounts?$select=lzw_name,lzw_shortname,_lzw_accountcurrency_value,lzw_lastrate,lzw_lastratedate"
                      "&$filter=statecode eq 0")
    is_aud = {a["lzw_bankaccountid"]: (a["_lzw_accountcurrency_value"] or aud) == aud for a in accs}
    out = {}
    for a in accs:
        c = a["_lzw_accountcurrency_value"]
        if c and c != aud and a["lzw_lastrate"]:
            out[a["lzw_bankaccountid"]] = dict(name=a["lzw_name"], short=(a["lzw_shortname"] or "").split(";")[0].strip(),
                                               cur=c, code=curs[c], last=float(a["lzw_lastrate"]),
                                               last_on=a["lzw_lastratedate"], events=[])
    if not out:
        return out
    ids = " or ".join(f"_lzw_bankaccount_value eq {i}" for i in out)
    for ln in dv.get_all("lzw_bankstatementlines?$select=lzw_name,lzw_transactiondate,lzw_amount,lzw_originalamount,"
                         "_lzw_bankaccount_value,_transactioncurrencyid_value,createdon&$filter=statecode eq 0 and "
                         f"lzw_bankcategory eq 'Conversion' and lzw_amount gt 0 and ({ids})"):
        a = out[ln["_lzw_bankaccount_value"]]
        if ln["_transactioncurrencyid_value"] == aud and (ln["lzw_originalamount"] or 0) > 0:
            a["events"].append((local_day(ln["lzw_transactiondate"]), ln["lzw_originalamount"] / ln["lzw_amount"],
                                ln["lzw_amount"], ln["lzw_originalamount"], ln["lzw_name"], ln["createdon"], "conversion"))
    tos = " or ".join(f"_lzw_transferto_value eq {i}" for i in out)
    for f in dv.get_all("lzw_financetransactions?$select=lzw_name,lzw_transactiondate,lzw_amount,lzw_originalamount,"
                        "_lzw_transferto_value,_lzw_paidfrom_value,_lzw_originalcurrency_value,createdon"
                        f"&$filter=statecode eq 0 and lzw_type eq {TRANSFER} and ({tos})"):
        a = out[f["_lzw_transferto_value"]]
        if (f["_lzw_originalcurrency_value"] == a["cur"] and (f["lzw_originalamount"] or 0) > 0 and (f["lzw_amount"] or 0) > 0
                and is_aud.get(f["_lzw_paidfrom_value"], False)):
            a["events"].append((local_day(f["lzw_transactiondate"]), f["lzw_originalamount"] / f["lzw_amount"],
                                f["lzw_amount"], f["lzw_originalamount"], f["lzw_name"], f["createdon"], "transfer"))
    for a in out.values():
        a["events"].sort(key=lambda e: (e[0], e[5]))
        # A transfer whose AUD is the foreign amount at the rate already in use (the previous exchange, else Last Rate),
        # such as a friend paying back in cash, was valued at that rate: it does not set a new one (nor change anything).
        # A Conversion line always does.
        kept, rate = [], a["last"]
        for e in a["events"]:
            if e[6] == "transfer" and abs(round(e[3] / rate + 1e-9, 2) - e[2]) < 0.005:
                a.setdefault("valued", []).append(e)
                continue
            kept.append(e)
            rate = e[1]
        a["events"] = kept
    return out


def rate_on(a, day):
    """(rate, where it comes from) for account a on day (a date)."""
    before = [e for e in a["events"] if e[0] <= day]
    if before:
        e = before[-1]
        return e[1], f"{e[4]} on {e[0]}"
    last_on = dt.date.fromisoformat(a["last_on"]) if a["last_on"] else None
    if last_on is None or last_on <= day or not a["events"]:
        return a["last"], f"Last Rate{f' of {last_on}' if last_on else ''}"
    e = a["events"][0]
    return e[1], f"{e[4]} on {e[0]} (no exchange before {day})"


def to_aud(a, day, foreign):
    rate, src = rate_on(a, day)
    return round(abs(foreign) / rate + 1e-9, 2), rate, src


def cents(x):
    return int(abs(x) * 100 + 0.5 + 1e-6)


class Batches:
    """What was put into an account, oldest first: [(foreign, aud)]. take(foreign) gives the AUD cost of the next spend."""

    def __init__(self, batches):
        self.batches, self.used = list(batches), 0.0

    def _cost(self, foreign):
        """AUD cost of the first `foreign` units; past the end, at the last batch's rate."""
        total = 0.0
        for n, (f, a) in enumerate(self.batches):
            if foreign <= f + 1e-9 or n == len(self.batches) - 1:
                return total + foreign * a / f
            total, foreign = total + a, foreign - f
        return total

    def take(self, foreign):
        before = cents(self._cost(self.used))
        self.used = round(self.used + abs(foreign), 2)
        return (cents(self._cost(self.used)) - before) / 100

    def left(self):
        """(foreign, AUD) not used yet; negative foreign = more went out than was put in."""
        return (round(sum(f for f, _ in self.batches) - self.used, 2),
                round(sum(a for _, a in self.batches) - cents(self._cost(self.used)) / 100, 2))


def order_outs(fts, lines):
    """Transactions by time, each line before the first transaction of its day created after it."""
    out = sorted(fts, key=lambda o: (o.day, o.time, o.created))
    for ln in sorted(lines, key=lambda o: (o.day, o.created)):
        at = next((n for n, o in enumerate(out) if o.day > ln.day or (o.day == ln.day and o.created > ln.created)), len(out))
        out.insert(at, ln)
    return out


Out = namedtuple("Out", "day time created kind row foreign aud")
DAYS = dt.timedelta(days=5)  # a Wise line and the open transaction it belongs to


def fifo():
    """{account id: {name, code, cur, left: Batches or None, changes: [(Out, new AUD)], kept: [...], problems: [...]}}.

    kept: money to other accounts and split bills whose AUD differs but stays as recorded."""
    curs = {c["transactioncurrencyid"]: c for c in dv.get_all("transactioncurrencies?$select=isocurrencycode,exchangerate")}
    code = {i: c["isocurrencycode"] for i, c in curs.items()}
    aud = next(i for i, c in code.items() if c == "AUD")
    accs, wise_aud = [], None
    for a in dv.get_all("lzw_bankaccounts?$select=lzw_name,lzw_lastrate,_lzw_accountcurrency_value"):
        c = a["_lzw_accountcurrency_value"]
        if a["lzw_name"] == "Wise":
            wise_aud = a["lzw_bankaccountid"]
        elif c and c != aud and (a["lzw_lastrate"] or a["lzw_name"] == f"Wise {code[c]}"):
            accs.append(a)
    accs.sort(key=lambda a: (FULL.index(a["lzw_name"]) if a["lzw_name"] in FULL else len(FULL), a["lzw_name"]))
    ids = {a["lzw_bankaccountid"]: a for a in accs}
    any_of = lambda col: " or ".join(f"{col} eq {i}" for i in ids)
    lines, fts = {i: [] for i in ids}, {i: [] for i in ids}
    for ln in dv.get_all("lzw_bankstatementlines?$select=lzw_name,lzw_merchant,lzw_transactiondate,lzw_amount,lzw_originalamount,"
                         "lzw_bankcategory,_lzw_bankaccount_value,_lzw_originalcurrency_value,_lzw_transfercounterpart_value,"
                         f"createdon&$filter=statecode eq 0 and ({any_of('_lzw_bankaccount_value')})"):
        lines[ln["_lzw_bankaccount_value"]].append(ln)
    ft_cols = ("lzw_name,lzw_transactiondate,lzw_type,lzw_amount,lzw_originalamount,lzw_notes,lzw_reconciliationstatus,"
               "_lzw_paidfrom_value,_lzw_transferto_value,_lzw_originalcurrency_value,createdon")
    for f in dv.get_all(f"lzw_financetransactions?$select={ft_cols}&$filter=statecode eq 0 and "
                        f"({any_of('_lzw_paidfrom_value')} or {any_of('_lzw_transferto_value')})"):
        for i in {f["_lzw_paidfrom_value"], f["_lzw_transferto_value"]} & set(ids):
            fts[i].append(f)
    line_acc = {ln["lzw_bankstatementlineid"]: i for i in ids for ln in lines[i]}
    res, moved = {}, {}  # moved: line id -> new AUD of a top-up received from another of these accounts
    for i, a in ids.items():
        name, cur = a["lzw_name"], a["_lzw_accountcurrency_value"]
        r = res[i] = dict(name=name, code=code[cur], cur=cur, left=None, changes=[], kept=[], problems=[])
        ours = lambda row: name in FULL or row["createdon"] >= SINCE
        if name.startswith("Wise "):
            _wise(r, lines[i], fts[i], cur, aud, curs, wise_aud, ours)
            continue
        ins, outs, line_outs, problems = [], [], [], r["problems"]
        for ln in lines[i]:
            # a "Refund" line is cash given back (a deposit): a batch at its AUD, but not an exchange (load())
            if ln["lzw_bankcategory"] != "Conversion" and not (ln["lzw_bankcategory"] == "Refund" and (ln["lzw_amount"] or 0) > 0):
                continue
            day, lid = local_day(ln["lzw_transactiondate"]), ln["lzw_bankstatementlineid"]
            if not ln["lzw_originalamount"] or not ln["lzw_amount"]:
                problems.append(f"no {code[cur]} or AUD amount: {day} {ln['lzw_name']}")
            elif ln["lzw_amount"] > 0:
                ins.append((day, ln["createdon"], abs(ln["lzw_originalamount"]), moved.get(lid, ln["lzw_amount"])))
            else:
                line_outs.append(Out(day, "", ln["createdon"], "line", ln, abs(ln["lzw_originalamount"]), -ln["lzw_amount"]))
        for f in fts[i]:
            day = local_day(f["lzw_transactiondate"])
            into = f["lzw_type"] == INCOME or (f["lzw_type"] == TRANSFER and f["_lzw_transferto_value"] == i)
            if f["_lzw_originalcurrency_value"] != cur or not f["lzw_originalamount"] or (into and not f["lzw_amount"]):
                problems.append(f"no {code[cur]} or AUD amount: {day} {f['lzw_name']}")
            elif into:
                ins.append((day, f["createdon"], f["lzw_originalamount"], f["lzw_amount"]))
            else:
                outs.append(_ft_out(f, day))
        if problems or not ins:
            continue
        b = r["left"] = Batches([(f, v) for _, _, f, v in sorted(ins, key=lambda e: e[:2])])
        for o in order_outs(outs, line_outs):
            new = b.take(o.foreign)
            other = o.row["_lzw_transfercounterpart_value"] if o.kind == "line" else None
            if not ours(o.row):
                continue
            if other in line_acc:
                moved[other] = new
            if abs(new - o.aud) >= 0.005:
                r["changes" if o.kind == "expense" or other in line_acc else "kept"].append((o, new))
        if b.left()[0] < 0:
            problems.append(f"{-b.left()[0]:,.2f} {code[cur]} more went out than was put in: the last batch's rate was used")
    return res


def _ft_out(f, day):
    """The Out of a Finance Transaction; a split bill (Notes start with the bill total) counts the whole bill."""
    m = SPLIT_TOTAL.match(f["lzw_notes"] or "") if f["lzw_type"] == EXPENSE else None
    whole = float(m[1].replace(",", "")) if m else 0
    split = whole > (f["lzw_amount"] or 0)
    kind = "split" if split else "expense" if f["lzw_type"] == EXPENSE else "transfer"
    return Out(day, f["lzw_transactiondate"], f["createdon"], kind, f, f["lzw_originalamount"], whole if split else f["lzw_amount"] or 0)


def _wise(r, lines, fts, cur, aud, curs, wise_aud, ours):
    """Fill r for a Wise <CCY> balance: its lines are in that currency, so they give the foreign amounts."""
    rate = lambda c: float(curs[c]["exchangerate"])
    ins, outs, bought = [], [], None
    for ln in sorted(lines, key=lambda x: (x["lzw_transactiondate"], x["createdon"])):
        day, amt, oc = local_day(ln["lzw_transactiondate"]), ln["lzw_amount"] or 0, ln["_lzw_originalcurrency_value"]
        if amt < 0:
            outs.append(Out(day, "", ln["createdon"], "line", ln, -amt, None))
        elif amt > 0:
            orig = abs(ln["lzw_originalamount"] or 0)
            if oc == aud and orig:
                value = orig
            elif oc and oc != cur and orig:
                value = orig / rate(oc)
            else:
                value = amt / rate(cur)
                who = (ln["lzw_merchant"] or "").strip().lower()
                if (ln["lzw_name"] or "").startswith("Refund from") and who and wise_aud:
                    if bought is None:
                        bought = dv.get_all("lzw_bankstatementlines?$select=lzw_name,lzw_merchant,lzw_transactiondate,lzw_amount,"
                                            f"lzw_originalamount&$filter=statecode eq 0 and _lzw_bankaccount_value eq {wise_aud} and "
                                            f"_lzw_originalcurrency_value eq {cur} and lzw_amount lt 0&$orderby=lzw_transactiondate")
                    hit = [x for x in bought if who == (x["lzw_merchant"] or x["lzw_name"] or "").strip().lower()
                           and x["lzw_originalamount"] and local_day(x["lzw_transactiondate"]) <= day]
                    if hit:
                        value = amt * abs(hit[-1]["lzw_amount"] / hit[-1]["lzw_originalamount"])
            ins.append((amt, cents(value) / 100))
    if not ins:
        if any(ours(f) for f in fts):
            r["problems"].append("nothing was put into it yet: sync Wise first")
        return
    # Which transaction each line paid, only where there is something to revalue
    new_fts = {f["lzw_financetransactionid"]: f for f in fts if ours(f) and f["lzw_type"] == EXPENSE
               and f["_lzw_originalcurrency_value"] == cur and f["lzw_originalamount"]}
    parts, paid_by = {t: [] for t in new_fts}, {}
    if new_fts:
        for m in dv.get_all("lzw_reconciliationmatchs?$select=lzw_allocatedamount,_lzw_financetransaction_value,"
                            "_lzw_bankstatementline_value,_transactioncurrencyid_value&$filter=statecode eq 0 and ("
                            + " or ".join(f"_lzw_financetransaction_value eq {t}" for t in new_fts) + ")"):
            parts[m["_lzw_financetransaction_value"]].append(m)
        for t, f in new_fts.items():
            if parts[t]:
                continue
            day = local_day(f["lzw_transactiondate"])
            near = [o for o in outs if o.row["lzw_bankstatementlineid"] not in paid_by and abs(o.day - day) <= DAYS
                    and abs(o.foreign - f["lzw_originalamount"]) < 0.005]
            if near:  # its line is here but not linked yet: one spend, not two
                best = min(near, key=lambda o: abs(o.day - day))
                paid_by[best.row["lzw_bankstatementlineid"]] = t
    waiting = [_ft_out(f, local_day(f["lzw_transactiondate"])) for t, f in new_fts.items()
               if not parts[t] and t not in paid_by.values()]
    b = r["left"] = Batches(ins)
    cost, value = {}, {}  # line id -> (AUD, foreign); transaction id -> AUD
    for o in order_outs(waiting, outs):
        new = b.take(o.foreign)
        if o.kind == "line":
            lid = o.row["lzw_bankstatementlineid"]
            cost[lid] = (new, o.foreign)
            if lid in paid_by:
                value[paid_by[lid]] = new
        else:
            value[o.row["lzw_financetransactionid"]] = new
    for t, f in new_fts.items():
        o, whole = _ft_out(f, local_day(f["lzw_transactiondate"])), True
        if parts[t]:  # this balance's part at its batches, an AUD part as charged
            total = 0.0
            for m in parts[t]:
                part, lid = m["lzw_allocatedamount"] or 0, m["_lzw_bankstatementline_value"]
                if lid in cost:
                    total -= part * cost[lid][0] / cost[lid][1]
                elif m["_transactioncurrencyid_value"] == aud:
                    total -= part
                else:
                    whole = False
            value[t] = round(total, 2)
            whole = whole and f["lzw_reconciliationstatus"] == RECONCILED
        if abs(value[t] - (f["lzw_amount"] or 0)) >= 0.005:
            r["changes" if whole and o.kind == "expense" else "kept"].append((o, value[t]))
    if b.left()[0] < 0 and new_fts:
        r["problems"].append(f"{-b.left()[0]:,.2f} {r['code']} more went out than was put in: sync Wise (the last batch's rate was used)")


def fifo_run(apply, verbose=True):
    """Print the plan and write it. Returns the number of changes. cash_lines.py then updates the generated lines."""
    ops, n = [], 0
    for r in fifo().values():
        for p in r["problems"]:
            if r["changes"] or r["left"] is None or r["name"] in FULL or r["name"].startswith("Wise "):
                print(f"  {r['name']}: PROBLEM {p}")
        for what in ("changes", "kept"):
            for o, new in r[what]:
                if verbose or what == "kept":
                    print(f"  {o.day} {o.row['lzw_name'][:40]:40} {r['code']} {o.foreign:,.2f}  AUD {o.aud:,.2f} -> {new:,.2f}"
                          f"  ({r['name']}{', NOT changed: ' + o.kind if what == 'kept' else ''})")
        for o, new in r["changes"]:
            n += 1
            if o.kind == "line":
                ops += [("PATCH", f"lzw_bankstatementlines({o.row['lzw_bankstatementlineid']})", {"lzw_amount": -new}),
                        ("PATCH", f"lzw_bankstatementlines({o.row['_lzw_transfercounterpart_value']})", {"lzw_amount": new})]
            else:
                ops.append(("PATCH", f"lzw_financetransactions({o.row['lzw_financetransactionid']})", {"lzw_amount": new}))
        if r["left"] and (r["changes"] or r["name"] in FULL):
            f, a = r["left"].left()
            print(f"First in, first out: {r['name']} {len(r['changes'])} to revalue; left {r['code']} {f:,.2f} = AUD {a:,.2f}")
    if apply and ops:
        dv.batch(ops)
        print(f"written: {n} revalued")
    elif ops:
        print("(dry run)")
    return n


def find(accs, key):
    k = key.lower()
    return [i for i, a in accs.items() if k in (a["name"].lower(), a["short"].lower())]


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--fifo" in sys.argv:
        if "--apply" in sys.argv:
            import cash_lines
            import lock
            with lock.held("fx.py --fifo"):
                fifo_run(True)
                cash_lines.run(True)
        else:
            fifo_run(False)
        return
    accs = load()
    pick = [i for k in args for i in find(accs, k)] if args else list(accs)
    if args and not pick:
        sys.exit("No rate account matches: " + ", ".join(args))
    if "--sync" in sys.argv:
        changes = []
        for i in pick:
            a = accs[i]
            if not a["events"]:
                continue
            e = a["events"][-1]
            rate, on = round(e[1], 6), str(e[0])
            if abs(rate - a["last"]) > 5e-7 or a["last_on"] != on:
                changes.append((i, rate, on))
                print(f"  {a['name']}: Last Rate {a['last']} ({a['last_on']}) -> {rate} ({on}, {e[4]})")
        if not changes:
            print("Last Rates match the latest exchanges.")
        elif "--apply" in sys.argv:
            for i, rate, on in changes:
                dv.patch(f"lzw_bankaccounts({i})", {"lzw_lastrate": rate, "lzw_lastratedate": on})
            print(f"written: {len(changes)} accounts")
        else:
            print("(dry run)")
        return
    for i in pick:
        a = accs[i]
        rate, src = rate_on(a, dt.datetime.now(TZ).date())
        print(f"{a['name']} ({a['code']}): Last Rate {a['last']} ({a['last_on']}); today {rate:.6f} from {src}")
        for e in sorted(a["events"] + [v + ("same",) for v in a.get("valued", [])], key=lambda e: (e[0], e[5])):
            print(f"    {e[0]}  {e[4][:45]:45} AUD {e[2]:,.2f} = {a['code']} {e[3]:,.2f}  ({e[1]:.6f}){'  same rate as the one in use' if len(e) > 7 else ''}")


if __name__ == "__main__":
    main()

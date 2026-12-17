"""Exchange rates of foreign cash-type accounts, by date ("Exchange rate of a foreign cash account" in
docs/entering-notes.md).

    python scripts/fx.py [account ...]            each account's exchange history and the rate in use now
    python scripts/fx.py --check [account ...]    Finance Transactions whose AUD Amount differs from the rule (no writes)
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
The rate for a Finance Transaction on day D is that of the latest exchange dated on or before D (several on one day:
the last one written). With none on or before D, the account's Last Rate (if dated on or before D, or undated),
else the earliest exchange. AUD = foreign amount / rate, rounded to cents.
"""
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dv

TRANSFER = 859130002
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


def find(accs, key):
    k = key.lower()
    return [i for i, a in accs.items() if k in (a["name"].lower(), a["short"].lower())]


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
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
    if "--check" in sys.argv:
        froms = " or ".join(f"_lzw_paidfrom_value eq {i}" for i in pick)
        bad = n = 0
        for f in dv.get_all("lzw_financetransactions?$select=lzw_name,lzw_transactiondate,lzw_amount,lzw_originalamount,"
                            "_lzw_paidfrom_value,_lzw_originalcurrency_value,lzw_type"
                            f"&$filter=statecode eq 0 and ({froms})&$orderby=lzw_transactiondate"):
            a = accs[f["_lzw_paidfrom_value"]]
            day = local_day(f["lzw_transactiondate"])
            if f["_lzw_originalcurrency_value"] != a["cur"] or not f["lzw_originalamount"]:
                print(f"  no {a['code']} amount: {day} {f['lzw_name']} AUD {f['lzw_amount']} ({a['name']})")
                continue
            n += 1
            want, rate, src = to_aud(a, day, f["lzw_originalamount"])
            if abs(want - (f["lzw_amount"] or 0)) >= 0.005:
                bad += 1
                print(f"  {day} {f['lzw_name'][:40]:40} {a['code']} {f['lzw_originalamount']:,.2f}  AUD {f['lzw_amount']:,.2f}"
                      f" -> {want:,.2f}  ({a['name']}, {rate:.6g} from {src})")
        print(f"{n} transactions checked, {bad} differ")
        return
    for i in pick:
        a = accs[i]
        rate, src = rate_on(a, dt.datetime.now(TZ).date())
        print(f"{a['name']} ({a['code']}): Last Rate {a['last']} ({a['last_on']}); today {rate:.6f} from {src}")
        for e in sorted(a["events"] + [v + ("same",) for v in a.get("valued", [])], key=lambda e: (e[0], e[5])):
            print(f"    {e[0]}  {e[4][:45]:45} AUD {e[2]:,.2f} = {a['code']} {e[3]:,.2f}  ({e[1]:.6f}){'  same rate as the one in use' if len(e) > 7 else ''}")


if __name__ == "__main__":
    main()

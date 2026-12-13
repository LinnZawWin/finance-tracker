"""Record a cash currency exchange as two paired lines, with no Finance Transaction (like a Wise conversion).

    python scripts/cash_exchange.py <date> <from account> <amount> <to account> <amount> [--notes "..."] [--apply]
    python scripts/cash_exchange.py 2026-12-12 Cash 150 IDRCash 1714000 --notes "Money changer, receipt 2312" --apply

Accounts are Bank Account names or Short Names; amounts are positive, each in its account's currency. Creates, once:
- a line "Converted to <CCY>" on the from account and "Converted from <CCY>" on the to account, in the Bank
  Statement "<account> - Conversions" (created when missing; Source Type Other, no period or balances);
- Bank Category "Conversion", Source Screenshot (hand-typed, so cash_lines.py leaves them alone), Status Transfer,
  each other's Transfer Counterpart, the same Bank Reference "CONV-<date>-<from>-<to>-<amount>";
- cash lines are AUD with the foreign figure as Original Amount (like the generated cash lines): Amount = the AUD side,
  Original Amount / Currency = the foreign side, signed like Amount (out negative, in positive).
When AUD is exchanged for a foreign currency, the to account's Last Rate becomes foreign / AUD (Foreign cash in
docs/entering-notes.md). Dry run by default; a rerun finds the existing pair by its reference and writes nothing.
"""
import argparse
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dv

OPT = 859130000
SCREENSHOT, TRANSFER, OTHER = OPT, OPT + 3, OPT + 3  # line Source, line Status, statement Source Type


def account(key, accs):
    k = key.lower()
    hit = [a for a in accs if a["lzw_name"].lower() == k or k in [s.strip().lower() for s in (a["lzw_shortname"] or "").split(";")]]
    if len(hit) != 1:
        sys.exit(f"Account not found (or not unique): {key}")
    return hit[0]


def statement(a, apply):
    name = f"{a['lzw_name']} - Conversions"
    found = dv.get(f"lzw_bankstatements?$select=lzw_bankstatementid&$filter=lzw_name eq '{name}' and "
                   f"_lzw_bankaccount_value eq {a['lzw_bankaccountid']}")["value"]
    if found:
        return found[0]["lzw_bankstatementid"]
    print(f"  new statement: {name}")
    if not apply:
        return None
    _, h = dv.call("POST", "lzw_bankstatements", {
        "lzw_name": name, "lzw_sourcetype": OTHER, "lzw_BankAccount@odata.bind": f"/lzw_bankaccounts({a['lzw_bankaccountid']})",
        "lzw_notes": "Cash currency exchanges (cash_exchange.py): hand-typed Conversion line pairs, no Finance Transaction."})
    return h.get("OData-EntityId", h.get("odata-entityid")).rsplit("(", 1)[1].rstrip(")")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("date"); p.add_argument("src"); p.add_argument("out", type=float)
    p.add_argument("dst"); p.add_argument("inn", type=float)
    p.add_argument("--notes"); p.add_argument("--apply", action="store_true")
    a = p.parse_args()
    dt.date.fromisoformat(a.date)
    accs = dv.get_all("lzw_bankaccounts?$select=lzw_name,lzw_shortname,_lzw_accountcurrency_value,lzw_lastrate&$filter=statecode eq 0")
    curs = {c["transactioncurrencyid"]: c["isocurrencycode"] for c in dv.get_all("transactioncurrencies?$select=isocurrencycode")}
    aud = next(k for k, v in curs.items() if v == "AUD")
    src, dst = account(a.src, accs), account(a.dst, accs)
    sc, dc = src["_lzw_accountcurrency_value"] or aud, dst["_lzw_accountcurrency_value"] or aud
    if sc != aud and dc != aud:
        sys.exit("One side must be AUD (cash lines are kept in AUD)")
    ref = f"CONV-{a.date}-{src['lzw_shortname'].split(';')[0]}-{dst['lzw_shortname'].split(';')[0]}-{a.out:g}"
    if dv.get(f"lzw_bankstatementlines?$select=lzw_bankstatementlineid&$filter=lzw_bankreference eq '{ref}' and statecode eq 0")["value"]:
        print(f"Already recorded: {ref}")
        return
    aud_amt, (fx_amt, fx_cur) = (a.out, (a.inn, dc)) if sc == aud else (a.inn, (a.out, sc))
    sides = [(src, -1, f"Converted to {curs[dc]}"), (dst, 1, f"Converted from {curs[sc]}")]
    for acc, sign, name in sides:
        print(f"  {acc['lzw_name']:12} {a.date} {name:22} AUD {sign * aud_amt:,.2f}  {curs[fx_cur]} {sign * fx_amt:,.2f}")
    rate = round(a.inn / a.out, 6) if sc == aud and dc != aud else None
    if rate:
        print(f"  {dst['lzw_name']} Last Rate -> {rate} ({a.date})")
    ids = []
    for acc, sign, name in sides:
        sid = statement(acc, a.apply)
        if not a.apply:
            continue
        _, h = dv.call("POST", "lzw_bankstatementlines", {
            "lzw_name": name, "lzw_transactiondate": a.date, "lzw_amount": round(sign * aud_amt, 2),
            "lzw_originalamount": round(sign * fx_amt, 2), "lzw_OriginalCurrency@odata.bind": f"/transactioncurrencies({fx_cur})",
            "lzw_bankcategory": "Conversion", "lzw_source": SCREENSHOT, "lzw_status": TRANSFER, "lzw_bankreference": ref,
            "lzw_duplicatekey": ref + ("-out" if sign < 0 else "-in"), "lzw_notes": a.notes,
            "lzw_BankStatement@odata.bind": f"/lzw_bankstatements({sid})",
            "lzw_BankAccount@odata.bind": f"/lzw_bankaccounts({acc['lzw_bankaccountid']})",
            "transactioncurrencyid@odata.bind": f"/transactioncurrencies({aud})"})
        ids.append(h.get("OData-EntityId", h.get("odata-entityid")).rsplit("(", 1)[1].rstrip(")"))
    if not a.apply:
        print("(dry run)")
        return
    for me, other in (ids, ids[::-1]):
        dv.patch(f"lzw_bankstatementlines({me})", {"lzw_TransferCounterpart@odata.bind": f"/lzw_bankstatementlines({other})"})
    if rate:
        dv.patch(f"lzw_bankaccounts({dst['lzw_bankaccountid']})", {"lzw_lastrate": rate, "lzw_lastratedate": a.date})
    print(f"written: {ref}")


if __name__ == "__main__":
    main()

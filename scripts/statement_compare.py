"""Compare parsed statement lines with the Bank Statement Lines already in Dataverse.

statement_import.py uses compare() and line_body() for every import and does the writing. The CLI below only
prints the comparison for one statement (new, existing, updates, possible duplicates) and never writes.

    python scripts/statement_compare.py --account "ANZ Plus Everyday" --source PDF --file lines.json

lines.json (keep it outside the repo): a list of objects
    {"date": "2026-01-31", "amount": -12.50, "description": "...", "balance": 100.00,
     "merchant": "...", "pending": false, "original_amount": -60.0}
Amounts are signed like the bank (negative = money out). "balance" and the last three are optional.

Rules
- Lines are compared by count per (date, amount, description): two identical purchases on one
  day are real, so only the shortfall is created.
- Running Balance separates identical lines when both sides have it.
- A PDF statement is final: an existing non-PDF row with the same date and amount is updated
  (description, balance, source) instead of creating a new line; only leftovers are created.
- A mid-cycle export (ANZ Transaction List) stores a line under its posted date; the statement gives the
  effective date. An existing row dated the line's posted date, with the same amount and description (or the
  same Bank Reference), is that line: it is updated and redated to the effective date (Posted Date kept).
- A pending row (Is Pending = Yes, usually typed from a screenshot) is replaced by the line that posts it: the same
  amount dated 1 day before to PENDING_DAYS after it, else the same description in that window (the amount
  changed, a hold or a tip), the closest date first. The row is updated (date, amount, description, Posted Date,
  Is Pending = No) and keeps its links. load_existing() reads PENDING_DAYS before the period for this.
- A leftover that shares date + amount (different description) or date + description (different
  amount) with an unused existing row is flagged as a possible duplicate and is not written
  unless statement_import.py gets --include-possible.
"""
import argparse
import json
import re

import datetime

import dv
import spec

O = spec.OPT
WISE_ID = re.compile(r"(CARD_TRANSACTION|TRANSFER)-\d+$")
SOURCES = ["Screenshot", "CSV", "PDF", "Generated"]
PENDING_DAYS = 7  # a pending line posts within this many days of its pending date


def norm(text):
    return re.sub(r"\s+", " ", (text or "").strip().upper())


def cents(x):
    return None if x is None else int(round(float(x) * 100))


def duplicate_key(line):
    bal = "" if line.get("balance") is None else f"{float(line['balance']):.2f}"
    ref = line.get("bank_reference") or ""
    return f"{line['date']}|{float(line['amount']):.2f}|{norm(line['description'])}|{bal}|{ref}"[:600]


# Optional line fields -> Bank Statement Line columns
OPTIONAL = {"posted_date": ("lzw_posteddate", None), "bank_reference": ("lzw_bankreference", 100),
            "card_holder": ("lzw_cardholder", 100), "fee": ("lzw_feeamount", None),
            "bank_category": ("lzw_bankcategory", 100), "line_number": ("lzw_linenumber", None),
            "notes": ("lzw_notes", None)}
STATUS = ["Unmatched", "Partly Matched", "Matched", "Transfer", "Ignored"]
_currency = {}


def currency_id(iso):
    if iso not in _currency:
        cur = dv.get(f"transactioncurrencies?$select=transactioncurrencyid&$filter=isocurrencycode eq '{iso}'")["value"]
        if not cur:
            raise SystemExit(f"Currency not in Dataverse: {iso}")
        _currency[iso] = cur[0]["transactioncurrencyid"]
    return _currency[iso]


def load_existing(account_id, start, end):
    start = (datetime.date.fromisoformat(start) - datetime.timedelta(days=PENDING_DAYS)).isoformat()  # pending rows
    rows = dv.get_all(
        "lzw_bankstatementlines?$select=lzw_bankstatementlineid,lzw_name,lzw_transactiondate,lzw_amount,"
        "lzw_runningbalance,lzw_source,lzw_ispending,lzw_bankreference,lzw_posteddate"
        f"&$filter=_lzw_bankaccount_value eq {account_id} and statecode eq 0 and "
        f"lzw_transactiondate ge {start} and lzw_transactiondate le {end}")
    return [{"id": r["lzw_bankstatementlineid"], "date": r["lzw_transactiondate"][:10], "amount": r["lzw_amount"],
             "description": r["lzw_name"], "balance": r.get("lzw_runningbalance"), "source": r.get("lzw_source"),
             "ref": r.get("lzw_bankreference"), "posted": (r.get("lzw_posteddate") or "")[:10] or None,
             "pending": bool(r.get("lzw_ispending")), "used": False} for r in rows]


def compare(incoming, existing, is_pdf, over_screenshots=False):
    """Returns dict of lists: existing, update [(line, row)], new, possible [(line, row)].
    over_screenshots: a CSV export (Kogan app) replaces the Screenshot rows it overlaps, as a PDF does (step 2)."""
    out = {"existing": [], "update": [], "new": [], "possible": []}

    def take(pred):
        for row in existing:
            if not row["used"] and pred(row):
                row["used"] = True
                return row
        return None

    def same_balance(line, row):
        a, b = cents(line.get("balance")), cents(row["balance"])
        r1, r2 = line.get("bank_reference"), row.get("ref")
        return (a is None or b is None or a == b) and (not r1 or not r2 or r1 == r2)

    def other_wise_id(line, row):  # a Wise ID never changes, so two different ones are two payments
        a, b = line.get("bank_reference") or "", row.get("ref") or ""
        return a != b and bool(WISE_ID.match(a) and WISE_ID.match(b))

    def same_ref(line, row):  # Bank Reference and Posted Date agree where both sides have them
        r1, r2 = line.get("bank_reference"), row.get("ref")
        p1, p2 = line.get("posted_date"), row.get("posted")
        return (not r1 or not r2 or r1 == r2) and (not p1 or not p2 or p1 == p2)

    rest = []
    for line in incoming:  # 0. same bank reference and amount: the same line, even if its date was corrected by hand
        ref = line.get("bank_reference")
        row = ref and take(lambda r: r.get("ref") == ref and cents(r["amount"]) == cents(line["amount"]))
        if not row and ref and line.get("recalculated"):  # a computed line (Wise "FX-<year>"): same reference, new amount
            row = take(lambda r: r.get("ref") == ref)
            if row:
                out["update"].append((line, row))
                continue
        if row and is_pdf and row["date"] == line.get("posted_date") != line["date"]:
            out["update"].append((line, row))  # stored under its posted date by a mid-cycle export: redate it
        elif row and ((row.get("pending") and not line.get("pending"))  # a pending row with its reference has posted
                      or (over_screenshots and row.get("source") == O + SOURCES.index("Screenshot"))):
            out["update"].append((line, row))  # or a typed row (Wise connector) that the export finalises
        else:
            (out["existing"] if row else rest).append(line)
    incoming, rest = rest, []
    if is_pdf:  # 0b. a mid-cycle export (ANZ Transaction List) dates a line by its posted date; the statement by
        for line in incoming:  # its effective date. The same posted date, amount and description is that line.
            posted = line.get("posted_date")
            row = posted and posted != line["date"] and take(
                lambda r: r["date"] == posted and cents(r["amount"]) == cents(line["amount"])
                and norm(r["description"]) == norm(line["description"]) and same_ref(line, r))
            (out["update"].append((line, row)) if row else rest.append(line))
        incoming, rest = rest, []
    for line in incoming:  # 1. exact matches, counted one for one (a pending row that has now posted: update it)
        row = take(lambda r: r["date"] == line["date"] and cents(r["amount"]) == cents(line["amount"])
                   and norm(r["description"]) == norm(line["description"]) and same_balance(line, r))
        if row and row.get("pending") and not line.get("pending"):
            out["update"].append((line, row))
        else:
            (out["existing"] if row else rest).append(line)
    if is_pdf:  # 1b. same day, amount and description, running balance differs (the export orders a day's lines
        incoming, rest = rest, []  # differently): the same line, counted one for one
        for line in incoming:
            row = take(lambda r: r["date"] == line["date"] and cents(r["amount"]) == cents(line["amount"])
                       and norm(r["description"]) == norm(line["description"]) and same_ref(line, r))
            (out["update"].append((line, row)) if row else rest.append(line))
    def posts(line, row):  # days from the pending row's date to the line's date, within the window
        days = (datetime.date.fromisoformat(line["date"]) - datetime.date.fromisoformat(row["date"])).days
        return row.get("pending") and not line.get("pending") and -1 <= days <= PENDING_DAYS

    def closest(line, pred):
        rows = [r for r in existing if not r["used"] and posts(line, r) and not other_wise_id(line, r) and pred(r)]
        if not rows:
            return None
        row = min(rows, key=lambda r: abs((datetime.date.fromisoformat(line["date"])
                                           - datetime.date.fromisoformat(r["date"])).days))
        row["used"] = True
        return row

    for same in (lambda l, r: cents(r["amount"]) == cents(l["amount"]),  # 1c. a pending row posts: same amount,
                 lambda l, r: norm(r["description"]) == norm(l["description"])):  # else same description
        incoming, rest = rest, []
        for line in incoming:
            row = closest(line, lambda r: same(line, r))
            (out["update"].append((line, row)) if row else rest.append(line))
    if is_pdf or over_screenshots:  # 2. a PDF finalises earlier screenshot / CSV rows; a CSV export, screenshot rows
        left = []
        older = (lambda r: r["source"] != O + SOURCES.index("PDF")) if is_pdf else \
            (lambda r: r["source"] == O + SOURCES.index("Screenshot"))
        for line in rest:
            match = lambda r, strict: (r["date"] == line["date"] and cents(r["amount"]) == cents(line["amount"])
                                       and older(r)
                                       and (not strict or cents(r["balance"]) == cents(line.get("balance"))))
            row = take(lambda r: match(r, True)) or take(lambda r: match(r, False) and same_balance(line, r))
            if row:
                out["update"].append((line, row))
            else:
                left.append(line)
        rest = left
    for line in rest:  # 3. leftovers: new, or flagged
        row = next((r for r in existing if not r["used"] and r["date"] == line["date"] and not other_wise_id(line, r) and (
            cents(r["amount"]) == cents(line["amount"]) or norm(r["description"]) == norm(line["description"]))), None)
        if row:
            out["possible"].append((line, row))
        else:
            out["new"].append(line)
    return out


def line_body(line, account_id, statement_id, source, aud):
    body = {
        "lzw_name": line["description"][:500], "lzw_transactiondate": line["date"], "lzw_amount": line["amount"],
        "lzw_source": O + SOURCES.index(source), "lzw_ispending": bool(line.get("pending")),
        "lzw_duplicatekey": duplicate_key(line),
        "lzw_BankAccount@odata.bind": f"/lzw_bankaccounts({account_id})",
        "lzw_BankStatement@odata.bind": f"/lzw_bankstatements({statement_id})",
    }
    if line.get("balance") is not None:
        body["lzw_runningbalance"] = line["balance"]
    if line.get("merchant"):
        body["lzw_merchant"] = line["merchant"][:200]
    if line.get("original_amount") is not None:
        body["lzw_originalamount"] = line["original_amount"]
    if line.get("original_currency"):
        body["lzw_OriginalCurrency@odata.bind"] = f"/transactioncurrencies({currency_id(line['original_currency'])})"
    for key, (col, length) in OPTIONAL.items():
        val = line.get(key)
        if val is not None and val != "":
            body[col] = val[:length] if length else val
    if line.get("status"):
        body["lzw_status"] = O + STATUS.index(line["status"])
    if aud:
        body["transactioncurrencyid@odata.bind"] = f"/transactioncurrencies({aud})"
    return body


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--account", required=True, help="Bank Account name")
    ap.add_argument("--source", required=True, choices=SOURCES)
    ap.add_argument("--file", required=True, help="JSON file with the parsed lines")
    a = ap.parse_args()

    incoming = json.load(open(a.file))
    if not incoming:
        print("no lines in file")
        return
    name = a.account.replace("'", "''")
    acc = dv.get(f"lzw_bankaccounts?$select=lzw_bankaccountid&$filter=lzw_name eq '{name}'")["value"]
    if not acc:
        raise SystemExit(f"Bank Account not found: {a.account}")
    account_id = acc[0]["lzw_bankaccountid"]
    dates = sorted(line["date"] for line in incoming)
    existing = load_existing(account_id, dates[0], dates[-1])
    res = compare(incoming, existing, a.source == "PDF")

    print(f"Account: {a.account}   Period: {dates[0]} to {dates[-1]}   Incoming: {len(incoming)}   "
          f"In Dataverse: {len(existing)}")
    print(f"  existing (no change): {len(res['existing'])}")
    print(f"  to update from PDF:   {len(res['update'])}")
    print(f"  new:                  {len(res['new'])}")
    print(f"  possible duplicates:  {len(res['possible'])}")
    for line, row in res["update"]:
        print(f"    UPDATE {line['date']} {line['amount']:>10.2f}  '{row['description']}' -> '{line['description']}'")
    for line in res["new"]:
        print(f"    NEW    {line['date']} {line['amount']:>10.2f}  {line['description']}")
    for line, row in res["possible"]:
        print(f"    CHECK  {line['date']} {line['amount']:>10.2f}  {line['description']}   vs existing "
              f"{row['amount']:.2f} '{row['description']}'")
    print("Nothing written: statement_import.py writes the lines.")


if __name__ == "__main__":
    main()

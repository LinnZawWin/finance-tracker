"""python scripts/wise_app_lines.py <out dir> <statement_<id>_<CCY>_<start>_<end>.xlsx> ...

Convert the Wise app's per-balance statement exports (one .xlsx per balance, sheet "All transactions", owner
2026-12-13) into lines files for statement_import.py: "Wise<year>.json" for the AUD balance (account "Wise") and
"Wise<CCY><year>.json" for each foreign balance (account "Wise <CCY>", in that currency). Same rules as wise_lines.py:
- Bank Reference = the Wise ID as the CSV export gives it ("CARD-" -> "CARD_TRANSACTION-", "BALANCE-" ->
  "BALANCE_TRANSACTION-", "CARD_ORDER_CHECKOUT-invoice-" -> "CARD_ORDER-"), so lines
  already imported from a CSV export are found by reference
- Amount is signed and includes the fee (Total Fees -> Fee Amount); Original Amount / Currency = Exchange To Amount /
  Exchange To for a card payment in another currency; on a foreign balance always (the balance's own amount if none)
- a payment split across balances (same ID in two files) is one line in each, with a "Split payment" note
- card transactions whose rows with the same ID in one balance net to 0 (a card check or a reversed charge) are
  skipped, like the CSV's refunded rows; a lone card credit is a merchant refund ("Refund from <merchant>")
- the running balance is kept on each line (it excludes Wise Interest returns, which never appear in exports)
- a foreign line's Notes give an AUD estimate: the rate of the last AUD card payment in that currency before it, or
  --rate CCY=<units per AUD> to set one (for example a refund that came back at the rate it was paid at)
Writes nothing to Dataverse.
"""
import collections, datetime, json, os, re, sys
import openpyxl

args = sys.argv[1:]
RATES = {}
while "--rate" in args:
    i = args.index("--rate")
    ccy, val = args[i + 1].split("=")
    RATES[ccy.upper()] = (float(val), "rate given with --rate")
    del args[i:i + 2]
OUT, FILES = args[0], args[1:]
KNOWN = (("agoda.com", "Agoda"), ("2c2p.com*thai airasia", "AirAsia"), ("airasia", "AirAsia"),
         ("omise*nightify", "Omise Nightify"), ("love bali", "Love Bali"), ("gojek", "Gojek"),
         ("gopay", "Gopay"))


def merchant_name(raw):
    """A short merchant name: known merchants by name, else without the card terminal's city and store code."""
    low = (raw or "").lower()
    for key, name in KNOWN:
        if key in low:
            return name
    words = re.sub(r"\s*\*\d+", "", raw or "").split()
    if len(words) > 1 and (words[-1].isupper() or words[-1] in ("Gianyar",) or words[-1].startswith("(")):
        words = words[:-1]
        if words and words[-1] in ("Badung",):
            words = words[:-1]
    return " ".join(words) or raw


rows = []
for path in FILES:
    m = re.search(r"statement_(\d+)_([A-Z]{3})_", os.path.basename(path))
    if not m:
        raise SystemExit(f"Not a Wise app statement: {path}")
    ws = openpyxl.load_workbook(path)["All transactions"]
    it = ws.iter_rows(values_only=True)
    head = next(it)
    for v in it:
        if any(c is not None for c in v):
            r = dict(zip(head, v))
            r["_balance_ccy"], r["_balance"], r["_file"] = m.group(2), m.group(1), os.path.basename(path)
            rows.append(r)
rows.sort(key=lambda r: r["Date Time"])
ref = lambda r: re.sub(r"^CARD_ORDER_CHECKOUT-invoice-", "CARD_ORDER-", re.sub(r"^BALANCE-", "BALANCE_TRANSACTION-",
                        re.sub(r"^CARD-", "CARD_TRANSACTION-", r["ID"])))
by_id = collections.defaultdict(list)
for r in rows:
    by_id[r["ID"]].append(r)

skip = set()
for rid, rs in by_id.items():
    for ccy in {r["_balance_ccy"] for r in rs}:
        part = [r for r in rs if r["_balance_ccy"] == ccy]
        if len(part) > 1 and rid.startswith("CARD-") and round(sum(r["Amount"] for r in part), 2) == 0:
            skip.update(id(r) for r in part)

merged, seen = [], {}  # a card payment adjusted later (tip, final amount) has more rows with its ID: one line, as in the CSV
for r in rows:
    k = (r["ID"], r["_balance"])
    if id(r) in skip:
        merged.append(r)
        continue
    if k not in seen:
        seen[k] = dict(r)
        merged.append(seen[k])
        continue
    m = seen[k]
    m["Amount"] = round(m["Amount"] + r["Amount"], 2)
    m["Total Fees"] = round((m["Total Fees"] or 0) + (r["Total Fees"] or 0), 2)
    if m.get("Exchange To Amount") is not None and r.get("Exchange To Amount") is not None:
        m["Exchange To Amount"] += r["Exchange To Amount"] * (1 if (r["Amount"] < 0) == (m["Amount"] < 0) else -1)
    m["Running Balance"] = r["Running Balance"]
    m["_merged"] = m.get("_merged", 1) + 1
rows_all, rows = rows, merged
last_rate = {}
out = collections.defaultdict(list)
skipped = []
for r in rows:
    ccy = r["_balance_ccy"]
    if id(r) in skip:
        skipped.append(f"{r['Date']:%Y-%m-%d} {ccy} {r['Amount']:.2f} {r['ID']} {r['Description'][:50]}")
        continue
    amt, fee = round(float(r["Amount"]), 2), round(float(r["Total Fees"] or 0), 2)
    if amt == 0:  # "Interest or Stocks turned on" and other zero rows
        skipped.append(f"{r['Date']:%Y-%m-%d} {ccy} 0.00 {r['ID']} {r['Description'][:50]}")
        continue
    line = {"date": f"{r['Date']:%Y-%m-%d}", "bank_reference": ref(r), "amount": amt, "fee": fee or None,
            "balance": round(float(r["Running Balance"]), 2), "notes": None}
    tgt_ccy, tgt_amt = r.get("Exchange To") or None, r.get("Exchange To Amount")
    if r["ID"].startswith("TRANSFER-") and amt > 0:
        payer = r.get("Payer Name") or "bank"
        line.update(description=f"Money added from {payer}", merchant=payer, bank_category="Money added")
        if r.get("Payment Reference"):
            line["notes"] = "Wise reference: " + r["Payment Reference"]
    elif r["ID"].startswith("CARD-"):
        name = merchant_name(r.get("Merchant"))
        if amt > 0:
            line.update(description=f"Refund from {name}", merchant=name, notes=f"Card refund into the {ccy} balance.")
        else:
            line.update(description=name, merchant=name)
        parts = [x for x in by_id[r["ID"]] if id(x) not in skip and x["_balance_ccy"] != ccy]
        if parts:
            line["notes"] = (f"Split payment from {len(parts) + 1} balances: " + ", ".join(
                f"{abs(x['Amount']):.2f} {x['_balance_ccy']}" for x in [r] + parts) + ".")
        if tgt_ccy and tgt_ccy != ccy and tgt_amt:
            line["original_amount"], line["original_currency"] = round(-abs(tgt_amt) if amt < 0 else abs(tgt_amt), 2), tgt_ccy
            if ccy == "AUD" and r.get("Exchange Rate"):
                last_rate[tgt_ccy] = (float(r["Exchange Rate"]), f"Wise rate of the AUD card payment on {line['date']}")
    elif r["ID"].startswith("BALANCE-") and r["Description"].startswith("Moved "):
        skipped.append(f"{r['Date']:%Y-%m-%d} {ccy} {amt:.2f} {r['ID']} move to or from a jar")
        continue
    else:  # a conversion ("BALANCE-") or anything else: check the first one by hand
        line.update(description=r["Description"][:200], merchant=r.get("Payer Name") or r.get("Payee Name") or "Wise")
        line["notes"] = f"Wise transaction type {r.get('Transaction Type')} {r.get('Transaction Details Type')}."
    if ccy != "AUD":
        line.setdefault("original_amount", amt)
        line.setdefault("original_currency", ccy)
        rate, why = RATES.get(ccy) or last_rate.get(ccy) or (None, "no AUD rate in these files")
        est = f"About {abs(amt) / rate:.2f} AUD at {rate:.6f} {ccy}/AUD ({why})." if rate else f"No AUD estimate: {why}."
        line["notes"] = " ".join(x for x in (line["notes"], est) if x)
    out[(ccy, line["date"][:4])].append(line)

problems = []
for (ccy, year), lines in sorted(out.items()):
    path = os.path.join(OUT, f"Wise{'' if ccy == 'AUD' else ccy}{year}.json")
    json.dump(lines, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{ccy} {year}: {len(lines):3} lines -> {os.path.basename(path)}  net {sum(l['amount'] for l in lines):.2f}")
for bal in sorted({r["_balance"] for r in rows_all}):  # balance check: each row's running balance follows the last
    rs = [r for r in rows_all if r["_balance"] == bal]
    ccy = rs[0]["_balance_ccy"]
    for a, b in zip(rs, rs[1:]):
        if round(a["Running Balance"] + b["Amount"] - b["Running Balance"], 2) != 0:
            problems.append(f"{ccy} balance jumps at {b['ID']} {b['Date']:%Y-%m-%d}")
print("skipped (net 0 card checks or reversals):", len(skipped))
for s in skipped:
    print("   ", s)
print("PROBLEMS:", problems or "none")

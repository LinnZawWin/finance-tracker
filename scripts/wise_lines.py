"""python scripts/wise_lines.py "<Wise csv>" <out lines json> [--rates "<other Wise csv>" ...]

Convert the Wise CSV export into statement lines (AUD), following the owner's rules:
- skip REFUNDED rows and currency conversions (NEUTRAL)
- AUD-funded rows: Amount = AUD incl. fee, Original = target amount/currency
- foreign-balance rows: AUD = foreign / rate of the last AUD->currency conversion before the row
  (effective rate incl. fee); fallback: nearest AUD-funded card payment in that currency
- foreign-balance rows paid in AUD (target AUD): AUD = the row's own amount, (source + fee) x target / source
- split payments (same ID, two balances) become one line
- refunds a merchant paid back into a balance (CARD_TRANSACTION, Direction IN, Status REFUNDED) are money in and are
  imported; other REFUNDED rows and CANCELLED rows are skipped
- a transfer paid straight from a bank has no "money added" row in the export: the balance replay over all the
  exports finds it (it takes the balance below zero and no money comes in within 2 days) and a pay-in line
  "<ID>-PAYIN" for the same AUD amount is added, so the lines add up to the Wise balance
- --rates: other years' exports, used for a rate only when this file has none for that currency, and for the
  balance replay (pass every other year's export)
"""
import csv, json, sys, collections
from datetime import date, datetime, timedelta

args = sys.argv[1:]
EXTRA = args[args.index("--rates") + 1:] if "--rates" in args else []
SRC, OUT = args[0], args[1]
read = lambda p: sorted(csv.DictReader(open(p, encoding="utf-8-sig")), key=lambda r: r["Created on"])
R = read(SRC)
f = lambda x: float(x) if x not in ("", None) else 0.0


def rate_tables(rows):
    """rates: foreign units per 1 AUD, effective (fee included)"""
    conv = collections.defaultdict(list)   # ccy -> [(datetime, rate, desc)]
    card = collections.defaultdict(list)
    for r in rows:
        if (r["Status"] == "COMPLETED" and r["Direction"] == "OUT" and r["Target currency"] == "AUD"
                and r["Source currency"] != "AUD" and f(r["Target amount (after fees)"])):
            # a payment in AUD from a foreign balance gives that currency's rate too
            rate = (f(r["Source amount (after fees)"]) + f(r["Source fee amount"])) / f(r["Target amount (after fees)"])
            card[r["Source currency"]].append((r["Created on"], rate, f"{r['Created on'][:10]} {r['ID']}"))
            continue
        if r["Status"] != "COMPLETED" or r["Source currency"] != "AUD" or r["Target currency"] == "AUD":
            continue
        aud = f(r["Source amount (after fees)"]) + f(r["Source fee amount"])
        rate = f(r["Target amount (after fees)"]) / aud if aud else None
        if not rate:
            continue
        tgt = conv if r["Direction"] in ("NEUTRAL", "IN") else card
        tgt[r["Target currency"]].append((r["Created on"], rate, f"{r['Created on'][:10]} {r['ID']}"))
    return conv, card


conv, card = rate_tables(R)
ALL = sorted(R + [r for p in EXTRA for r in read(p)], key=lambda r: r["Created on"])
conv_all, card_all = rate_tables(ALL)


def rate_for(ccy, when, wide=False):
    r1, why = rate_in(ccy, when, conv, card, R)
    if r1 is None and EXTRA and not wide:
        r1, why = rate_in(ccy, when, conv_all, card_all, ALL)
        if r1 is not None:
            why += " (from another year's export)"
    return r1, why


def rate_in(ccy, when, conv, card, R):
    before = [c for c in conv[ccy] if c[0] <= when]
    if before:
        return before[-1][1], f"last AUD->{ccy} conversion on {before[-1][2][:10]}"
    if conv[ccy]:
        c = conv[ccy][0]
        return c[1], f"first AUD->{ccy} conversion on {c[2][:10]} (none before this row)"
    if card[ccy]:
        c = min(card[ccy], key=lambda c: abs(date.fromisoformat(c[0][:10]) - date.fromisoformat(when[:10])))
        return c[1], f"no AUD->{ccy} conversion in file; rate of card payment between AUD and {ccy} on {c[2][:10]}"
    for r in R:  # cross rate: a ccy->X conversion chained with X's AUD rate
        if r["Direction"] == "NEUTRAL" and r["Source currency"] == ccy and r["Target currency"] != ccy:
            x = r["Target currency"]
            xr, xwhy = rate_in(x, r["Created on"], conv, card, R)
            if xr:
                per_x = (f(r["Source amount (after fees)"]) + f(r["Source fee amount"])) / f(r["Target amount (after fees)"])
                return xr * per_x, (f"no AUD->{ccy} rate in file; cross rate from {ccy}->{x} conversion on "
                                    f"{r['Created on'][:10]} and {xwhy}")
    return None, f"no AUD->{ccy} rate in file"


def card_refund(r):
    return r["Status"] == "REFUNDED" and r["Direction"] == "IN" and r["ID"].startswith("CARD_TRANSACTION")


def bank_funded(rows, until="9999", window=timedelta(days=2)):
    """IDs of transfers paid straight from a bank: replay every balance; a TRANSFER out that takes its balance
    below zero, and is not covered by money coming in within the window, did not come from the balance."""
    bal, pending, found = collections.defaultdict(float), [], set()

    def settle(now):
        for p in [p for p in pending if now - p[0] > window]:
            pending.remove(p)
            if bal[p[1]] < -0.01:
                bal[p[1]] += p[2]
                found.add(p[3])
    for r in sorted(rows, key=lambda r: (r["Created on"], r["Direction"] != "IN")):
        if r["Created on"] > until:
            break
        if not (r["Status"] == "COMPLETED" or card_refund(r)):
            continue
        now = datetime.fromisoformat(r["Created on"])
        settle(now)
        if r["Direction"] in ("OUT", "NEUTRAL"):
            c = r["Source currency"]
            bal[c] -= f(r["Source amount (after fees)"]) + f(r["Source fee amount"])
            if r["Direction"] == "OUT" and r["ID"].startswith("TRANSFER") and bal[c] < -0.01:
                pending.append((now, c, f(r["Source amount (after fees)"]) + f(r["Source fee amount"]), r["ID"]))
        if r["Direction"] in ("IN", "NEUTRAL"):
            bal[r["Target currency"]] += f(r["Target amount (after fees)"])
        pending[:] = [p for p in pending if bal[p[1]] < -0.01]
    settle(datetime(9999, 1, 1))
    return found, {k: round(v, 2) for k, v in bal.items() if abs(v) > 0.004}


BANK_FUNDED, END_BAL = bank_funded(ALL)


def value_at(until):
    """The Wise balance in AUD at a time: AUD plus each foreign balance at its last rate (as the lines use)."""
    _, bal = bank_funded(ALL, until)
    total, parts = 0.0, []
    for c, v in sorted(bal.items()):
        if c == "AUD":
            total += v
            parts.append(f"{v:.2f} AUD")
            continue
        rate, _ = rate_in(c, until, conv_all, card_all, ALL)
        total += v / rate if rate else 0
        parts.append(f"{v:.2f} {c} at {rate:.6f}" if rate else f"{v:.2f} {c} (no rate)")
    return round(total, 2), ", ".join(parts) or "0"
groups = collections.OrderedDict()
skipped = collections.Counter()
for r in R:
    if r["Status"] == "CANCELLED":
        skipped["cancelled"] += 1
        continue
    if r["Status"] == "REFUNDED" and not card_refund(r):
        skipped["refunded"] += 1
        continue
    if r["Direction"] == "NEUTRAL":
        skipped["conversion"] += 1
        continue
    groups.setdefault(r["ID"], []).append(r)

lines, problems = [], []
for rid, rows in groups.items():
    first = rows[0]
    sign = 1 if first["Direction"] == "IN" else -1
    aud = fee = 0.0
    tgt_ccy = first["Target currency"]
    tgt_amt = 0.0
    notes, est, rates = [], False, []
    for r in rows:
        src_ccy, src = r["Source currency"], f(r["Source amount (after fees)"])
        sfee = f(r["Source fee amount"])
        tgt_amt += f(r["Target amount (after fees)"]) if r["Target currency"] == tgt_ccy else 0
        if r["Target currency"] != tgt_ccy:
            problems.append(f"{rid}: mixed target currencies")
        if src_ccy != "AUD" and r["Target currency"] == "AUD" and src:
            a = round((src + sfee) * f(r["Target amount (after fees)"]) / src, 2)
            aud += a
            fee += round(sfee * a / (src + sfee), 2)
            notes.append(f"Paid from {src_ccy} balance: {src + sfee:.2f} {src_ccy} for "
                         f"{f(r['Target amount (after fees)']):.2f} AUD (AUD from this payment's own rate).")
        elif src_ccy == "AUD":
            aud += src + sfee
            fee += sfee
            if tgt_ccy != "AUD":
                rates.append(f(r["Exchange rate"]))
        else:
            rate, why = rate_for(src_ccy, r["Created on"])
            if rate is None:
                problems.append(f"{rid}: {why}")
                continue
            a = round((src + sfee) / rate, 2)
            aud += a
            est = True
            fee += round(sfee / rate, 2)
            rates.append(round(rate, 6))
            notes.append(f"Paid from {src_ccy} balance: {src + sfee:.2f} {src_ccy}. AUD estimated at "
                         f"{rate:.6f} {src_ccy}/AUD ({why}).")
    if len(rows) > 1:
        notes.append(f"Split payment from {len(rows)} balances: " +
                     ", ".join(f"{f(r['Source amount (after fees)']):.2f} {r['Source currency']}" for r in rows) + ".")
    if card_refund(first):
        notes.append("Card refund into the " + first["Target currency"] + " balance.")
    line = {"date": first["Created on"][:10], "amount": round(sign * aud, 2),
            "description": (first["Target name"] if sign < 0 else
                            ("Refund from " if card_refund(first) else "Money added from ") + first["Source name"]),
            "merchant": first["Target name"] if sign < 0 else first["Source name"],
            "bank_reference": rid, "bank_category": first["Category"], "fee": round(fee, 2) or None,
            "posted_date": first["Finished on"][:10]}
    if tgt_ccy != "AUD":
        line["original_amount"] = round(sign * tgt_amt, 2)
        line["original_currency"] = tgt_ccy
        line["exchange_rate"] = round(aud and tgt_amt / aud, 6)
    if first["Note"]:
        notes.append("Wise note: " + first["Note"])
    line["notes"] = " ".join(notes) or None
    line["estimated"] = est
    lines.append(line)
    if rid in BANK_FUNDED:
        src = sum(f(r["Source amount (after fees)"]) + f(r["Source fee amount"]) for r in rows)
        pay = {"date": line["date"], "amount": -line["amount"],
               "description": "Money added from bank for transfer to " + first["Target name"],
               "merchant": first["Source name"], "bank_reference": rid + "-PAYIN", "bank_category": "General",
               "fee": None, "posted_date": line["date"], "estimated": est,
               "notes": (f"Paid straight from a bank account: the export has no money-added row for {rid}; "
                         f"added so the lines add up to the Wise balance. Paid in {src:.2f} {first['Source currency']}.")}
        if first["Source currency"] != "AUD":
            pay["original_amount"] = round(src, 2)
            pay["original_currency"] = first["Source currency"]
            pay["exchange_rate"] = round(src / pay["amount"], 6)
        lines.append(pay)

# Exchange difference: foreign spends are valued at estimated rates, so the AUD of a foreign balance's lines does not
# net to the AUD converted into it. One line a year closes the gap: the year ends at the real Wise balance.
year = R[0]["Created on"][:4]
last = max(r["Created on"] for r in R)
end = f"{year}-12-31 23:59:59" if any(r["Created on"][:4] > year for r in ALL) else last
v_end, why_end = value_at(end)
v_start, _ = value_at(f"{int(year) - 1}-12-31 23:59:59")
fx = round(v_end - v_start - sum(l["amount"] for l in lines), 2)
if fx: lines.append({"date": end[:10], "amount": fx, "description": "Exchange difference on foreign balances",
              "merchant": "Wise", "bank_reference": f"FX-{year}", "bank_category": "General", "fee": None,
              "posted_date": end[:10], "estimated": True, "recalculated": True,
              "notes": (f"Balance on {end[:10]}: {why_end} = {v_end:.2f} AUD; start of year {v_start:.2f} AUD. This "
                        "line makes the year's lines add up to that, since spends from foreign balances are valued "
                        "at estimated rates. Recalculated by each import of this year's export.")})
print(f"exchange difference FX-{year}: {fx:.2f} (balance {v_start:.2f} -> {v_end:.2f})")

json.dump(lines, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"rows {len(R)}, skipped {dict(skipped)}, lines {len(lines)} ({sum(l['estimated'] for l in lines)} estimated), "
      f"split merged {sum(1 for v in groups.values() if len(v) > 1)}")
print("range", lines[0]["date"], "..", lines[-1]["date"], " net AUD", round(sum(l["amount"] for l in lines), 2))
print("money in", round(sum(l["amount"] for l in lines if l["amount"] > 0), 2),
      " out", round(sum(l["amount"] for l in lines if l["amount"] < 0), 2))
for l in lines:
    if l["estimated"]:
        print("  EST", l["date"], f"{l['amount']:>9.2f}", l["description"][:28], "|", l["notes"][:150])
print("bank-funded transfers in this file:", sum(1 for l in lines if l["bank_reference"].endswith("-PAYIN")),
      " balances after all exports:", END_BAL)
print("PROBLEMS:", problems or "none")

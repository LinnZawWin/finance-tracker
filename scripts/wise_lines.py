"""python scripts/wise_lines.py "<Wise csv>" <out dir>/Wise<year>.json [--rates "<other Wise csv>" ...]

Convert the Wise CSV export into statement lines, one file per balance currency (owner, 2026-12-10): AUD lines go to
the given file (account "Wise"), each foreign balance's to "Wise<CCY><year>.json" (account "Wise <CCY>", in that
currency, like ANZ NZ Go):
- a payment: one line in the balance it came from, Amount = source amount + fee (negative), Original = the target
  amount and currency (on a foreign balance always, so reconcile.py matches it to an FT on its foreign amount)
- a payment split across balances (the CSV repeats its ID): one line in each balance
- money in (received, money added, card refunds): a line in the target balance
- a conversion (NEUTRAL) between two balances: "Converted to X" out of one and "Converted from Y" into the other,
  same Bank Reference, paired as a transfer by wise_pairs.py; a move within one currency is skipped
- a foreign line's Notes give an AUD estimate at the Wise rate (last AUD conversion before it, etc.) for its FT
- refunds a merchant paid back into a balance (CARD_TRANSACTION, Direction IN, Status REFUNDED) are money in and are
  imported; other REFUNDED rows and CANCELLED rows are skipped
- a transfer paid straight from a bank has no "money added" row in the export: the balance replay over all the
  exports finds it (it takes the balance below zero and no money comes in within 2 days) and a pay-in line
  "<ID>-PAYIN" in the same balance is added, so the lines add up to each balance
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


groups = collections.OrderedDict()
skipped = collections.Counter()
for r in R:
    if r["Status"] == "CANCELLED":
        skipped["cancelled"] += 1
        continue
    if r["Status"] == "REFUNDED" and not card_refund(r):
        skipped["refunded"] += 1
        continue
    if r["Direction"] == "NEUTRAL" and r["Source currency"] == r["Target currency"]:
        skipped["move within a balance"] += 1
        continue
    groups.setdefault(r["ID"], []).append(r)

out = collections.defaultdict(list)   # balance currency -> lines
problems = []


def aud_note(ccy, amount, when):
    """An estimate of a foreign line in AUD, for entering its Finance Transaction (Wise rate, not the platform's)."""
    rate, why = rate_for(ccy, when)
    if rate is None:
        return f"No AUD estimate: {why}."
    return f"About {abs(amount) / rate:.2f} AUD at {rate:.6f} {ccy}/AUD ({why})."


def add(ccy, line, when):
    if ccy != "AUD":
        line.setdefault("original_amount", line["amount"])
        line.setdefault("original_currency", ccy)
        line["notes"] = " ".join(x for x in (line.get("notes"), aud_note(ccy, line["amount"], when)) if x)
    line["notes"] = line.get("notes") or None
    out[ccy].append(line)


for rid, rows in groups.items():
    first = rows[0]
    when, day, posted = first["Created on"], first["Created on"][:10], first["Finished on"][:10]
    base = {"date": day, "bank_reference": rid, "bank_category": first["Category"], "posted_date": posted}
    if first["Direction"] == "NEUTRAL":   # a conversion: out of one balance, into another (a transfer pair)
        src_ccy, tgt_ccy = first["Source currency"], first["Target currency"]
        src = f(first["Source amount (after fees)"]) + f(first["Source fee amount"])
        tgt = f(first["Target amount (after fees)"])
        add(src_ccy, dict(base, amount=-round(src, 2), description=f"Converted to {tgt_ccy}", merchant="Wise",
                          fee=f(first["Source fee amount"]) or None, original_amount=-round(tgt, 2),
                          original_currency=tgt_ccy, transfer_to=tgt_ccy, bank_category="Conversion"), when)
        add(tgt_ccy, dict(base, amount=round(tgt, 2), description=f"Converted from {src_ccy}", merchant="Wise",
                          fee=None, original_amount=round(src, 2), original_currency=src_ccy,
                          bank_category="Conversion"), when)
        continue
    if first["Direction"] == "IN":   # money added, received, or a card refund: into the target balance
        ccy = first["Target currency"]
        amt = sum(f(r["Target amount (after fees)"]) for r in rows)
        notes = [f"Card refund into the {ccy} balance."] if card_refund(first) else []
        if first["Note"]:
            notes.append("Wise note: " + first["Note"])
        line = dict(base, amount=round(amt, 2), merchant=first["Source name"], fee=None, notes=" ".join(notes),
                    description=("Refund from " if card_refund(first) else "Money added from ") + first["Source name"])
        if first["Source currency"] != ccy:   # money sent in another currency (AUD from a bank): what left it, fee included
            line["original_amount"] = round(sum(f(r["Source amount (after fees)"]) + f(r["Source fee amount"])
                                                for r in rows), 2)
            line["original_currency"] = first["Source currency"]
        add(ccy, line, when)
        continue
    parts = collections.OrderedDict()   # a payment split across balances: one line in each
    for r in rows:
        parts.setdefault(r["Source currency"], []).append(r)
    for ccy, rs in parts.items():
        src = sum(f(r["Source amount (after fees)"]) + f(r["Source fee amount"]) for r in rs)
        fee = sum(f(r["Source fee amount"]) for r in rs)
        tgt = sum(f(r["Target amount (after fees)"]) for r in rs)
        tgt_ccy = rs[0]["Target currency"]
        notes = []
        if len(parts) > 1:
            notes.append(f"Split payment from {len(parts)} balances: " + ", ".join(
                f"{sum(f(r['Source amount (after fees)']) + f(r['Source fee amount']) for r in v):.2f} {c}"
                for c, v in parts.items()) + ".")
        if first["Note"]:
            notes.append("Wise note: " + first["Note"])
        line = dict(base, amount=-round(src, 2), description=first["Target name"], merchant=first["Target name"],
                    fee=round(fee, 2) or None, notes=" ".join(notes))
        if tgt_ccy != ccy:
            line["original_amount"], line["original_currency"] = -round(tgt, 2), tgt_ccy
        add(ccy, line, when)
        if rid in BANK_FUNDED:   # paid straight from a bank: the money came in for this transfer only
            add(ccy, dict(base, amount=round(src, 2), bank_reference=rid + "-PAYIN", bank_category="General",
                          description="Money added from bank for transfer to " + first["Target name"],
                          merchant=first["Source name"], fee=None,
                          notes=f"Paid straight from a bank account: the export has no money-added row for {rid}."),
                when)

year = R[0]["Created on"][:4]
for ccy, lines in sorted(out.items()):
    path = OUT if ccy == "AUD" else OUT.replace("Wise", "Wise" + ccy, 1)
    json.dump(lines, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{ccy}: {len(lines):4} lines -> {path.rsplit('/', 1)[-1]}  net {sum(l['amount'] for l in lines):.2f} {ccy}")
print(f"rows {len(R)}, skipped {dict(skipped)}, split across balances "
      f"{sum(1 for v in groups.values() if len({r['Source currency'] for r in v}) > 1)}")
print("bank-funded transfers in this file:", sum(1 for v in out.values() for l in v if l["bank_reference"].endswith("-PAYIN")),
      " balances after all exports:", END_BAL)
print("PROBLEMS:", problems or "none")

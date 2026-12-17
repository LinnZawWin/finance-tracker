"""python scripts/wise_mcp_lines.py <out dir> <activities.json> ... [--after <Wise ID or ISO time>]

Turn the Wise connector's activity list (the JSON that the claude.ai Wise MCP tool wise_list_activities returns, saved
to a file, one file per page) into a lines file for statement_import.py: <out>/mcp_wise.json plus a _statements.json
entry that types them into "Wise <year>" as Screenshot lines (Source Screenshot), like the hand-typed Interest lines.
The next Wise app statement finalises each one by its Wise ID (running balance, the app's date and description, Source
CSV; statement_compare rule 0). See "Wise connector" in docs/statement-import.md.

- Only the AUD balance: the connector does not say which balance paid, so the script stops on anything that may have
  touched a foreign balance (a refund in another currency, a conversion, an outgoing transfer) for a check by hand.
- Card payments and cash withdrawals: Amount = -(the AUD amount, fee included), Original Amount / Currency = the
  merchant amount; description = the merchant as Wise shows it. "Pending" and "Pre-authorised" are typed with
  "pending": true (Is Pending), so the posted line updates them.
- Money added (incoming TRANSFER in AUD): "Money added from <sender>", Bank Category "Money added".
- Skipped: CANCELLED (declined, cancelled), card checks, zero amounts, and everything at or before --after.
- Dates are Sydney dates (the app's); a time ahead of now (seen on a cash withdrawal) is dated today.
Writes nothing to Dataverse.
"""
import datetime as dt
import json
import os
import re
import sys
from zoneinfo import ZoneInfo

SYD = ZoneInfo("Australia/Sydney")
NOTE = "From the Wise connector (activity list, {today}); the next Wise app statement finalises it."
args = sys.argv[1:]
after = None
if "--after" in args:
    i = args.index("--after")
    after = args[i + 1]
    del args[i:i + 2]
OUT, FILES = args[0], args[1:]


def amount(text):
    """'<positive>+ 1,000 AUD</positive>' -> (1000.0, 'AUD', True)."""
    if not text:
        return None, None, False
    pos = "<positive>" in text
    m = re.search(r"([\d,]+(?:\.\d+)?)\s+([A-Z]{3})\b", re.sub(r"<[^>]+>", "", text))
    return (float(m.group(1).replace(",", "")), m.group(2), pos) if m else (None, None, pos)


acts = []
for f in FILES:
    acts += json.load(open(f, encoding="utf-8"))["activities"]
acts.sort(key=lambda a: a["visibleOn"])
if after and not re.match(r"\d{4}-", after):  # a Wise ID: start after that activity
    cut = next((a["visibleOn"] for a in acts if a["resource"]["id"] == after.split("-")[-1]), None)
    if not cut:
        raise SystemExit(f"--after {after}: not in these activities")
    after = cut
now = dt.datetime.now(dt.timezone.utc)
today = now.astimezone(SYD).date().isoformat()
lines, skipped, problems = [], [], []
for a in acts:
    if after and a["visibleOn"] <= after:
        continue
    kind, res, desc = a["type"], a["resource"], (a.get("description") or "")
    name = re.sub(r"<[^>]+>", "", a.get("title") or "").strip()
    p_amt, p_ccy, p_pos = amount(a.get("primaryAmount"))
    s_amt, s_ccy, _ = amount(a.get("secondaryAmount"))
    tag = f"{a['visibleOn'][:16]} {kind} {name} {a.get('primaryAmount')}"
    if a["status"] == "CANCELLED" or kind == "CARD_CHECK" or not p_amt:
        skipped.append(f"{tag} ({a['status'].lower()} {desc.lower()})".strip())
        continue
    t = dt.datetime.fromisoformat(a["visibleOn"].replace("Z", "+00:00"))
    day = min(t, now).astimezone(SYD).date().isoformat()
    ref = f"{res['type']}-{res['id']}"
    line = {"date": day, "bank_reference": ref, "notes": NOTE.format(today=today)}
    if kind in ("CARD_PAYMENT", "CASH_WITHDRAWAL") and not p_pos:
        aud = p_amt if p_ccy == "AUD" else s_amt if s_ccy == "AUD" else None
        if aud is None:
            problems.append(f"{tag}: no AUD amount")
            continue
        label = f"Cash withdrawal {name}" if kind == "CASH_WITHDRAWAL" else name
        line.update(amount=-aud, description=label, merchant=name)
        if p_ccy != "AUD":
            line.update(original_amount=-p_amt, original_currency=p_ccy)
        if desc in ("Pending", "Pre-authorised"):
            line["pending"] = True
            line["notes"] = "Pending in Wise (held, not settled). " + line["notes"]
    elif kind == "CARD_PAYMENT" and p_pos and p_ccy == "AUD":
        line.update(amount=p_amt, description=f"Refund from {name}", merchant=name,
                    notes="Card refund into the AUD balance. " + line["notes"])
    elif kind == "TRANSFER" and p_pos and p_ccy == "AUD":
        line.update(amount=p_amt, description=f"Money added from {name}", merchant=name, bank_category="Money added")
    else:
        problems.append(f"{tag}: not handled (may touch a foreign balance), enter it by hand")
        continue
    lines.append(line)
os.makedirs(OUT, exist_ok=True)
json.dump(lines, open(os.path.join(OUT, "mcp_wise.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
years = sorted({l["date"][:4] for l in lines})
if len(years) > 1:
    problems.append(f"lines span {years}: split them per year by hand")
json.dump([{"file": "mcp_wise", "account": "Wise", "kind": "Screenshot", "start": f"{years[0]}-01-01" if years else None,
            "end": f"{years[0]}-12-31" if years else None, "opening": None, "closing": None,
            "wise_year": years[0] if years else None}], open(os.path.join(OUT, "_statements.json"), "w"), indent=1)
settled = round(sum(l["amount"] for l in lines if not l.get("pending")), 2)
held = round(sum(l["amount"] for l in lines if l.get("pending")), 2)
print(f"{len(lines)} lines -> mcp_wise.json: settled net {settled:.2f}, pending {held:.2f} "
      f"({sum(1 for l in lines if l.get('pending'))} lines)")
print(f"skipped: {len(skipped)}")
for s in skipped:
    print("   ", s)
print("PROBLEMS:", problems or "none")

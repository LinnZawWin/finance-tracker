"""Create the Bank Statements and their lines from the files written by statement_parse.py and wise_lines.py.

    python scripts/statement_import.py <lines folder>            # dry run: summary per statement
    python scripts/statement_import.py <lines folder> --apply    # write the lines
    add --reconcile to run reconcile.py --apply afterwards (normally reconcile once, at the end of the session)
    add --include-possible to also create the lines flagged as possible duplicates (after checking them)

Each statement is compared with the lines already in Dataverse (statement_compare.compare), so a re-run or
a newer Wise export creates only the shortfall. A statement is matched by name and Bank Account.
A statement whose kind is "Screenshot" (lines typed from the app, written by hand into _statements.json)
gets Source Type and line Source Screenshot; mark it interim so the PDF statement replaces it.
AustralianSuper (super_lines.py), payslips (payslip_lines.py) and contract invoices (contract_lines.py, kind "Sheet":
statement Source Type Other, line Source Generated) write their own _statements.json entries.
Wise: every "Wise*.json" in the folder goes to the Bank Statement "Wise <year>" (1 Jan to 31 Dec).
Mid-cycle exports (statement_parse.py marks them interim) create a placeholder Bank Statement whose Notes start
with "Interim". The next export or the final statement whose period overlaps it updates that same record:
name, period, balances, source type and notes. Its lines stay and only the missing ones are added.
"""
import glob
import sys, json, os, re, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dv
import statement_compare as sc

LINES, APPLY, POSSIBLE = sys.argv[1], "--apply" in sys.argv, "--include-possible" in sys.argv
ACCOUNTS = {"x3029": "ANZ Plus Everyday", "x5149": "ANZ Plus Flex Saver", "x3037": "ANZ Plus Growth Saver",
            "AMEX": "AMEX Credit Card", "Kogan": "Kogan Money Black Card", "Wise": "Wise",
            "NZGo": "ANZ NZ Go", "Super": "AustralianSuper", "DeltaInsights": "Delta Insights",
            "Paxus": "Paxus", "HSBC": "HSBC Everyday Global",
            "Platinum": "ANZ Platinum Credit Card", "AccessPersonal": "ANZ Access Advantage Personal",
            "Orange": "ING Orange Everyday", "Maximiser": "ING Savings Maximiser", "Booster": "ING Savings Booster"}
CURRENCY = {"NZGo": "NZD"}  # statement and line currency when not AUD
SRC = {"PDF": 2, "CSV": 1, "Screenshot": 0, "Sheet": 3}  # statement Source Type; Sheet = Other
INTERIM = ("Interim: placeholder from a mid-cycle export ({file}), covering {start} to {end}. Updated when the "
           "next export or the statement arrives; balances are those of the export.")
sp = os.path.join(LINES, "_statements.json")
stmts = json.load(open(sp)) if os.path.exists(sp) else []
WISE_CCY = ("NZD", "SGD", "THB", "USD", "CAD", "CNY", "EUR", "JPY", "GBP", "IDR")  # a Wise balance = account "Wise <CCY>"
for c in WISE_CCY:
    ACCOUNTS["Wise" + c], CURRENCY["Wise" + c] = "Wise " + c, c
for w in sorted(glob.glob(os.path.join(LINES, "Wise*.json"))):
    m = re.fullmatch(r"Wise([A-Z]{3})?(\d{4})\.json", os.path.basename(w))
    if not m:
        raise SystemExit(f"Unexpected Wise lines file: {w}")
    ccy, year = m.group(1), m.group(2)
    stmts.append(dict(file=os.path.basename(w)[:-5], account="Wise" + (ccy or ""), kind="CSV",
                      start=f"{year}-01-01", end=f"{year}-12-31", opening=None, closing=None,
                      wise_year=f"{ccy} {year}" if ccy else year))
acc_id = {a["lzw_name"]: a["lzw_bankaccountid"] for a in dv.get_all("lzw_bankaccounts?$select=lzw_name")}
tot = {"new": 0, "existing": 0, "update": 0, "possible": 0}
written = []
for s in stmts:
    acc = ACCOUNTS[s["account"]]
    aid = acc_id[acc]
    cur = sc.currency_id(CURRENCY.get(s["account"], "AUD"))
    lines = json.load(open(os.path.join(LINES, s["file"] + ".json"), encoding="utf-8"))
    for l in lines:
        if s["account"] == "AMEX":
            l.pop("bank_category", None)
    name = f"Wise {s['wise_year']}" if s.get("wise_year") else os.path.splitext(s["file"])[0]
    dates = sorted(l["date"] for l in lines)
    existing = sc.load_existing(aid, min(dates[0], s["start"]), max(dates[-1], s["end"])) if lines else []
    res = sc.compare(lines, existing, s["kind"] == "PDF", s["kind"] == "CSV")
    for k in tot:
        tot[k] += len(res[k])
    print(f"{acc:24} {name[:52]:52} in={len(lines):3} new={len(res['new']):3} existing={len(res['existing']):3} "
          f"update={len(res['update'])} possible={len(res['possible'])}")
    for line, row in res["possible"]:
        print(f"    CHECK {line['date']} {line['amount']:.2f} {line['description']} vs {row['amount']} {row['description']}")
    for line, row in res["update"]:
        if row.get("pending"):
            print(f"    POSTS {row['date']} {row['amount']:.2f} {row['description']} -> {line['date']} {line['amount']:.2f}")
    if POSSIBLE:
        res["new"] += [line for line, _ in res["possible"]]
    found = dv.get(f"lzw_bankstatements?$select=lzw_bankstatementid&$filter=lzw_name eq '{name.replace(chr(39), chr(39) * 2)}'"
                   f" and _lzw_bankaccount_value eq {aid}")["value"]
    placeholder = False
    if not found:  # an interim placeholder for an overlapping period becomes this statement
        found = dv.get(f"lzw_bankstatements?$select=lzw_bankstatementid,lzw_name&$filter=_lzw_bankaccount_value eq {aid}"
                       f" and startswith(lzw_notes,'Interim') and lzw_periodstart le {s['end']} and lzw_periodend ge {s['start']}")["value"]
        if len(found) > 1:
            print(f"    SKIPPED: {len(found)} interim placeholders overlap this period: {[x['lzw_name'] for x in found]}")
            continue
        placeholder = bool(found)
        if found:
            print(f"    updates the placeholder \"{found[0]['lzw_name']}\"")
    if not APPLY or not (res["new"] or res["update"] or placeholder or not found):  # a statement without lines too
        continue
    body = {"lzw_name": name, "lzw_periodstart": s["start"], "lzw_periodend": s["end"],
            "lzw_sourcetype": sc.O + SRC[s["kind"]], "lzw_BankAccount@odata.bind": f"/lzw_bankaccounts({aid})",
            "lzw_importedon": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "transactioncurrencyid@odata.bind": f"/transactioncurrencies({cur})"}
    if s["opening"] is not None:
        body["lzw_openingbalance"], body["lzw_closingbalance"] = s["opening"], s["closing"]
    body["lzw_notes"] = INTERIM.format(file=s["file"], start=s["start"], end=s["end"]) if s.get("interim") else None
    if s["account"] == "Super" and not s.get("interim"):
        body["lzw_notes"] = ("AustralianSuper transaction export (CSV) for the financial year. The CSV has no balances: "
                             "opening = the previous closing, closing = opening + the lines (super_lines.py).")
    if s["account"] == "DeltaInsights":
        body["lzw_notes"] = ("Payslip (payslip_lines.py). The employer account is a clearing account: earnings and "
                             "employer super in, tax, super paid and net pay out, so every payslip nets to 0.")
    if s.get("notes"):  # contract_lines.py writes its own
        body["lzw_notes"] = s["notes"]
    if s.get("wise_year"):
        body["lzw_notes"] = ("Wise transaction export (CSV), one balance (currency) of the year, in that currency. "
                             "Refunded rows (except card refunds) and cancelled rows are not imported; conversions "
                             "between balances are transfer pairs; transfers paid straight from a bank have a "
                             "-PAYIN line. Period set to the full year; the current year is topped up from each "
                             "newer export.")
    if found:
        sid = found[0]["lzw_bankstatementid"]
        if placeholder or s.get("interim"):
            dv.patch(f"lzw_bankstatements({sid})", body)
    else:
        _, h = dv.call("POST", "lzw_bankstatements", body)
        sid = h.get("OData-EntityId", h.get("odata-entityid")).rsplit("(", 1)[1].rstrip(")")
    src = "Generated" if s["kind"] == "Sheet" else s["kind"] if s["kind"] in SRC else "CSV"
    for line, row in res["update"]:
        upd = {"lzw_name": line["description"][:500], "lzw_source": sc.O + sc.SOURCES.index(src),
               "lzw_transactiondate": line["date"], "lzw_ispending": bool(line.get("pending")),
               "lzw_duplicatekey": sc.duplicate_key(line),
               "lzw_BankStatement@odata.bind": f"/lzw_bankstatements({sid})"}
        if sc.cents(line["amount"]) != sc.cents(row["amount"]):  # a pending amount that changed when it posted
            upd["lzw_amount"] = line["amount"]
        if line.get("recalculated"):
            upd["lzw_notes"] = line.get("notes")
        for k, col in (("posted_date", "lzw_posteddate"), ("balance", "lzw_runningbalance"),
                       ("line_number", "lzw_linenumber"), ("bank_reference", "lzw_bankreference")):
            if line.get(k) is not None:
                upd[col] = line[k]
        dv.patch(f"lzw_bankstatementlines({row['id']})", upd)
    def landed(chunk):  # a dropped $batch request: its change set is atomic, so one row tells
        key = chunk[0][2]["lzw_duplicatekey"].replace("'", "''")
        return bool(dv.get(f"lzw_bankstatementlines?$select=lzw_bankstatementlineid&$filter="
                           f"_lzw_bankstatement_value eq {sid} and lzw_duplicatekey eq '{key}'")["value"])
    dv.batch([("POST", "lzw_bankstatementlines", sc.line_body(line, aid, sid, src, cur)) for line in res["new"]],
             done=landed)
    written.append(sid)
    print(f"    written: statement {sid}, {len(res['new'])} lines")
print("TOTAL", tot, "(written)" if APPLY else "(dry run)")
if APPLY:
    from recalc import rollup
    for sid in written:
        rollup("lzw_bankstatements", sid, "lzw_linecount")
    if "--reconcile" in sys.argv:
        import subprocess
        print("Reconciling (reconcile.py --apply):", flush=True)
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "reconcile.py"),
                            "--apply"])
        sys.exit(r.returncode)

"""Parse the statements in the inbox folder into lines files and check them. Writes nothing to Dataverse.

    python scripts/statement_parse.py "<inbox folder>" <out folder>

Handles ANZ Plus PDFs (statements and "Transaction List" exports), ANZ Platinum credit card PDFs, ANZ New Zealand PDFs ("<account number>_Statement_<date>.pdf",
NZD), Kogan Money PDFs (the Citi layout to Feb 2025 too), the Kogan app's mid-cycle "Transactions.csv" export (saved as
"KoganMoneyBlackCard_<yyyymmdd start> to <yyyymmdd end>.csv"; its period and opening balance follow the last final Kogan
statement in Dataverse, read-only) and AMEX .xlsx (statements, or the current cycle's export named "AMEX <export date>.xlsx")
and HSBC Everyday Global PDFs ("HSBC <yyyy mm dd>.pdf" as downloaded, read with pdfplumber)
and ING PDFs (Orange Everyday, Savings Maximiser, Savings Booster; "ING <account> <period end> - Statement.pdf", pdfplumber)
(Wise: scripts/wise_lines.py). For each file it writes
<out>/<file name>.json (the lines, in the format statement_compare.py reads) and <out>/_statements.json
(account, period, balances), and prints the checks: ANZ running balance line by line, Kogan and AMEX summary
totals, filename against the period, gaps or overlaps between consecutive statements, and opening balance
against the previous closing balance. Keep the out folder outside the repo.

Needs pypdf and openpyxl. PDFs are read with pypdf in layout mode, because pdfplumber does not install on
ARM64 Windows; ANZ signs come from the running balance change.
"""
import re, json, os, sys, glob, datetime as dt

import pypdf
from itertools import groupby

INBOX, OUT = os.path.join(sys.argv[1], ""), sys.argv[2]
os.makedirs(OUT, exist_ok=True)
MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
issues = []


def money(s):
    return float(s.replace("$", "").replace(",", ""))


def issue(f, msg):
    issues.append(f"{f}: {msg}")


SKIP = ("Effective Date", "Account Statement", "Date ", "Opening Balance", "Australia and", "AFSL", "Please",
        "ANZ Plus", "If you", "For information", "a complaint", "www.")


def pdf_text(path):
    def page(pg):
        try:
            return pg.extract_text(extraction_mode="layout")
        except KeyError:  # a blank page without /Contents (ANZ Platinum)
            return ""
    r = pypdf.PdfReader(path)
    return "\n".join(f"=== PAGE {i + 1}\n" + page(pg) for i, pg in enumerate(r.pages))


def anz(path):
    f = os.path.basename(path)
    t = pdf_text(path)
    m = re.search(r"(\d+) (\w+) (\d{4}) - (\d+) (\w+) (\d{4})", t)
    if m:
        ps = dt.date(int(m[3]), MON[m[2][:3]], int(m[1]))
        pe = fdate = dt.date(int(m[6]), MON[m[5][:3]], int(m[4]))
    else:  # "Transaction List": from "Commencing <date>" to the day before it was generated
        cm = re.search(r"Commencing (\d+) (\w+) (\d{4})", t)
        gm = re.search(r"generated on (\d+) (\w+) (\d{4})", t)
        ps = dt.date(int(cm[3]), MON[cm[2][:3]], int(cm[1]))
        fdate = dt.date(int(gm[3]), MON[gm[2][:3]], int(gm[1]))
        pe = fdate - dt.timedelta(days=1)
    hm = re.search(r"\d{3} \d{3}\s+(\d{3} \d{3} \d{3})\s+(\$[\d,.]+)\s+(\$[\d,.]+)", t)
    acct, opening, closing = hm[1].replace(" ", ""), money(hm[2]), money(hm[3])
    fm = re.search(r"(\d{4})-(\d\d)-(\d\d) - .* x(\d{4})", f)
    if dt.date(int(fm[1]), int(fm[2]), int(fm[3])) not in (fdate, pe):
        issue(f, f"filename date != period end {pe}")
    if not acct.endswith(fm[4]):
        issue(f, f"filename x{fm[4]} != account {acct}")
    om = re.search(r"^\s+Opening Balance\s+(\$[\d,.]+)\s*$", t, re.M)
    if om and abs(money(om[1]) - opening) > .005:
        issue(f, f"footer opening {om[1]} != header {opening}")
    lines, cur = [], None
    for ln in t.splitlines():
        mm = re.match(r"^(\d\d) (\w{3})\s{2,}(.+?)\s{2,}(\$[\d,.]+)\s+(\$[\d,.]+)\s*$", ln)
        if mm:
            mo = MON[mm[2]]
            d = dt.date(pe.year if mo <= pe.month else pe.year - 1, mo, int(mm[1]))
            cur = {"date": d.isoformat(), "description": mm[3].strip(), "amt": money(mm[4]), "balance": money(mm[5])}
            lines.append(cur)
            continue
        s = ln.strip()
        if not s:
            continue
        if s.startswith("Effective Date") and cur:
            cur["effective"] = s[15:]
        elif cur and ln.startswith(" ") and not s.startswith(SKIP) and (len(ln) - len(ln.lstrip())) < 30 \
                and not re.search(r"\d+ \w+ \d{4} - ", s):
            cur["description"] += " " + s
        else:
            cur = None
    lines.reverse()  # oldest first
    prev = opening
    for i, l in enumerate(lines, 1):
        d = l["description"]
        d = re.sub(r"\$(\d+) (\d+) -", r"$\1\2 -", d)          # "$26 2 -" wrapped mid-number
        d = re.sub(r"#(\d+) (\d+)$", r"#\1\2", d)                # "#5 65862"
        l["description"] = d
        rm = re.search(r"#(\d+)$", d)
        if rm:
            l["bank_reference"] = rm[1]
        l["line_number"] = i
        l["posted_date"] = l["date"]
        if l.get("effective"):
            e = dt.datetime.strptime(l.pop("effective").strip(), "%d/%m/%Y").date()
            l["date"] = e.isoformat()
        diff = round(l["balance"] - prev, 2)
        if abs(abs(diff) - l["amt"]) > 0.005:
            issue(f, f"balance chain break at {l['date']} {l['description'][:40]} amt {l['amt']} bal {l['balance']} prev {prev}")
            l["amount"] = -l["amt"]
        else:
            l["amount"] = diff
        prev = l["balance"]
        l.pop("amt")
        if not (ps.isoformat() <= l["posted_date"] <= pe.isoformat()):
            issue(f, f"posted date {l['posted_date']} outside period")
    if lines and abs(lines[-1]["balance"] - closing) > 0.005:
        issue(f, f"last balance {lines[-1]['balance']} != closing {closing}")
    if not lines and abs(opening - closing) > .005:
        issue(f, "no lines but opening != closing")
    return dict(file=f, account="x" + fm[4], kind="PDF", start=ps.isoformat(), end=pe.isoformat(),
                opening=opening, closing=closing, lines=lines, interim=not m)


def anz_nz(path):
    """ANZ Bank New Zealand statement. Amounts are NZD; Original Amount / Currency repeat them in NZD."""
    f = os.path.basename(path)
    t = pdf_text(path)
    if not re.search(r"Statement ?period", t):  # pypdf layout mode returns nothing for these PDFs
        import pdfplumber
        with pdfplumber.open(path) as pdf:
            t = "\n".join(pg.extract_text(layout=True) or "" for pg in pdf.pages)
    # The account's first statement prints "START - <end>": its start is its first line (set below).
    m = re.search(r"Statement ?period\s*(?:(\d+) (\w{3}) (\d{4})|START) - (\d+) (\w{3}) (\d{4})", t)
    pe = dt.date(int(m[6]), MON[m[5]], int(m[4]))
    ps = dt.date(int(m[3]), MON[m[2]], int(m[1])) if m[1] else None
    acct = re.search(r"Account ?number\s*(\d\d-\d{4}-\d{7}-\d\d)", t)[1]
    if not f.startswith(acct) and not f.startswith("ANZ NZ Go "):
        issue(f, f"filename != account {acct}")
    opening = money(re.search(r"Opening ?balance\s+([\d,]+\.\d\d)", t)[1])
    tm = re.search(r"Totals ?at ?end ?of ?period\s+\$([\d,.]+)\s+\$([\d,.]+)\s+\$([\d,.]+)", t)
    out_total, in_total, closing = money(tm[1]), money(tm[2]), money(tm[3])
    lines, cur = [], None
    for ln in t.splitlines():
        mm = re.match(r"^\s*(\d\d) (\w{3})\s+(.+?)\s+([\d,]+\.\d\d)\s+([\d,]+\.\d\d)\s*$", ln)
        if mm and mm[2] in MON:
            mo = MON[mm[2]]
            d = dt.date(pe.year if mo <= pe.month else pe.year - 1, mo, int(mm[1]))
            cur = {"date": d.isoformat(), "description": re.sub(r"\s+", " ", mm[3].strip()),
                   "amt": money(mm[4]), "balance": money(mm[5])}
            lines.append(cur)
            continue
        om = re.search(r"Orig date (\d\d/\d\d/\d{4})", ln)
        if om and cur:
            cur["orig"] = om[1]
        cur = None if not om else cur
    if ps is None:
        ps = dt.date.fromisoformat(lines[0]["date"]) if lines else pe
    prev = opening
    for i, l in enumerate(lines, 1):
        l["line_number"] = i
        l["posted_date"] = l["date"]
        if l.get("orig"):
            l["date"] = dt.datetime.strptime(l.pop("orig"), "%d/%m/%Y").date().isoformat()
        l["description"] = re.sub(r" ?\d{6}\*+ ?\d{4} C$", "", l["description"])  # card number on EFTPOS lines
        diff = round(l["balance"] - prev, 2)
        if abs(abs(diff) - l["amt"]) > 0.005:
            issue(f, f"balance chain break at {l['date']} {l['description'][:40]}")
            diff = -l["amt"]
        l["amount"] = diff
        l["original_amount"], l["original_currency"] = diff, "NZD"
        prev = l["balance"]
        l.pop("amt")
    if round(sum(-l["amount"] for l in lines if l["amount"] < 0), 2) != out_total or \
            round(sum(l["amount"] for l in lines if l["amount"] > 0), 2) != in_total:
        issue(f, "withdrawal or deposit total differs from the statement")
    if lines and abs(lines[-1]["balance"] - closing) > 0.005:
        issue(f, f"last balance {lines[-1]['balance']} != closing {closing}")
    return dict(file=f, account="NZGo", kind="PDF", start=ps.isoformat(), end=pe.isoformat(),
                opening=opening, closing=closing, lines=lines)


FX = {"U.S. Dollar": "USD", "New Zealand Dollar": "NZD", "Euro": "EUR", "Pound Sterling": "GBP", "Yen": "JPY",
      "Japanese Yen": "JPY", "Singapore Dollar": "SGD", "Baht": "THB", "Thai Baht": "THB", "Canadian Dollar": "CAD",
      "Yuan Renminbi": "CNY", "Rupiah": "IDR"}


def anz_platinum(path):
    """ANZ Platinum credit card PDFs ("ANZ Platinum <period end>.pdf"): "STATEMENT PERIOD: dd/mm/yy to dd/mm/yy", one
    row per line with the processed date, the transaction date and the card used, the amount ("CR" = credit) and the
    running balance (owed printed positive, a credit balance "CR"). A foreign line is followed by "<amount> <currency>"
    and a row "INCL OVERSEAS TXN FEE x AUD" (same balance, no amount), which can start the next page."""
    f = os.path.basename(path)
    t = pdf_text(path)
    m = re.search(r"STATEMENT PERIOD: (\d\d)/(\d\d)/(\d\d) to (\d\d)/(\d\d)/(\d\d)", t)
    ps = dt.date(2000 + int(m[3]), int(m[2]), int(m[1]))
    pe = dt.date(2000 + int(m[6]), int(m[5]), int(m[4]))
    def bal(s):  # owed is printed positive, a credit balance "CR"; stored signed like the bank (owed negative)
        return (money(s[:-2]) if s.endswith("CR") else -money(s)) + 0.0
    opening = bal(re.search(r"Opening Balance\s+(\$[\d,.]+(?:CR)?)", t)[1])
    closing = bal(re.search(r"Closing Balance\s+(\$[\d,.]+(?:CR)?)", t)[1])
    lines, cur, prev = [], None, opening
    row = re.compile(r"^\s*(\d\d/\d\d/\d{4})\s+(?:(\d\d/\d\d/\d{4})\s+(\d{4})\s+)?(.+?)\s{2,}\$([\d,]+\.\d\d)( CR)?"
                     r"\s+\$([\d,]+\.\d\d)( CR)?\s*$")
    for ln in t.splitlines():
        fee = re.match(r"^\s*\d\d/\d\d/\d{4}\s+INCL OVERSEAS TXN FEE ([\d,.]+) AUD\s+\$([\d,.]+)( CR)?\s*$", ln)
        if fee:
            fb = money(fee[2]) if fee[3] else -money(fee[2])
            if not cur or "fee" in cur or abs(fb - cur["balance"]) > .005:  # a page break can come between them
                issue(f, f"fee row without a line: {ln.strip()}")
                continue
            cur["fee"] = money(fee[1])
            cur["notes"] = (cur.get("notes", "") + f" Incl overseas transaction fee {fee[1]} AUD").strip()
            continue
        mm = row.match(ln)
        if mm:
            posted = dt.datetime.strptime(mm[1], "%d/%m/%Y").date()
            d = dt.datetime.strptime(mm[2], "%d/%m/%Y").date() if mm[2] else posted
            a = money(mm[5]) if mm[6] else -money(mm[5])
            b = money(mm[7]) if mm[8] else -money(mm[7])
            cur = {"date": d.isoformat(), "posted_date": posted.isoformat(), "description": re.sub(r"\s+", " ", mm[4]).strip(),
                   "amount": a, "balance": b, "line_number": len(lines) + 1}
            if mm[3]:
                cur["notes"] = f"Card {mm[3]}"
            if abs(round(prev + a, 2) - b) > .005:
                issue(f, f"balance chain break at {posted} {cur['description'][:40]}: {prev} + {a} != {b}")
            prev = b
            lines.append(cur)
            if not (ps <= posted <= pe):
                issue(f, f"processed date {posted} outside period")
            continue
        fx = re.match(r"^\s{20,}([\d,]+(?:\.\d+)?) ([A-Z]{3})\s*$", ln)
        if fx and cur and "original_currency" not in cur and "fee" not in cur:
            cur["original_amount"] = money(fx[1]) if cur["amount"] > 0 else -money(fx[1])
            cur["original_currency"] = fx[2]
            cur["notes"] = (cur.get("notes", "") + f" {fx[1]} {fx[2]}").strip()
            continue
        if fx:
            issue(f, f"foreign amount without a line: {ln.strip()}")
    if abs(round(prev - closing, 2)) > .005:
        issue(f, f"last balance {prev} != closing {closing}")
    if abs(opening + sum(l["amount"] for l in lines) - closing) > .005:
        issue(f, f"opening {opening} + lines != closing {closing}")
    fm = re.search(r"(\d{4})[- ](\d\d)[- ](\d\d)", f)
    if not fm or dt.date(int(fm[1]), int(fm[2]), int(fm[3])) != pe:
        issue(f, f"filename date != period end {pe}")
    return dict(file=f, account="Platinum", kind="PDF", start=ps.isoformat(), end=pe.isoformat(),
                opening=opening, closing=closing, lines=lines)


def anz_access(path):
    """ANZ Access Advantage (classic ANZ) PDFs ("ANZ Access Advantage Personal <period end>.pdf"), read with pdfplumber:
    "dd MONTH yyyy TO dd MONTH yyyy", rows "dd MON <details> <withdrawal> <deposit> <balance>" where the empty column
    is printed as the word "blank" and a zero balance is left out; year rows ("2024 blank") between them. Continuation
    rows add to the details, "EFFECTIVE DATE dd MON yyyy" is the purchase date and "<amount> <cur> INC O/S FEE $x" a
    foreign purchase. Consecutive periods share their boundary day (statement 1 ends 08 Jan, statement 2 starts 08 Jan)."""
    import pdfplumber
    f = os.path.basename(path)
    with pdfplumber.open(path) as pdf:
        t = "\n".join(pg.extract_text() or "" for pg in pdf.pages)
    MONTHS = {m.upper(): i + 1 for i, m in enumerate("January February March April May June July August September "
                                                      "October November December".split())}
    m = re.search(r"(\d\d) ([A-Z]+) (\d{4}) TO (\d\d) ([A-Z]+) (\d{4})", t)
    ps = dt.date(int(m[3]), MONTHS[m[2]], int(m[1]))
    pe = dt.date(int(m[6]), MONTHS[m[5]], int(m[4]))
    hdr = {k: money(re.search(k + r":[^$]{0,40}?\$([\d,.]+)", t)[1]) for k in
           ("Opening Balance", "Total Deposits", "Total Withdrawals", "Closing Balance")}
    opening, closing = hdr["Opening Balance"], hdr["Closing Balance"]
    acct = re.search(r"Account Number\s+(\d{4}-\d{5})", t)[1]
    body = t[:t.index("TOTALS AT END OF PERIOD")]
    num = r"[\d,]+\.\d\d"
    row = re.compile(rf"^(\d\d) ([A-Z]{{3}}) (.+?)((?: (?:blank|{num}))+)$")
    stop = ("blank", "Page ", "XPRCAP", "ANZ ACCESS ADVANTAGE", "Account Number", "Date Transaction", "Please retain",
            "TOTALS")
    lines, cur, prev, year = [], None, opening, ps.year
    for ln in body.splitlines():
        ln = ln.strip()
        ym = re.match(r"^(\d{4}) blank", ln)
        if ym:
            year, cur = int(ym[1]), None
            continue
        mm = row.match(ln)
        if mm and "OPENING BALANCE" not in mm[3] and "CLOSING ACCOUNT BALANCE" not in mm[3]:
            toks = mm[4].split()
            d = dt.date(year, MON[mm[2].title()], int(mm[1]))
            if toks[-1] != "blank" and len(toks) >= 2 and toks[-2] != "blank" or len(toks) == 3:
                bal, amt_toks = money(toks[-1]), toks[:-1]
            else:
                bal, amt_toks = 0.0, toks  # a zero balance is not printed
            if amt_toks == ["blank", amt_toks[-1]] and amt_toks[-1] != "blank":
                a = money(amt_toks[-1])
            elif len(amt_toks) == 2 and amt_toks[1] == "blank":
                a = -money(amt_toks[0])
            else:  # "<amount> <balance>": the side follows from the balance
                a = round(bal - prev, 2)
                if abs(abs(a) - money(amt_toks[0])) > .005:
                    issue(f, f"cannot place amount on {d} {mm[3][:40]}")
            if abs(round(prev + a, 2) - bal) > .005:
                issue(f, f"balance chain break at {d} {mm[3][:40]}: {prev} + {a} != {bal}")
            prev = bal
            cur = {"date": d.isoformat(), "posted_date": d.isoformat(), "description": mm[3].strip(), "amount": a,
                   "balance": bal, "line_number": len(lines) + 1}
            lines.append(cur)
            if not (ps <= d <= pe):
                issue(f, f"posted date {d} outside period")
            continue
        if not cur or not ln or ln.startswith(stop) or re.match(r"^\d\d [A-Z]{3} ", ln):
            cur = None
            continue
        em = re.match(r"^EFFECTIVE DATE (\d\d) ([A-Z]{3}) (\d{4})$", ln)
        fx = re.match(r"^([\d,]+\.\d\d) ([A-Z]{3}) INC O/S FEE \$([\d,.]+)$", ln)
        if em:
            cur["date"] = dt.date(int(em[3]), MON[em[2].title()], int(em[1])).isoformat()
        elif fx:
            cur["original_amount"] = money(fx[1]) if cur["amount"] > 0 else -money(fx[1])
            cur["original_currency"] = fx[2]
            cur["fee"] = money(fx[3])
            cur["notes"] = f"{fx[1]} {fx[2]} incl overseas transaction fee {fx[3]} AUD"
        else:
            cur["description"] += " " + ln
    for l in lines:
        rm = re.search(r"(?:PAYMENT|TRANSFER) (\d{6})\b", l["description"])
        if rm:
            l["bank_reference"] = rm[1]
    if abs(prev - closing) > .005:
        issue(f, f"last balance {prev} != closing {closing}")
    dep = round(sum(l["amount"] for l in lines if l["amount"] > 0), 2)
    wd = round(-sum(l["amount"] for l in lines if l["amount"] < 0), 2)
    if abs(dep - hdr["Total Deposits"]) > .005 or abs(wd - hdr["Total Withdrawals"]) > .005:
        issue(f, f"deposits {dep} / withdrawals {wd} != header {hdr['Total Deposits']} / {hdr['Total Withdrawals']}")
    fm = re.search(r"(\d{4})[- ](\d\d)[- ](\d\d)", f)
    if not fm or dt.date(int(fm[1]), int(fm[2]), int(fm[3])) != pe:
        issue(f, f"filename date != period end {pe}")
    return dict(file=f, account="AccessPersonal", kind="PDF", start=ps.isoformat(), end=pe.isoformat(),
                opening=opening, closing=closing, lines=lines)


def kogan_old(path, t):
    """Kogan PDFs issued by Citi to Feb 2025: "Statement Period dd/mm/yy - dd/mm/yy", one date per line ("Mon dd",
    no year; the transaction date), a Reference Number, amounts "$x cr|dr", balances owed printed positive, and only
    Opening and Closing Balance in the summary. A foreign line is followed by "Foreign Amount <currency> <amount>" and
    "AUD x includes International Transaction fee AUD y"."""
    f = os.path.basename(path)
    m = re.search(r"Statement Period\s+(\d\d)/(\d\d)/(\d\d)\W+(\d\d)/(\d\d)/(\d\d)", t)
    ps = dt.date(2000 + int(m[3]), int(m[2]), int(m[1]))
    pe = dt.date(2000 + int(m[6]), int(m[5]), int(m[4]))
    fm = re.search(r"_(\d{8})", f)
    if fm[1] != pe.strftime("%Y%m%d"):
        issue(f, f"filename date != period end {pe}")
    opening = -money(re.search(r"Opening Balance\s+(\$[\d,.]+)", t)[1]) + 0.0  # + 0.0: no -0.0
    closing = 0.0 - money(re.search(r"STATEMENT SUMMARY.*?Closing Balance\D+?(\$[\d,.]+)", t, re.S)[1])
    lines = []
    for mm in re.finditer(r"^\s*(\w{3}) (\d\d)\s{2,}(.+?)\s{2,}(\S+)\s{2,}\$([\d,.]+) (cr|dr)\s*$"
                          r"((?:\n\s*Foreign Amount .*\n\s*AUD .*)?)", t, re.M):
        d = dt.date(pe.year, MON[mm[1]], int(mm[2]))
        if d > pe:
            d = d.replace(year=pe.year - 1)
        a = money(mm[5])
        a = a if mm[6] == "cr" else -a
        desc = re.sub(r"\s+", " ", mm[3].replace("\xad", "-")).strip()
        l = {"date": d.isoformat(), "description": desc, "amount": a, "bank_reference": mm[4],
             "line_number": len(lines) + 1}
        if mm[7].strip():
            fa = re.search(r"Foreign Amount (.+?) ([\d,.]+)\s*$", mm[7], re.M)
            fee = re.search(r"Transaction fee AUD ([\d,.]+)", mm[7])
            cur = FX.get(fa[1].strip())
            if not cur:
                issue(f, f"unknown foreign currency {fa[1]!r}")
            else:
                l["original_amount"], l["original_currency"] = -money(fa[2]) if a < 0 else money(fa[2]), cur
            if fee:
                l["fee"] = money(fee[1])
            l["notes"] = " ".join(x.strip() for x in mm[7].strip().splitlines())
        lines.append(l)
        if d > pe or (ps - d).days > 45:
            issue(f, f"date {d} outside period: {desc}")
    if abs(opening + sum(l["amount"] for l in lines) - closing) > .005:
        issue(f, f"opening {opening} + lines {round(sum(l['amount'] for l in lines), 2)} != closing {closing}")
    return dict(file=f, account="Kogan", kind="PDF", start=ps.isoformat(), end=pe.isoformat(),
                opening=opening, closing=closing, lines=lines)


def kogan(path):
    f = os.path.basename(path)
    t = pdf_text(path)
    m = re.search(r"Statement Period\s+(\d+) (\w{3}) (\d\d) to (\d+) (\w{3}) (\d\d)", t)
    if not m:
        return kogan_old(path, t)
    ps = dt.date(2000 + int(m[3]), MON[m[2]], int(m[1]))
    pe = dt.date(2000 + int(m[6]), MON[m[5]], int(m[4]))
    fm = re.search(r"_(\d{8})", f)
    if fm[1] != pe.strftime("%Y%m%d"):
        issue(f, f"filename date != period end {pe}")

    def bal(label):
        mm = re.search(label + r"\s+\$([\d,.]+)( Cr| Dr)?", t)
        v = money(mm[1])
        return v if mm[2] == " Cr" else -v
    opening, closing = bal("Opening Balance"), bal("= Closing Balance")
    cr = money(re.search(r"Payments & credits received\s+\$([\d,.]+)", t)[1])
    dr = money(re.search(r"Purchases & other debits\s+\$([\d,.]+)", t)[1])
    intr = money(re.search(r"Interest & other charges\s+\$([\d,.]+)", t)[1])
    lines = []
    for mm in re.finditer(r"^\s+(\d\d)/(\d\d)/(\d\d)\s+(\d\d)/(\d\d)/(\d\d)\s+(.+?)\s{2,}\$([\d,.]+) (Cr|Dr)\s*$", t, re.M):
        d = dt.date(2000 + int(mm[6]), int(mm[5]), int(mm[4]))
        pd = dt.date(2000 + int(mm[3]), int(mm[2]), int(mm[1]))
        a = money(mm[8])
        a = a if mm[9] == "Cr" else -a
        lines.append({"date": d.isoformat(), "posted_date": pd.isoformat(), "description": mm[7].strip(), "amount": a,
                      "line_number": len(lines) + 1})
        if not (ps <= pd <= pe):
            issue(f, f"processed date {pd} outside period: {mm[7].strip()}")
    scr = round(sum(l["amount"] for l in lines if l["amount"] > 0), 2)
    sdr = round(-sum(l["amount"] for l in lines if l["amount"] < 0), 2)
    if abs(scr - cr) > .005:
        issue(f, f"credits sum {scr} != summary {cr}")
    if abs(sdr - dr - intr) > .005:
        issue(f, f"debits sum {sdr} != summary {dr}+{intr}")
    if abs(opening + scr - sdr - closing) > .005:
        issue(f, f"opening {opening} + lines != closing {closing}")
    return dict(file=f, account="Kogan", kind="PDF", start=ps.isoformat(), end=pe.isoformat(),
                opening=opening, closing=closing, lines=lines)


def kogan_csv(path):
    """Kogan app export "Transactions.csv" (newest first, no balances, no references): an interim statement.
    Period: the day after the last final (non-Interim) Kogan statement to the last "Processed On" date; opening = that
    statement's closing. Rows processed on or before its end are on it and are left out; rows with no "Processed On"
    are pending (amount and description can still change) and are left out until a later export posts them."""
    import csv
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import dv
    f = os.path.basename(path)
    aid = dv.get("lzw_bankaccounts?$select=lzw_bankaccountid&$filter=lzw_name eq 'Kogan Money Black Card'")["value"][0][
        "lzw_bankaccountid"]
    last = dv.get("lzw_bankstatements?$select=lzw_name,lzw_periodend,lzw_closingbalance&$filter=_lzw_bankaccount_value "
                  f"eq {aid} and not startswith(lzw_notes,'Interim')&$orderby=lzw_periodend desc&$top=1")["value"][0]
    prev_end = dt.date.fromisoformat(last["lzw_periodend"][:10])
    ps, opening = prev_end + dt.timedelta(days=1), round(last["lzw_closingbalance"], 2)
    day = lambda v: dt.datetime.strptime(v.strip(), "%d %b %y").date()
    lines, pending, before = [], [], 0
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    for r in reversed(rows):  # oldest first
        d, a = day(r["Date"]), round(float(r["Amount"]), 2)
        desc = re.sub(r"\s+", " ", r["Transaction Details"]).strip()
        if not (r.get("Processed On") or "").strip():
            pending.append(f"{d} {a:.2f} {desc}")
            continue
        pd = day(r["Processed On"])
        if pd <= prev_end:
            before += 1
            continue
        l = {"date": d.isoformat(), "posted_date": pd.isoformat(), "description": desc.title(), "amount": a,
             "line_number": len(lines) + 1}
        if r.get("Merchant Name", "").strip():
            l["merchant"] = r["Merchant Name"].strip()
        if r.get("Category", "").strip():
            l["bank_category"] = r["Category"].strip()
        lines.append(l)
    pe = max(dt.date.fromisoformat(l["posted_date"]) for l in lines)
    want = f"KoganMoneyBlackCard_{ps:%Y%m%d} to {pe:%Y%m%d}.csv"
    if f != want:
        issue(f, f"file name should be {want!r} (after {last['lzw_name']}, to the last Processed On date)")
    print(f"Kogan CSV {f}: after {last['lzw_name']} (closing {opening}); left out {before} rows processed on or "
          f"before {prev_end}, {len(pending)} pending: {pending}")
    closing = round(opening + sum(l["amount"] for l in lines), 2)
    return dict(file=f, account="Kogan", kind="CSV", start=ps.isoformat(), end=pe.isoformat(),
                opening=opening, closing=closing, lines=lines, interim=True)


def amex(path):
    import openpyxl
    f = os.path.basename(path)
    ws = openpyxl.load_workbook(INBOX + f, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    m = re.search(r"/ (\w{3}) (\d+), (\d{4}) to (\w{3}) (\d+), (\d{4})", rows[0][1])
    ps = dt.date(int(m[3]), MON[m[1]], int(m[2]))
    pe = dt.date(int(m[6]), MON[m[4]], int(m[5]))
    sm = {r[0]: r[1] for r in list(wb_rows(INBOX + f, "Transaction Summary")) if r and r[0] and r[1] is not None}
    interim = "Statement Balance" not in sm
    if interim:  # export of the current cycle: ends on the (last) date in the file name
        pe = dt.date.fromisoformat(re.findall(r"\d{4}-\d\d-\d\d", f)[-1])
    elif f[5:15] != pe.isoformat():
        issue(f, f"filename date != period end {pe}")
    hi = next(i for i, r in enumerate(rows) if r[0] == "Date")
    H = rows[hi]
    lines = []
    for r in rows[hi + 1:]:
        if r[0] is None:
            continue
        rec = dict(zip(H, r))
        d = dt.datetime.strptime(rec["Date"], "%d/%m/%Y").date()
        pdte = dt.datetime.strptime(rec["Date Processed"], "%d/%m/%Y").date()
        l = {"date": d.isoformat(), "posted_date": pdte.isoformat(),
             "description": re.sub(r"\s+", " ", rec["Description"]).strip(),
             "amount": -round(float(rec["Amount"]), 2), "bank_reference": rec.get("Reference"),
             "card_holder": rec.get("Card Member"), "line_number": len(lines) + 1}
        fs = rec.get("Foreign Spend Amount")
        if fs is not None and str(fs).strip():
            issue(f, f"foreign spend amount not handled: {l['description']} {fs}")
        if rec.get("Additional Information") and str(rec["Additional Information"]).strip():
            cat = str(rec["Additional Information"]).split("\n")[0].strip()
            if cat:
                l["bank_category"] = cat.title()
        lines.append(l)
        if not (ps <= pdte <= pe) and not (ps <= d <= pe):
            issue(f, f"date {d}/{pdte} outside period: {l['description']}")
    refs = [l["bank_reference"] for l in lines if l["bank_reference"]]
    if len(refs) != len(set(refs)):
        issue(f, "duplicate Reference values inside the file")
    opening = -round(float(sm["Previous Balance"]), 2)
    closing = -round(float(sm.get("Statement Balance", sm.get("Total Balance"))), 2)
    pay, chg = float(sm["Payments & Credits"]), float(sm["Charges & Adjustments"])
    scr = round(sum(l["amount"] for l in lines if l["amount"] > 0), 2)
    sdr = round(-sum(l["amount"] for l in lines if l["amount"] < 0), 2)
    if abs(scr + pay) > .005:
        issue(f, f"credits {scr} != summary {pay}")
    if abs(sdr - chg) > .005:
        issue(f, f"charges {sdr} != summary {chg}")
    if abs(opening + scr - sdr - closing) > .005:
        issue(f, f"previous {opening} + lines != statement balance {closing}")
    lines.reverse()  # oldest first
    for i, l in enumerate(lines, 1):
        l["line_number"] = i
    return dict(file=f, account="AMEX", kind="CSV", start=ps.isoformat(), end=pe.isoformat(),
                opening=opening, closing=closing, lines=lines, interim=interim)


HSBC_COLS = (("debit", 365, 390), ("credit", 460, 485), ("balance", 535, 560))  # right edge of each amount column


def hsbc(path):
    """HSBC Everyday Global (AUD) PDF statement, read with pdfplumber by column position.

    The period is printed "from <start> to <end>", and the start is the previous statement's end day (HSBC periods
    share that day); the first statement prints only "to <end>", so its start is the first line's date.
    A line starts at a row with an amount in the Debits or Credits column; rows without one continue its details.
    The date column carries over until the next date; the balance is printed only on a day's last line.
    Checks: the running balance at every printed balance, the "Transaction Total" and "Transaction Number" rows.
    Transaction Date = the date in the details (RTP "19MAY2025 09:34:56", cashback "20MAY25 <code> ..."); an EFTPOS
    purchase takes the date of the cashback line with its 6-digit code; else the statement date. Posted Date = the
    statement date. Bank Reference = the RTP end-to-end id (ANZBAU3L..., HKBAAU2S...)."""
    import pdfplumber
    f = os.path.basename(path)
    rows, totals, ccy = [], {}, None
    with pdfplumber.open(path) as pdf:
        text = "\n".join(pg.extract_text() or "" for pg in pdf.pages)
        for pg in pdf.pages:
            words = pg.extract_words(keep_blank_chars=False)
            words.sort(key=lambda w: (round(w["top"]), w["x0"]))
            on = False
            for top, grp in groupby(words, key=lambda w: round(w["top"])):
                ws = list(grp)
                t = " ".join(w["text"] for w in ws)
                cm = re.match(r"EVERYDAY GLOBAL A/C .*Currency (\w{3}) Balance", t)
                if cm:
                    ccy = cm[1]
                tt = re.match(r"Transaction (Total|Number) ([\d,.]+) ([\d,.]+)$", t)
                if tt:
                    totals.setdefault(ccy, {})[tt[1]] = (money(tt[2]), money(tt[3]))
                if t.startswith("Date Transaction Details"):
                    on = ccy == "AUD"
                    continue
                if not on:
                    continue
                if t.startswith("Important Information") or t.startswith("Transaction Total"):
                    on = False
                    continue
                amts, desc = {}, []
                for w in ws:
                    col = next((c for c, lo, hi in HSBC_COLS if lo <= w["x1"] <= hi
                                and re.fullmatch(r"[\d,]+\.\d\d", w["text"])), None)
                    if col:
                        amts[col] = money(w["text"])
                    else:
                        desc.append(w)
                date = None
                if desc and desc[0]["x0"] < 60 and len(desc) > 1 and re.fullmatch(r"\d\d", desc[0]["text"]) \
                        and desc[1]["text"] in MON:
                    date, desc = f"{desc[0]['text']} {desc[1]['text']}", desc[2:]
                rows.append((date, " ".join(w["text"] for w in desc if not re.fullmatch(r"A[OL]T\d+_\d+|(i/)?\d+/\d+/\d+_\w+", w["text"])),
                             amts))
    m = re.search(r"Statement period (?:from (\d+) (\w{3}) (\d{4}) )?to (\d+) (\w{3}) (\d{4})", text, re.I)
    pe = dt.date(int(m[6]), MON[m[5]], int(m[4]))
    acct = re.search(r"Account (\d{9}) Currency AUD", text)[1]
    for c, tot in totals.items():  # the foreign currency sub-accounts (from Sep 2025) are not imported
        if c != "AUD" and any(tot.get("Number", (0, 0))):
            issue(f, f"{c} sub-account has transactions {tot}: not imported")
    tm, nm = totals.get("AUD", {}).get("Total"), totals.get("AUD", {}).get("Number")
    fm = re.match(r"HSBC (\d{4})[ -](\d\d)[ -](\d\d)", f)
    if not fm or dt.date(int(fm[1]), int(fm[2]), int(fm[3])) != pe:
        issue(f, f"filename date != period end {pe}")
    lines, cur, day, opening, closing = [], None, None, None, None
    for date, desc, amts in rows:
        if date:
            mo = MON[date[3:]]
            day = dt.date(pe.year if mo <= pe.month else pe.year - 1, mo, int(date[:2]))
        if desc.startswith("OPENING BALANCE") or desc.startswith("BALANCE BROUGHT FORWARD"):
            opening = amts.get("balance")
            continue
        if desc.startswith("CLOSING BALANCE"):
            closing = amts.get("balance")
            continue
        if "debit" in amts or "credit" in amts:
            cur = {"date": day.isoformat(), "posted_date": day.isoformat(), "parts": [desc],
                   "amount": round(amts.get("credit", 0) - amts.get("debit", 0), 2), "balance": amts.get("balance")}
            lines.append(cur)
        elif cur is not None and desc:
            cur["parts"].append(desc)
            if "balance" in amts:
                cur["balance"] = amts["balance"]
    if opening is None or closing is None:
        issue(f, "opening or closing balance not found")
        return None
    codes = {}
    for l in lines:
        d = " ".join(l.pop("parts"))
        rm = re.search(r"\b((?:ANZBAU3L|HKBAAU2S)\w{20,})\b", d)
        if rm:
            l["bank_reference"] = rm[1]
            d = re.sub(r"\s+", " ", d.replace(rm[1], "")).strip()
        l["description"] = d
        rtp = re.search(r"\b(\d\d)([A-Z]{3})(\d{4}) \d\d:\d\d:\d\d\b", d)
        cb = re.match(r"(\d\d)([A-Z]{3})(\d\d) (\S+) \d\d:\d\d:\d\d .*Cashback", d)
        when = None
        if rtp:
            when = dt.date(int(rtp[3]), MON[rtp[2].title()], int(rtp[1]))
        elif cb:
            when = dt.date(2000 + int(cb[3]), MON[cb[2].title()], int(cb[1]))
            if re.fullmatch(r"\d{6}", cb[4]) and cb[4] != "999999":
                codes.setdefault(cb[4], []).append(when)
        if when and dt.timedelta(0) <= dt.date.fromisoformat(l["posted_date"]) - when <= dt.timedelta(days=10):
            l["date"] = when.isoformat()
    for l in lines:
        em = re.match(r"EFTPOS .*?\b(\d{6})(?![\d.])", l["description"])
        if em and len(codes.get(em[1], [])) == 1:
            when = codes[em[1]][0]
            if dt.timedelta(0) <= dt.date.fromisoformat(l["posted_date"]) - when <= dt.timedelta(days=10):
                l["date"] = when.isoformat()
    bal = opening
    for i, l in enumerate(lines, 1):
        l["line_number"] = i
        bal = round(bal + l["amount"], 2)
        if l["balance"] is not None and abs(l["balance"] - bal) > .005:
            issue(f, f"balance chain break at line {i} {l['posted_date']} {l['description'][:40]}: {bal} vs {l['balance']}")
            bal = l["balance"]
        if l["balance"] is None:
            del l["balance"]
    if abs(bal - closing) > .005:
        issue(f, f"opening {opening} + lines = {bal} != closing {closing}")
    dr = round(-sum(l["amount"] for l in lines if l["amount"] < 0), 2)
    cr = round(sum(l["amount"] for l in lines if l["amount"] > 0), 2)
    ndr, ncr = sum(l["amount"] < 0 for l in lines), sum(l["amount"] > 0 for l in lines)
    if not tm or abs(tm[0] - dr) > .005 or abs(tm[1] - cr) > .005:
        issue(f, f"debits {dr} / credits {cr} != Transaction Total {tm}")
    if not nm or nm != (ndr, ncr):
        issue(f, f"counts {ndr} / {ncr} != Transaction Number {nm}")
    ps = dt.date(int(m[3]), MON[m[2]], int(m[1])) if m[1] else min(dt.date.fromisoformat(l["posted_date"]) for l in lines)
    return dict(file=f, account="HSBC", kind="PDF", start=ps.isoformat(), end=pe.isoformat(), opening=opening, closing=closing,
                lines=lines, account_number=acct)


ING_ACCOUNTS = {"Orange Everyday": "Orange", "Savings Maximiser": "Maximiser", "Savings Booster": "Booster"}


def ing(path):
    """ING (Orange Everyday, Savings Maximiser, Savings Booster) PDF statement, read with pdfplumber's text.

    A line starts with "dd/mm/yyyy <type> - Receipt <n> <amount> <balance>" (money out printed negative); the rows
    under it until the next date are its details. A row without an amount ("Int. Rate Changed To ...") is skipped.
    Description = "<type> - Receipt <n>" plus the details; Bank Reference = the receipt number. A card purchase's
    "Date dd/mm/yy Card nnnn" gives Transaction Date (the row date is Posted Date) and "Foreign currency amount <CCY>
    <amount>" the Original Amount. Checks: every running balance, the closing balance and the header's totals."""
    import pdfplumber
    f = os.path.basename(path)
    with pdfplumber.open(path) as pdf:
        text = "\n".join(pg.extract_text() or "" for pg in pdf.pages)
    rows = text.splitlines()
    acct = next((v for k, v in ING_ACCOUNTS.items() if rows and rows[0].strip() == k), None)
    if not acct:
        issue(f, f"unknown ING account: {rows[:1]}")
        return None
    pm = re.search(r"Statement from: (\d\d)/(\d\d)/(\d{4}) to (\d\d)/(\d\d)/(\d{4})", text)
    ps, pe = dt.date(int(pm[3]), int(pm[2]), int(pm[1])), dt.date(int(pm[6]), int(pm[5]), int(pm[4]))
    i = next(k for k, r in enumerate(rows) if r.startswith("Opening balance Total money in"))
    opening, tin, tout, closing = (money(x) for x in rows[i + 1].split())
    stop = ("Page ", "Transactions (continued)", "Date Details", "Total ", "Interest rate", "Tax File", "Please check",
            "Account name", "We recommend", "*All Round")
    lines, cur = [], None
    for r in rows[i + 2:]:
        m = re.match(r"(\d\d)/(\d\d)/(\d{4}) (.+?)(?: (-?[\d,]+\.\d\d) (-?[\d,]+\.\d\d))?$", r)
        if m:
            cur = None
            if m[5] is None:
                continue
            d = dt.date(int(m[3]), int(m[2]), int(m[1])).isoformat()
            ref = re.search(r"Receipt (\d+)", m[4])
            cur = dict(date=d, posted_date=d, head=m[4], details=[], amount=money(m[5]), balance=money(m[6]),
                       bank_reference=ref[1] if ref else None)
            lines.append(cur)
        elif cur and not r.startswith(stop) and not re.fullmatch(r"\d-[ISE]", r):
            cur["details"].append(r.strip())
        else:
            cur = None
    for n, l in enumerate(lines, 1):
        det = " ".join(l.pop("details"))
        dm = re.search(r"\s*Date (\d\d)/(\d\d)/(\d\d) Card \d+", det)
        if dm:
            l["date"] = dt.date(2000 + int(dm[3]), int(dm[2]), int(dm[1])).isoformat()
            det = det[:dm.start()] + det[dm.end():]
        fx = re.search(r"\s*Foreign currency amount ([A-Z]{3}) ([\d,]+\.\d\d)", det)
        if fx:
            l["original_currency"], l["original_amount"] = fx[1], money(fx[2])
            det = det[:fx.start()] + det[fx.end():]
        det = det.strip()
        if l["head"].startswith("Visa Purchase") or l["head"].startswith("Intl"):
            l["merchant"] = det or None
        l["description"] = (l.pop("head") + " " + det).strip()
        l["line_number"] = n
        if not l["bank_reference"]:
            del l["bank_reference"]
    bal = opening
    for l in lines:
        bal = round(bal + l["amount"], 2)
        if abs(bal - l["balance"]) > .005:
            issue(f, f"balance chain break at line {l['line_number']} {l['posted_date']}: {bal} vs {l['balance']}")
            bal = l["balance"]
    if abs(bal - closing) > .005:
        issue(f, f"opening {opening} + lines = {bal} != closing {closing}")
    # the header's money in leaves out interest on the savings accounts
    intr = round(sum(l["amount"] for l in lines if "Interest" in l["description"] and l["amount"] > 0), 2)
    cr = round(sum(l["amount"] for l in lines if l["amount"] > 0), 2)
    dr = round(sum(l["amount"] for l in lines if l["amount"] < 0), 2)
    if abs(cr - tin) > .005 and abs(cr - intr - tin) > .005 or abs(dr - tout) > .005:
        issue(f, f"money in {cr} / out {dr} != header {tin} / {tout}")
    name = f"ING {next(k for k, v in ING_ACCOUNTS.items() if v == acct)} {pe.isoformat()} - Statement.pdf"
    if f != name:
        issue(f, f"save it as \"{name}\"")
    return dict(file=f, account=acct, kind="PDF", start=ps.isoformat(), end=pe.isoformat(), opening=opening,
                closing=closing, lines=lines)


def wb_rows(path, sheet):
    import openpyxl
    return openpyxl.load_workbook(path, data_only=True)[sheet].iter_rows(values_only=True)


stmts = []
for p in sorted(glob.glob(INBOX + "*")):
    b = os.path.basename(p)
    if re.match(r"\d\d-\d{4}-\d{7}-\d\d_Statement_.*\.pdf$", b) or (b.startswith("ANZ NZ Go ") and b.endswith(".pdf")):
        stmts.append(anz_nz(p))
    elif b.startswith("ANZ Access Advantage") and b.endswith(".pdf"):
        stmts.append(anz_access(p))
    elif b.startswith("ANZ Platinum") and b.endswith(".pdf"):
        stmts.append(anz_platinum(path=p))
    elif b.startswith("ANZ") and b.endswith(".pdf"):
        stmts.append(anz(p))
    elif b.startswith("Kogan") and b.endswith(".pdf"):
        stmts.append(kogan(p))
    elif b.startswith("Kogan") and b.endswith(".csv"):
        stmts.append(kogan_csv(p))
    elif b.startswith("AMEX") and b.endswith(".xlsx"):
        stmts.append(amex(p))
    elif b.startswith("HSBC") and b.endswith(".pdf"):
        stmts.append(hsbc(p))
    elif re.match(r"(ING |Orange_Everyday_|Savings_Maximiser_|Savings_Booster_).*\.pdf$", b):
        stmts.append(ing(p))
stmts = [s for s in stmts if s]
for acc, grp in groupby(sorted(stmts, key=lambda s: (s["account"], s["start"])), key=lambda s: s["account"]):
    g = list(grp)
    for a, b in zip(g, g[1:]):
        ae, bs = dt.date.fromisoformat(a["end"]), dt.date.fromisoformat(b["start"])
        # ANZ NZ ends a period on the month's last business day (weekend, Good Friday, Matariki) and starts the next
        # on the 1st: not a gap when the balances chain
        if acc == "NZGo" and bs.day == 1 and (bs - ae).days <= 4 and abs(a["closing"] - b["opening"]) < .005:
            continue
        if (bs - ae).days != (0 if acc in ("HSBC", "AccessPersonal") else 1):
            issue(b["file"], f"gap/overlap: previous ends {a['end']}, this starts {b['start']}")
        if a["closing"] is not None and abs(a["closing"] - b["opening"]) > .005:
            issue(b["file"], f"opening {b['opening']} != previous closing {a['closing']}")
for s in stmts:
    net = round(sum(l["amount"] for l in s["lines"]), 2)
    print(f"{s['account']:6} {s['start']}..{s['end']} {s['kind']} lines={len(s['lines']):3} "
          f"open={s['opening']} close={s['closing']} net={net}  {s['file']}")
    json.dump(s["lines"], open(os.path.join(OUT, s["file"] + ".json"), "w"), indent=1)
json.dump([{k: v for k, v in s.items() if k != "lines"} | {"count": len(s["lines"])} for s in stmts],
          open(os.path.join(OUT, "_statements.json"), "w"), indent=1)
print("ISSUES:")
print("\n".join(issues) or "none")

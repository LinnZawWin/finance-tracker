# Statement import

Importing bank statements from the Drive inbox, including ANZ New Zealand and Wise. Part of the project rules: read with [../CLAUDE.md](../CLAUDE.md).

## Statement import rules

Files: the owner drops statements in the Google Drive folder `Statements/Inbox`. After a statement is imported
and its balance check passes, move the file to `Statements/Processed` (mid-cycle exports to
`Statements/Processed/Mid-cycle`) and rename it there, so the files are easy to find for manual checks.
A file that fails stays in the inbox. Save the downloaded copy under the same new name before parsing: the
parser reads these names, and the Bank Statement is named after the file (without the extension).

| File | Name in Processed |
|---|---|
| ANZ Plus Everyday | `ANZ Plus <period end> - Everyday x3029 Statement.pdf` |
| ANZ Plus Flex Saver | `ANZ Plus Flex Saver <period end> - Flex Saver x5149 Statement.pdf` |
| ANZ Plus Growth Saver | `ANZ Save <period end> - Growth Saver x3037 Statement.pdf` |
| AMEX | `AMEX <period end>.xlsx` |
| Kogan | `KoganMoneyBlackCard_<yyyymmdd of period end>.pdf` |
| ANZ Platinum credit card | `ANZ Platinum <period end>.pdf` (the bank's download is `ANZ Platinum Credit Card <yyyy mm dd>.pdf`, which can be a day or two off the period end) |
| ANZ NZ Go | `ANZ NZ Go <period end> - Statement.pdf` |
| HSBC Everyday Global | `HSBC <period end> - Everyday Global Statement.pdf` |
| ANZ Access Advantage (personal, classic ANZ) | `ANZ Access Advantage Personal <period end>.pdf` (downloaded as `ANZ Access Advantage Personal <yyyy mm dd>.pdf`) |
| ING Orange Everyday, Savings Maximiser, Savings Booster | `ING <account> <period end> - Statement.pdf`, for example `ING Orange Everyday 2025-06-30 - Statement.pdf` (downloaded as `Orange_Everyday_<account number>_<start>_<end>.pdf`, `Savings_Maximiser_<account number>_<start>_<end>.pdf`) |
| Wise | `Wise <year> (until <Mon>).csv` |
| Wise app statement, one .xlsx per balance (`statement_<balance id>_<CCY>_<start>_<end>.xlsx`, `Mid-cycle` folder) | `Wise <CCY> <start> to <end>.xlsx`; a second balance in the same currency adds ` (balance <id>)` |
| Mid-cycle export (`Mid-cycle` folder) | the same pattern with `<start> to <end>` instead of the period end, for example `AMEX 2026-11-14 to 2026-11-21.xlsx`, `ANZ Plus Flex Saver 2026-10-31 to 2026-11-20 - Flex Saver x5149 Transaction List.pdf` |
| Kogan app CSV export (`Mid-cycle` folder) | `KoganMoneyBlackCard_<yyyymmdd start> to <yyyymmdd end>.csv` |

**Recognising the inbox files** (owner, 2026-12-06): the banks' download names say little, so:
- `Transactions*.csv` (for example `Transactions.csv`) is the **Kogan** mid-cycle (interim) export from the Kogan app.
- `activity*.xlsx` (for example `activity (2).xlsx`) is the **AMEX** current-cycle (interim) export.
- `HSBC <yyyy mm dd>.pdf` (for example `HSBC 2026 11 19.pdf`) is the **HSBC** Everyday Global monthly statement,
  dated its period end.
- `<date> - Flex Saver x5149 Transaction List.pdf` (and the same for the other ANZ Plus accounts) is the ANZ Plus
  "Transaction List" mid-cycle export; name it after its period (`Commencing` to the day before `generated on`).

Dates are `yyyy-mm-dd` and are the period printed on the statement, not the download date.
**Run statement imports from Claude Code on the owner's Windows machine** (owner, 2026-11-27). Google Drive is
mounted there as `G:\My Drive\Statements`: read the files from `G:\My Drive\Statements\Inbox` and, once a statement is
imported and its check passes, rename and move it with PowerShell, for example
`Move-Item -LiteralPath 'G:\My Drive\Statements\Inbox\PaySlip.pdf' -Destination 'G:\My Drive\Statements\Processed\DeltaInsights_2026-11.pdf'`
(mid-cycle exports to `Processed\Mid-cycle`). Check the target name does not exist first. A cloud session can only
reach the files through the Drive connector, which cannot move, rename or delete files it did not create
(`canMoveItemWithinDrive` and `canTrash` are false on files the owner uploads). There, once a statement is imported and
its check passes, **copy** the file into `Statements/Processed` (or `Processed/Mid-cycle`) under its new name with the
connector's `copy_file` (search the folder first so the name does not exist yet; check the copy's size matches), then
remind the owner to delete the inbox originals by hand (owner, 2026-12-03).

1. **Get the real file, not its text.** Use the Drive connector's `download_file_content`: it saves the file to
   disk. Parse PDFs by column position (`pdfplumber`), spreadsheets with `openpyxl` or `csv`. Do not import from
   `read_file_content`: it loses the credit and debit columns. On the owner's Windows machine the Drive folder
   is mounted locally (`G:\My Drive\Statements`), so read the files there. Its Python is ARM64, where
   `pdfplumber` does not install (no `cryptography` wheel): use `pypdf` with `extraction_mode="layout"` and
   take each ANZ line's sign from the running balance change, which checks every line as well.
2. **Preferred format per account**: a spreadsheet export when the bank offers one, otherwise the PDF.
   AMEX: `.xlsx` (lines plus the balance summary), then `.csv` (same lines, no balances), then PDF.
   ANZ Plus offers PDF only.
   **Mid-cycle exports** create a **placeholder** Bank Statement (Notes start with "Interim", balances are
   those of the export). The next export or the final statement whose period overlaps it updates that same
   record (name, period, balances, source type, notes) and adds only the lines it lacks, so the lines stay in
   one statement. Two exports are recognised: the ANZ Plus "Transaction List" PDF (period from "Commencing"
   to the day before "generated on") and the AMEX current-cycle `.xlsx` (its summary has "Total Balance"
   instead of "Statement Balance"; the period starts on the cycle start and ends on the last date in the
   file name). `statement_import.py --include-possible` also creates the possible duplicates, after they are
   checked to be separate charges.
   **Effective vs posted date** (2026-12-03): the ANZ Transaction List dates a line by its posted date, the
   statement by its effective date. `statement_compare.py` treats an existing row dated the line's posted date (same
   amount and description, Bank Reference and Posted Date agreeing where both have them) as that line, and a same-day
   row whose running balance differs (a day's lines in another order) too: `statement_import.py` updates it (Transaction
   Date = effective date, Posted Date, Running Balance, Line Number, Source PDF) instead of creating it again.
   The ANZ NZ file name carries the issue date, which can be a day before the period end: name it after the period
   ("Statementperiod" on the PDF), for example `ANZ NZ Go 2026-11-30 - Statement.pdf` for 1 to 30 Nov.
   When one statement is supplied in several formats, import one and move all of them.
   **Kogan app CSV export** (2026-12-06): the Kogan app now exports `Transactions.csv` (newest first; columns Date,
   Amount, Account Number, Transaction Type, Transaction Details, Category, Merchant Name, Processed On; no balances or
   references). Save it as `KoganMoneyBlackCard_<yyyymmdd start> to <yyyymmdd end>.csv`: start = the day after the last
   final Kogan statement, end = the last "Processed On" date (the parser prints the name it expects).
   `statement_parse.py` reads that last statement from Dataverse (read-only): opening = its closing, closing = opening +
   the lines. It leaves out rows processed on or before that statement's end (they are on it) and **pending** rows (no
   "Processed On": amount and description can still change; a later export or the PDF brings them in). A Kogan PDF is
   dated by processed date too. Line description = Transaction Details in title case (as the PDF prints it), Merchant =
   Merchant Name, Bank Category = Category. It is an interim (kind CSV): it updates the Kogan placeholder it overlaps,
   **replaces the Screenshot rows** with the same date and amount (`statement_compare.compare(..., over_screenshots)`;
   their links stay), and the next PDF finalises its rows (rule 6).
   **Kogan app screenshots** (2026-11-26, only when no CSV export is to hand): Kogan has no export between statements, so a screenshot of the app's
   Transaction history is typed into a lines file (date, description as shown, amount, line number) and an entry in
   `_statements.json` with `"kind": "Screenshot"` and `"interim": true` (period from the day after the last statement
   to the screenshot date, opening = the last closing balance, closing = opening + the new lines).
   `statement_import.py` then creates an Interim placeholder with Source Type and line Source Screenshot, named
   `KoganMoneyBlackCard_<yyyymmdd start> to <yyyymmdd end>`. Only lines not on an earlier statement are typed (a
   line dated before the period that the last PDF did not include is new). The next Kogan PDF updates the placeholder
   and finalises the screenshot lines (rule 6).
3. **Check the totals** against the statement's opening and closing balance before writing anything.
4. Before creating Bank Statement Lines, query the existing lines for that account and date range.
5. A line with the same **Bank Reference** and amount as an existing one is that line, even when its date differs
   (a date corrected by hand). Then compare by **count per (date, amount, description)** and create only the shortfall, because identical
   purchases on one day are real. Use **Bank Reference** when the bank gives one, **Running Balance** or
   **Line Number** otherwise, to separate identical lines.
6. A **PDF or spreadsheet statement is final**: update the matching screenshot rows (description, balance) and
   create only the leftovers.
   **Pending lines** (owner, 2026-12-09): a line still pending in the app is typed with `"pending": true` (Is Pending =
   Yes, view "Pending Lines"). The import that brings the posted line updates that row instead of creating another:
   same amount dated 1 day before to 7 days after the pending date, else the same description in that window (the
   amount changed: a hold or a tip), the closest date first. It sets the final date, amount, description, Posted Date,
   Is Pending = No and the new statement, and keeps the row's links; the dry run lists each as `POSTS`. A pending row
   that matches nothing stays and is reported by the "Pending Lines" view: delete it by hand if the charge was dropped.
7. Flag description or amount differences as **possible duplicates**.
8. Show a summary (new, existing, possible duplicates) **before writing**.
9. Parse with `scripts/statement_parse.py` and `scripts/wise_lines.py`, then compare and write with
   `scripts/statement_import.py` (dry run by default, `--apply` to write). Keep the
   downloaded and parsed files outside the repo.
10. **Then always reconcile, once, at the end of the session.** Processing the inbox is not finished when the lines are written: reconcile
    every Unmatched or Partly Matched bank line (all accounts, not only the new ones) against the Finance
    Transactions as far as the Reconciliation rules below allow, without being asked. Confirm what the
    rules allow, leave the rest Proposed or unmatched, and report what was matched, proposed and left.
    Run `reconcile.py --apply` once after the last import and note batch of the session (or
    `statement_import.py --apply --reconcile` when the import is the session's only task; not in parallel
    sessions, see "Parallel sessions"). It holds the lock `lzw_ReconcileLock`, writes only what the rules allow and recalculates the rollups of
    the rows it matched. Check its output and report it. If it says NOT RUN (another session holds the lock),
    wait and retry as under "Parallel sessions". On its own,
    `python scripts/reconcile.py` is a dry run. It prints counts and the pairs for the owner; every pair is in the
    details file it names (`--verbose` prints them all). Then suggest Payees for
    the linked transactions that have none (Reconciliation rule 7).
11. **Always create FTs for interest credits** (owner, 2026-12-03; no go-ahead needed): every imported "CREDIT INTEREST
    PAID" and "BONUS CREDIT INTEREST PAID" line (ANZ Flex Saver and Growth Saver; ING interest the same way, Payee ING)
    gets an Income FT in the same session: Description "Credit Interest" or "Bonus Credit Interest", Payee ANZ,
    Amount = the line, Mine, Paid From the line's account, Category Interest, dated the line's date, created with
    `create_transactions.py` (amount negative = Income). `reconcile.py` does not confirm them (the line has no word of
    the Payee), so link each to its line with the end-of-session `split_match.py --batch`.

**When each statement is due** (checked 2027-01-01, for "which statement is missing?"): compare the latest statement of every
active account with this. ANZ Plus x3 and ANZ NZ Go: month end. HSBC: the 19th, emailed as a password-protected PDF, also
with no lines. AMEX: the 13th. Kogan: the 19th. ING Orange Everyday: quarter end, available about 19 days later; ING savings accounts: half-year
end (30 Jun, 31 Dec). Delta Insights payslip: payday, about the 25th. Wise: app statement on demand. AustralianSuper: export on demand.

Columns: **Transaction Date** is the purchase date ("Effective Date" on ANZ, "Transaction Date" on Kogan,
"Date" on AMEX). **Posted Date** is the date the bank processed it. **Card Holder** is the card member on AMEX
(a name other than the owner's = supplementary card; those lines are imported like the others).
**Fee Amount** and **Bank Category** come from Wise. **Bank Reference**: the ANZ receipt number (`#123456`),
the AMEX Reference, the Wise ID. **Line Number** is the order in the statement, oldest first.
Kogan statements imported: every one from the first (account opened 17 Feb 2024, opening 0) to the latest, with no
period or balance gap (checked 2026-12-09). The 106 lines of Feb 2024 to Sep 2025 (imported 2026-12-09) have no FTs and were left
unreconciled (owner: old statements). **Two Kogan PDF layouts**: the statements to Feb 2025 (issued by Citi) print
"Statement Period dd/mm/yy - dd/mm/yy", one date per line ("Mon dd", no year: the transaction date, no posted date), a
Reference Number (stored as Bank Reference), amounts "$x cr|dr", and only Opening and Closing Balance (owed printed
without "Dr"); a foreign line is followed by "Foreign Amount <currency> <amount>" and "AUD x includes International
Transaction fee AUD y" (Original Amount and Currency, Fee Amount, Notes). `statement_parse.py` reads both; rate-change
notices without an amount are skipped. A statement without lines (20 Aug to 19 Sep 2025) is still created.
ANZ Plus Everyday statements imported: every one from the first (account opened 13 Dec 2023, opening 0) to 31 Dec 2026,
37 statements (closing 0), with no period or balance gap (checked 2026-12-09: opening = previous closing, periods join, every line's
running balance chains). The 2,409 lines of Dec 2023 to Mar 2026 (imported 2026-12-09) have no FTs and were left
unreconciled (owner: old statements). The statements to Dec 2024 were downloaded as `ANZ Plus <yyyy-mm>.pdf`; they were
renamed to the usual name by the period end printed on them (not always the month's last day, for example 2024-03-28).
ANZ Plus Growth Saver ("ANZ Save") statements imported: every one from the first (account opened 13 Dec 2023, opening 0)
to 31 Dec 2026, 37 statements, 257 lines, with no period or balance gap (checked 2026-12-09). The first line is 8 Oct 2024
(Dec 2023 to Sep 2024 have no lines and are created empty). The 151 lines of Oct 2024 to Mar 2026 (imported 2026-12-09)
have no FTs apart from their 30 interest credits (Interest FTs created and linked 2026-12-09, owner) and were left
unreconciled (owner: old statements). The statements to
Dec 2024 were downloaded as `ANZ Save <yyyy-mm>.pdf` and renamed by the period end printed on them.
ANZ Access Advantage Personal statements imported (2026-12-09): Bank Account "ANZ Access Advantage Personal" (short
name `AccessPersonal`, Everyday, 014274-653423393), the classic ANZ account the Paxus salary was paid into before ANZ
Plus. All 3 statements from the first (8 Nov 2023, account opened, opening 0) to 28 Mar 2024 (closing 0), 70 lines, no
period or balance gap. The account is closed (owner, 2026-12-14; Bank Account set Inactive), so no statement follows 28 Mar 2024. No FTs; left unreconciled (owner: old statements).
`anz_access()` in `statement_parse.py` reads the layout with pdfplumber: the empty column is printed as the word "blank",
a zero balance is not printed, year rows ("2024 blank") sit between the lines, consecutive periods share their boundary
day (0-day step, like HSBC), "EFFECTIVE DATE" gives Transaction Date (the row date is Posted Date), "<amount> NZD INC O/S
FEE $x" gives Original Amount, Currency and Fee, and the 6-digit payment or transfer number is the Bank Reference. It
checks every running balance, the closing balance and the header's Total Deposits and Total Withdrawals.
The Everyday "PAYMENT TO ANZ ACCESS ADVANTAGE" lines go to either this account or the joint account 014010 654872334:
the six of 2 Jan to 5 Feb 2024 (2,000, 14, 20, 26.20, 2,736.80, 2,000) are transfers to this one ("PAYMENT FROM LINN
ZAW WIN" here); the rest go to the joint account. When reconciled, pair those six as Transfers, not Support Payments.
ANZ Platinum statements imported (2026-12-09): Bank Account "ANZ Platinum Credit Card" (short name `Platinum`, Credit
Card, account number ending 4961), all 24 from the first (19 Feb to 17 Mar 2024, opening 0) to 19 Jan to 16 Feb 2026
(closing 0), 1,006 lines, no period or balance gap. The card is closed (owner, 2026-12-14; Bank Account set Inactive), so no statement follows 16 Feb 2026. No FTs; left unreconciled (owner: old statements). The PDF prints a
processed date, a transaction date (Transaction Date; the processed date is Posted Date), the card used (Notes "Card 4979"
or "Card 4961"), the amount with "CR" for credits and the running balance (owed positive, "CR" in credit; stored signed
like the bank). A foreign line is followed by "<amount> <currency>" (Original Amount and Currency) and an "INCL OVERSEAS
TXN FEE x AUD" row with no amount (Fee Amount, Notes), which can start the next page. Some PDFs have a blank page that
pypdf cannot read; `pdf_text()` skips it. `ANZ Platinum Credit Card 2026 01 06.csv` was an app export of 8 Dec 2025 to
2 Jan 2026 whose 7 rows are all on the PDFs: not imported, moved to `Processed/Mid-cycle`.
ANZ Plus Flex Saver statements imported: every one from the first (account opened 6 Nov 2024, opening 0) to 31 Dec 2026,
26 statements, with no period or balance gap (checked 2026-12-09: opening =
previous closing, periods join, every line's running balance chains; 297 lines to 11 Dec 2026, no Bank Reference twice). The 67 lines of
Nov 2024 to Mar 2026 (imported 2026-12-09) have no FTs and were left unreconciled (owner: old statements), except their 17
"CREDIT INTEREST PAID" lines: Interest FTs created and linked 2026-12-09 (owner; rule 11 applies to old statements too). A mid-cycle Transaction List
keeps its own line numbers and running balances (posted-date order) when the final statement finds its rows as existing:
9 rows of the 30 Nov 2026 statement were corrected to the PDF's by hand on 2026-12-09, and 3 rows of 7 Dec 2026 on 2027-01-01. Check the chain after a final
statement replaces a placeholder.
ING statements imported (2026-12-11): `ing()` in `statement_parse.py` reads them with pdfplumber (description =
"<type> - Receipt <n>" plus the detail rows, Bank Reference = the receipt number, a card purchase's "Date dd/mm/yy" =
Transaction Date and the row date = Posted Date, "Foreign currency amount" = Original Amount; checks every running
balance, the closing balance and the header totals, whose "money in" leaves out savings interest). Orange Everyday: every
statement from the first (account opened 8 Apr 2025, opening 0) to 30 Sep 2026 plus the 1 Oct to 21 Nov 2026 Interim, no
period or balance gap (Jan to Sep 2026 have no lines). Savings Maximiser: from the first (opened 14 Apr 2025, opening 0) to
30 Jun 2026; **Jul to Dec 2026 has no statement yet**. Savings Booster: opened 8 Oct 2026 (owner), the Interim from then to
21 Nov 2026 (its period start was corrected from 1 Jul to 8 Oct). The 34 lines of Apr to Dec 2025 have no FTs and were
left unreconciled (owner: old statements), except the 2 Maximiser "Credit Bonus Interest" lines: Interest FTs (Payee
ING) created and linked.
AMEX statements imported: from the first one (14 Oct to 13 Nov 2025, previous balance 0) to 13 Dec 2026. The 860 lines of
Oct 2025 to Mar 2026 (imported 2026-12-09) have no FTs and were left unreconciled (owner: old statements).
AMEX `.xlsx` totals: the "Transaction Summary" sheet (Previous Balance, Payments & Credits, Charges &
Adjustments, Statement Balance); Opening / Closing Balance are stored signed like the bank (owed = negative).

ANZ New Zealand (2026-11-21): Bank Account "ANZ NZ Go" (`NZGo`, bank "ANZ New Zealand", Account Currency
NZD). PDF named `<account number>_Statement_<date>.pdf` by the bank (`ANZ NZ Go <period end> - Statement.pdf` once processed; the parser reads both); pypdf gives no text, so the parser uses pdfplumber.
The account stays in NZD: statements and lines have row currency NZD, Amount and balances in NZD as printed,
Original Amount / Currency = the same NZD amount. Transaction Date = "Orig date" under Visa lines, else the
statement date. `statement_import.py` sets the currency per account (`CURRENCY`). Statements imported: 19 Aug 2022 (the account's
first, opening 0) to Nov 2026, 52 in all; the balances chain with no break (checked 2026-12-11). The 45 statements to
30 Apr 2026 (526 lines, imported 2026-12-11) have no FTs and were left unreconciled (owner: old statements); the account
has no interest lines. (The parser checks a renamed `ANZ NZ Go ...` file before the ANZ Plus prefix.)
The first statement prints "Statementperiod START - 19 Aug 2022": the parser takes its start from its first line.
ANZ NZ ends a period on the month's last business day (a weekend, Good Friday 2024-03-29, Matariki 2024-06-28) and
starts the next on the 1st, so the parser does not report that as a gap when the balances chain.
A Finance Transaction paid from ANZ NZ Go stays AUD like every other: Amount = NZD / the platform NZD rate
(1.2273), rounded to cents, Original Amount / Currency = the NZD amount, Notes say the rate. The match is written
in NZD (row currency NZD, Allocated Amount = the line amount) and the rollup converts it back at the same rate,
so the difference is 0. `reconcile.py` finds no candidate for these (AUD Amount against an NZD line): link them
by hand (Method Manual) and check the difference after the rollup. `split_match.py` compares the NZD line with the AUD
Amount, so it reports a false difference and sets Partly Reconciled: set Reconciled by hand when the rollup gives 0.

HSBC (2026-12-09): Bank Account **HSBC Everyday Global** (short name `HSBC`, bank "HSBC", Everyday, AUD), opened
19 May 2025 (first statement opening 0). `statement_parse.py` reads the PDF with pdfplumber by column position
(Debits / Credits / Balance) and checks the running balance at every printed balance, the "Transaction Total" and the
"Transaction Number" rows; it needs no Dataverse sign-in. Periods are printed "from <start> to <end>" and share the
boundary day with the previous statement (19 Jun to 18 Jul, 18 Jul to 19 Aug), so a 0-day step is not a gap for HSBC; the
first statement prints only its end, so its start is its first line (19 May 2025). From Sep 2025 the statement also lists
empty sub-accounts in CAD, CNY, EUR, GBP, HKD, JPY, NZD, SGD and USD: only the AUD section is imported, and the parser
reports a foreign section with transactions. Lines: every purchase earns a separate **2% cashback** credit line
("<ddMONyy> <code> <time> <merchant> 2% Cashback - Enjoy ..."); "RTP" lines are PayID / Osko transfers, with Bank
Reference = the end-to-end id (`ANZBAU3L...`, `HKBAAU2S...`). Transaction Date = the date in the details (RTP
`19MAY2025 09:34:56`, cashback `20MAY25`); an EFTPOS purchase takes the date of the cashback line with the same 6-digit
code; else the statement date. Posted Date = the statement date. A statement with no lines is still created, so the
periods have no gap. Statements imported: 19 May 2025 to 19 Nov 2026 (18, 1,125 lines). The balance was emptied on
6 Mar 2026 (closing 0 from the 19 Mar 2026 statement on) and Apr to Nov 2026 have no lines. The lines have no FTs and were
left unreconciled (owner: old statements).

Wise (owner's rules, 2026-11-20; one account per balance since 2026-12-10). The export is a transaction list, not a
statement, covering every balance:
- **Accounts** (owner, 2026-12-10): "Wise" is the AUD balance; each foreign balance has its own Bank Account in that
  currency, like ANZ NZ Go: "Wise NZD", "Wise SGD", "Wise THB", "Wise USD", "Wise CAD", "Wise CNY", "Wise EUR",
  "Wise JPY", "Wise GBP", "Wise IDR" (added 2026-12-12 for the Bali hotel refund) (short names `Wise<CCY>`, Account Currency set; add one with that pattern when a new balance
  appears, and the currency to `WISE_CCY` in `statement_import.py`). Lines and statements there are in that currency;
  no AUD is estimated on the line. Each account's lines add up to its balance (8 Dec 2026: Wise 13.91 AUD, every
  foreign balance 0; the app showed 13.97 on 10 Dec: the 0.06 was Interest returns, see below).
- One Bank Statement per account and year: "Wise <year>" and "Wise <CCY> <year>", period 1 Jan to 31 Dec, no
  balances. Each month the owner uploads a newer full-year export; compare it against the existing lines and create
  only the new ones.
- `wise_lines.py "<csv>" <out>/Wise<year>.json --rates <every other year's export>` writes the AUD lines to that file
  and each foreign balance's to `Wise<CCY><year>.json`; `statement_import.py <out>` takes them all. Always pass every
  other year's export with `--rates` (rates for the AUD estimates and the balance replay need the whole history).
- **A payment**: a line in the balance it came from, Amount = source amount + fee (negative), Fee Amount = the fee,
  Original Amount / Currency = the target (merchant) amount and currency; on a foreign account always (also when the
  merchant's currency is the balance's), so `reconcile.py` pairs it with an FT on its foreign amount. A payment split
  across balances (the CSV repeats its ID) is one line in each, same Bank Reference; Notes list the parts.
- **Money in** (received, money added, card refunds): a line in the target balance. Money added in another currency
  (AUD from an ANZ account straight into a foreign balance) has Original Amount = what left the bank, fee included, in
  AUD: `reconcile.py` pairs it as a transfer with that bank line on the AUD.
- **Card refunds** (ID `CARD_TRANSACTION-...`, Direction IN, Status REFUNDED): money a merchant paid back, imported as
  "Refund from <merchant>". Other REFUNDED rows and CANCELLED rows are skipped.
- **Conversions** (Direction NEUTRAL): "Converted to <CCY>" out of one balance and "Converted from <CCY>" into the other,
  same Bank Reference, Bank Category "Conversion", each with the other side as Original Amount / Currency; paired as a
  Transfer (Status Transfer, Transfer Counterpart both ways) after the import (29 pairs so far; pair new ones the same
  way by Bank Reference). A move within one currency (to a jar) is skipped.
- **Transfers paid straight from a bank**: the export has the transfer but no "money added" row. The script replays every
  balance over all the exports; a TRANSFER out that takes its balance below zero, with no money in within 2 days, was
  bank-funded and gets a pay-in line `<ID>-PAYIN` "Money added from bank for transfer to <name>" in the same balance
  (21 so far: NZD and SGD in 2021 to 2024, AUD from Mar to Nov 2024).
- **AUD estimate for an FT**: a foreign line's Notes say "About <x> AUD at <rate> <CCY>/AUD (...)": the rate of the last
  AUD-to-that-currency conversion before it (effective, fee included); without one the first later conversion, then
  the rate of a card payment between AUD and that currency, then a cross rate through another conversion; a year
  with none takes it from the other years' exports. An FT entered from an old foreign line uses that AUD as Amount and
  the line's foreign amount as Original Amount.
- Statements imported: 2021 to 2025 (2026-12-09, from `Wise <year>.csv` in Processed, a full-year export named after
  the year only) and 2026 to 8 Dec 2026 (`Processed/Mid-cycle/Wise 2026 (until Dec).csv`; the app exports it as
  `transaction-history.csv`). The account opened with the first row, 14 Oct 2021; no rows from 29 Aug 2022 to 23 Aug
  2023 (no travel in COVID lockdown, owner). The 2021 to 2025 lines have no FTs (owner: FTs will be created from
  them later). Completeness is checked by Wise ID.
- Original currencies FJD, VND, CZK and TWD were added to Dataverse for these lines (rate = the Wise rate of the last
  row in that currency); see "Environment" in `CLAUDE.md` for the currency list.
- A transaction hidden in the Wise app is missing from the export: enter it by hand with Bank Reference
  `TRANSFER-<transaction number>` (or the ID the CSV would give), so the next export finds it and does not
  create it again. 28 Oct 2026 "Money added" +100 (TRANSFER-2457903123) was entered this way; the Dec 2026 export
  has it and matched it.
- **Interest** (owner, 2026-12-10): the AUD balance is held in Wise Interest (a cash fund). Returns are added to the
  balance every working day but **never appear in the export**. One line per month, dated the **1st of that month**
  (owner, 2026-12-14; until then the 1st of the next month). The current month's line holds the returns to date: at
  each tally raise its Amount and its FT's Amount to the month's figure so far:
  "Wise Interest <Month>", Merchant Wise, Bank Category Interest, typed as a Screenshot entry into "Wise <year>"
  (`_statements.json` kind Screenshot with `wise_year`; the lines file name must not start with `Wise`), plus an Income
  FT (Payee Wise, Category Interest, Mine, Paid From Wise, same date and description) linked with `split_match.py`.
  **Every time a Wise export is uploaded, ask the owner for the latest AUD balance and a screenshot of the app's
  Interest overview (Monthly, and Total returns)** and check: sum of the Wise lines (pending ones included) + any
  interest not yet entered = the app balance. Entered so far: Oct 2026 0.02 (1 Oct; worked out from total 0.06 on
  10 Dec), Nov 2026 0.03 (1 Nov), Dec 2026 0.01 (1 Dec, entered 14 Dec) and 0.18 (a second "Wise Interest December" line and FT dated 15 Dec, at the
  owner's ask on 15 Dec: "add 18 cents interest with today date"; December returns 0.19 to 15 Dec), and 0.11 (a third line and FT dated 16 Dec, at the owner's ask on 17 Dec: December returns 0.30, "add any
  missing ones with yesterday date"; Wise balance 96.19 matched the app), and 0.04, 0.17, 0.29 and 0.05
  (read by the owner in the app on 18, 21, 22 and 24 Dec; all dated 1 Dec by the rule, the first three moved there on 24 Dec): December 0.85 to 24 Dec; the app showed 0.90 and then 0.85 again on 26 Dec, so December was still 0.85 to 26 Dec; 0.68 added on
  30 Dec (dated 1 Dec, the owner read 1.53 in the app): December 1.53 to 30 Dec, Wise 128.10 matched; that line raised to 0.69 on 31 Dec
  (the owner read 1.54), which leaves Wise 192.24 against 192.28 available: 0.04 open. Total returns to 10 Dec 2026: 0.06.
- Pending lines from an app screenshot go into "Wise <year>" the same way (kind Screenshot, `"pending": true`): two on
  10 Dec 2026 (a money added +500 and a card payment -25.58); the next export posts them. A top-up the owner reports
  before the export (17 Dec 2026: A$1,000 from Flex, "Money added from <owner>", no reference) is typed in the same way.
- **Wise app statements** (preferred format since 2026-12-13): the app's Statements export gives one .xlsx per balance
  (sheet "All transactions", plus a .zip of them all), for any date range. `wise_app_lines.py <out> <xlsx> ...` writes
  `Wise<year>.json` / `Wise<CCY><year>.json` for `statement_import.py` as above. Better than the CSV: a **Running
  Balance** on every row (checked row by row, kept on the line), the fee already in Amount, the same IDs (`CARD-<n>` is
  written `CARD_TRANSACTION-<n>`, so lines from a CSV are found again) and no zero-amount card checks. It lacks the CSV's
  Category and Wise's cleaned merchant name (the script shortens the terminal name: city and store code dropped, known
  merchants such as Agoda, AirAsia, Gojek named), and has no conversion pairs or bank-funded transfers to replay (none
  so far; check the script handles a "Converted" row the first time one appears). Card rows with one ID that net to 0
  in a balance (card checks of 1,000 IDR, a reversed Gojek charge), zero rows and jar moves are skipped; a card payment adjusted later (tip, final amount) has several rows with its ID in one balance and becomes one line, as in the CSV. A dry run of the whole history against Dataverse finds every line (0 new). The running balance excludes Wise
  Interest returns, so the sum of the Wise lines = the last running balance + the interest lines. A refund paid back at
  the original charge's rate: `--rate IDR=12043.569611` gives the AUD estimate in Notes.
  Imported 2026-12-13: 1 to 13 Dec 2026 (7 new AUD lines, the two pending screenshot lines of 10 Dec posted with their
  IDs, 6 Wise IDR lines incl. the Agoda refund +1,645,871 IDR; balances Wise 1,409.90 + 0.05 interest, Wise IDR 0).
  **Full-history check** (2026-12-13, app statements 15 Oct 2021 to 13 Dec 2026 in `Processed/Wise app statements
  2021-10-15 to 2026-12-13.zip`): every Dataverse Wise line matches an app row by ID and amount, except the 21
  bank-funded transfers and their -PAYIN lines (the app leaves them out: they never touched a balance; they net to 0)
  and 11 zero-amount card checks from the CSV. The CSV dated rows in UTC, the app in Sydney time (money added on the
  day it arrived): the 315 lines that differed were moved to the app's date (owner, 2026-12-13; old dates in the project
  files, `wise/wise-line-dates-before-2026-12-13.csv`). **Wise line dates are the app's (Sydney) dates**; `wise_lines.py`
  still gives UTC dates, so prefer the app statements.
  Two AUD and two USD balances exist (ids 70028347 and 132415653 AUD, 69796207 and 132414601 USD); the second of each
  is a jar (only "Moved ... AUD/USD" rows, skipped like the CSV's moves within one currency) and is not a Bank Account.
  **Running and closing balances** (backfilled 2026-12-15 from that zip): every Wise line that has an app row carries
  its Running Balance (`lzw_runningbalance`, the balance right after that row; a merged card payment carries its last
  row's). Lines without one: the bank-funded transfers and -PAYIN lines, the zero-amount CSV card checks and the hand-typed
  Interest lines. Each yearly Wise statement of a **finished year** has a Closing Balance = the main balance's running
  balance after its last app row dated on or before 31 Dec (rows the import skips, such as a reversed card check, count).
  It equals the sum of the account's lines to that date. **Leave the current year's statement without a Closing
  Balance** until the year ends: the web page and `balance.py` take a statement's period end as the starting point and
  read only lines after it, so a 31 Dec closing balance set during the year would hide the year's lines. At the first
  import of a new year, set the previous year's closing balances the same way. No interest before Oct 2026, so the
  closed years need no interest added; from 2026 on, the AUD closing balance = running balance + the Interest lines to
  that date. Jar balances are not included (jars were empty at every year end so far).
- **Wise connector** (owner, 2026-12-17): the claude.ai Wise MCP connector (read-only) lists the last 90 days of
  activity and the live balances. Use it between app statements, after Wise FTs have been entered through Claude.
  **Run it without being asked** (owner, 2026-12-17: "sync wise automatically when FT with Wise is created in Claude
  code"): whenever a session creates FTs paid from Wise or a Wise `<CCY>` balance (`create_transactions.py --apply`
  prints a `NEXT: sync Wise` line for it, and FTs created by hand count too), sync once at the end of the batch, before
  the session's reconcile, and report the tally. Only a session that has the Wise connector can do it (claude.ai
  sessions, including project threads, with the Wise MCP connector on); without it, say so and leave the sync to the
  next session that has it. More than 90 days since the last imported Wise line: the connector cannot reach back that
  far, so ask for a Wise app statement instead.
  1. `wise_list_activities` (`since` = the last imported Wise line's time, `size` 100, every page)
     and save each response as a JSON file outside the repo; `wise_list_multi_currency_accounts` for the AUD balance's
     `availableAmount` and `reservedAmount`.
  2. `python scripts/wise_mcp_lines.py <out> <page>.json ... --after <Wise ID of the last imported line>` writes
     `mcp_wise.json` and `_statements.json` (kind Screenshot into "Wise <year>"); then `statement_import.py <out>` as
     usual. Bank Reference = the Wise ID (`CARD_TRANSACTION-<id>`, `TRANSFER-<id>`), Sydney dates, Amount = the AUD
     charged with the fee, Original Amount = the merchant amount. "Pending" and "Pre-authorised" payments are typed
     pending; declined and cancelled ones and card checks are skipped. A typed top-up without a reference is posted by
     the connector's line (same date, amount and description) and gets its reference. Anything that may touch a
     foreign balance (a refund in another currency, a conversion, a transfer out) is reported, not written.
     `visibleOn` can be hours ahead on a pending payment (22 Dec 2026), so `--after` may skip newer ones: check that every
     payment not yet imported (by Wise ID) is in the output, else pass only the new activities without `--after`.
     Two different Wise IDs are always two payments, so a new trip never posts another pending one (`statement_compare.py`,
     2026-12-28). Include the activities of lines still pending in Dataverse too: once settled, the dry run lists them as
     `POSTS` and Is Pending goes off. When a settled amount differs, also change the line's match and the FT by hand.
     An outgoing transfer paid from the AUD balance (28 Dec 2026, an onsen paid by transfer) is reported by the script: add
     its line to `mcp_wise.json` by hand (Amount = the AUD with the fee) once the tally shows that no foreign balance paid.
     **Lines over two years** (1 Jan 2027): the script reports `lines span [...]` and puts them all in the older year. Split
     `mcp_wise.json` by hand into one folder per year, each with its own `_statements.json` (`start`, `end`, `wise_year`), and
     import each. "Wise 2027" was created this way; "Wise 2026" still needs its Closing Balance, from the app statement that
     covers 31 Dec (see "Running and closing balances").
  3. Reconcile as usual, then tally: `balance.py Wise` must equal `availableAmount` (Wise's available balance is after
     the holds, and the pending lines are counted). A difference of a few cents is interest not entered yet: report the
     month's Interest lines in Dataverse and the difference, and create the line only after the owner checks the app.
  4. The next app statement finalises each line by Wise ID (statement_compare rule 0: running balance, the app's date
     and description, Source CSV, Is Pending off). A pre-authorisation whose amount changed posts by description.
  The connector has no interest, dividend or Assets payouts (checked 2026-12-17), no running balance and no fee split.
  First run 2026-12-17: 39 lines for 13 to 17 Dec (35 settled, 3 pending), 37 matched by `reconcile.py`, the ATM
  withdrawal split to its transfer and ATM Fee FTs; Wise 946.01 matched the app.
- Foreign cash spends (owner, 2026-11-28): the owner keeps them in the notes and they are entered as Finance
  Transactions in the same Claude Code session as the Wise import (not through the web page).

## AustralianSuper and payslips (2026-11-27)

Two Bank Accounts that are not banks, Account Type **Super** and **Employer** (options added 2026-11-27):

- **AustralianSuper** (short name `Super;AustralianSuper`, account key `Super`). Source: the portal's
  "MemberTransactions" CSV, one per financial year (`AustralianSuper.MemberTransactions.<start>__<end>.<member>.csv`)
  and one for the year so far (`...Current-statement.<member>.csv`). `scripts/super_lines.py <out> <csv> ...`
  writes the lines and `_statements.json`; then `statement_import.py` as for a bank.
  - One Bank Statement per financial year, "AustralianSuper <period end>"; the current year is an Interim placeholder
    "AustralianSuper <1 Jul> to <last date>", updated by the next Current-statement export and finalised by the year's CSV.
  - The CSV has no balances: opening = the previous closing (first statement 0, the account opened 7 Nov 2023),
    closing = opening + the lines. Check every closing against the annual statement (FY24 10,552.34, FY25 19,665.06,
    FY26 21,686.63, all exact) and the current one against the app: the app's estimated balance also counts
    **estimated returns**, which are not a transaction until they are credited (at 30 June or a switch), so
    app estimate = closing + estimated returns (28 Nov 2026: 23,160.78 - 243.95 = 22,916.83).
  - Line: Description "<Title> - <Description>" (for example "Insurance - Premium - Death",
    "Contribution - Employer - Delta Insights Pty Ltd"), Bank Category = the CSV Category (CONTRIBUTIONS, FEES,
    INSURANCE, GOVERNMENT_TAXES, INVESTMENTS), Notes = a contribution's payment period, Line Number = the order in the file.
  - Super is locked in the fund until preservation age, so nothing inside the fund is a Finance Transaction (owner,
    2026-11-27): fees, insurance, contributions tax, tax benefits and returns are Status **Ignored** (no script sets it: after
    `statement_import.py --apply`, set every new line other than a contribution to Ignored by hand),
    and the fund's money shows only as this account's balance. Leave accounts of type Super and Employer out of any
    cash forecast or "available money" figure.
  - A **voluntary contribution** from a bank account: an Expense FT, Category **Investment**, Paid From that account,
    matched to the bank line; the "Contribution - Personal" line on AustralianSuper is Ignored (linking it too would
    count the money twice). For a tax deduction set Claim Type Income Tax, Pending. The 6 Feb 2026 $10 contribution is
    before the bank history: Ignored, no FT.
  - An employer contribution is a transfer from the employer account: Transfer Counterpart = the payslip's
    "Superannuation paid" line (set by hand, the dates are days apart). Paxus contributions (Dec 2023 to Oct 2024) are Transfers from the Paxus account
    (see "Paxus pay advices").
- **Delta Insights** (`DeltaInsights`), a clearing account: one Bank Statement per payslip, named after the file
  (`DeltaInsights_<yyyy-mm>`), opening and closing 0, every line dated the Payment Date.
  `scripts/payslip_lines.py <out> <pdf> ...` reads the payslip and checks its totals. Lines and their links:

  | Line | Sign | Linked to |
  |---|---|---|
  | `Salary & Wages - <item> <hours> x <rate>` (one per earnings item), Bank Category "Gross income" | + | FT "Salary" (Income, **net pay**, Salary (category), Paid From Delta Insights) |
  | `Tax - PAYG`, Bank Category "Income tax" | - | the same Salary FT |
  | `Superannuation - SGC - AustralianSuper ...`, Bank Category "Employer super" | + | none: Status **Ignored** (the employer's contribution is locked in the fund) |
  | `Superannuation paid - SGC - AustralianSuper ...` | - | Transfer Counterpart: the AustralianSuper "Contribution - Employer" line |
  | `Net pay - <bank account> Salary` | - | Transfer Counterpart: the Everyday "ANZ INTERNET BANKING TRANSFER SALARY DELTA INSIGHTS P" line |

  So the Salary FT is the **net**, like a split bill: Amount = gross less PAYG = Actual Amount (owner, 2026-11-27; there
  are no "Income Tax withheld" or "Employer super" FTs). The Everyday salary line is a **Transfer**, not matched to a
  Finance Transaction (linking the Salary FT to both the payslip and the bank line would count it twice in Actual
  Amount). Gross income and tax come from the Delta Insights lines by Bank Category. The payslip date and the bank date are the same day.
  Payslips processed: Sep, Oct and Nov 2026. The Everyday "ANZ INTERNET BANKING TRANSFER <yyyymm01> DELTA INSIGHTS P" lines
  (8 Apr to 7 Oct 2026) keep their Salary FTs matched to the bank line until their payslips arrive. The December 2026 salary (24 Dec, 11,231.33) was paid into
  **Growth Saver** and moved to Flex the same day: its Salary FT is Paid From Savings and matched to that line until the Dec payslip arrives. The Nov payslip's
  "Superannuation paid" line is paired with the 2 Dec contribution (2026-12-08). After each super import, rerun
  `payslip_link.py --apply` to pair the latest payslip's super line.
  In Processed the files keep their names (`DeltaInsights_<yyyy-mm>.pdf`; super CSVs as downloaded).
- **Leave check** (owner, 2026-11-28): before linking a Delta Insights payslip, read the owner's Google Calendar
  **"Leave"** (find its id with `list_calendars`; do not commit it) for the pay period. One all-day event per Xero leave
  request, titled `<Leave Type> - <Description>` as in Xero ("Annual Leave - China Trip", "Leave Without Pay - Thailand
  Trip"); the end date is exclusive. Salary is annual / 12: a full month is **176 hours** whatever its weekdays, at
  $104.1667 an hour (220,000 a year). Then check:
  - paid hours (Ordinary + every leave item) = 176 - 8 x each weekday of "Leave Without Pay" in the period;
  - the payslip's Annual Leave hours = 8 x the weekdays of "Annual Leave" events in the period;
  - gross = paid hours x 104.1667, rounded to the cent (Oct 2026: 152 x 104.1667 = 15,833.34).
  Raise any mismatch with the owner in that session before `payslip_link.py --apply`; do not link it until they answer.
  A month the owner started or left part way (Sep 2026: 64 hours) is pro-rated and not checked this way.

## Paxus pay advices (Nov 2023 to Sep 2024)

The owner was a Paxus contractor placed at Brisbane City Council; Paxus issued a weekly "Pay Advice" PDF
(`Payslip - <name> <yyyymm> <dd_mm_yyyy>-<dd_mm_yyyy>.pdf`). Bank Account **Paxus** (Account Type Employer, short name
`Paxus`, AUD), a clearing account like Delta Insights. Save each download as `Paxus_<payment date yyyy-mm-dd>.pdf`
(the Payment Date printed on it), then `payslip_lines.py <out> <pdf> ...` and `statement_import.py <out> --apply`
and `payslip_link.py --apply`.

| Statement | Line | Sign | Linked to |
|---|---|---|---|
| `Paxus_<payment date>` (one per pay advice, dated the Payment Date, period = the week to the item date) | `Salary & Wages - Brisbane City Council Standard <hours> x <rate>`, Bank Category "Gross income" | + | FT "Salary" (**net**, as for Delta Insights) |
| | `Tax - PAYG`, Bank Category "Income tax" | - | the same Salary FT |
| | `Superannuation - Australian Super`, Bank Category "Employer super" | + | none: Status Ignored |
| | `Net pay - bank` | - | the Everyday "PAY/SALARY FROM PAXUS AUSTRALIA" line (imported 2026-12-09, 35 lines from 22 Dec 2023); not paired yet (outstanding item 20) |
| `Paxus_Super_<yyyy-mm>` (dated the AustralianSuper contribution) | `Superannuation paid - Australian Super <yyyy-mm>` | - | Transfer Counterpart: the AustralianSuper "Contribution - Employer - PAXUS AUSTRALIA PTY LIMITED" line whose Notes give that payment period |

- Paxus paid super **monthly**: one contribution for the pay advices paid in a calendar month (the advice's "Period TD"
  is the month to date). So the pay advices have no "Superannuation paid" line; the month's payment is its own statement.
- Each advice's super line is the rise in Period TD since the month's previous advice, not the printed Super column,
  which is rounded (537.50 printed, 537.51 counted; the line Notes say so). Then every month adds up to its
  contribution exactly; `payslip_lines.py` stops if one does not.
- Balances are chained in date order (opening = the previous closing), so the account balance is the super earned
  and not yet paid; it is 0 after the last contribution (22 Oct 2024).
- 40 pay advices: paid 20 Nov 2023 to 16 Sep 2024. No pay on 8 and 15 Jan, 25 Mar and 1 Apr 2024 (no work those weeks:
  the month-to-date figures leave no gap).

## Contract invoices (Delta Insights, Sep 2024 to Sep 2026)

Before the payslips (from 25 Sep 2026) the owner invoiced Delta Insights as a contractor. Source: the "Salary" sheet of
the owner's Fiscal Planner (Google Sheets), one row per invoice month. Download it as CSV (or read it with the Sheets
connector and write a CSV with the same headers) and write the payments file by hand, both outside the repo:
`{"gst": {"<quarter's last month>": "<paid date>"}, "tax": [{"fy", "from", "to", "paid", "amount"}],
"owed": {"gst": "<due>", "tax": "<due>"}}`. Then `contract_lines.py <out> <csv> <payments>`,
`statement_import.py <out> --apply` and `contract_link.py <payments> --apply`.

The Delta Insights account is the clearing account, as for payslips, but its balance is **what is still owed to the
ATO**:

| Statement | Line | Sign | Linked to |
|---|---|---|---|
| `DeltaInsights_Invoice_<yyyy-mm>` (dated Paid On) | `Invoice - <m> - <days> days, <net> + GST <gst>`, Bank Category "Gross income" | + Total incl GST | FT "Salary" (Income, **net**, Salary (category), Paid From Delta Insights) |
| | `GST - <m>`, Bank Category "GST" | - | the month's Salary FT |
| | `Income Tax - <m>`, Bank Category "Income tax" | - | the month's Salary FT (Notes name the year, or "Est. Tax" while owed) |
| | `Paid to bank - <m>` | - | Transfer Counterpart: the Everyday "ANZ INTERNET BANKING TRANSFER <yyyymm01> DELTA INSIGHTS P" line (Apr to Oct 2026 only; earlier months stay Unmatched, owner) |
| `DeltaInsights_ATO_<date>` | `GST paid - <first>..<last month>` | + BAS amount (whole dollars) | Transfer Counterpart: the Flex Saver BPAY TO TAX OFFICE line (Apr 2026 on) |
| | `GST rounding - <...>`, Bank Category "GST" | + cents | the Salary FT of the quarter's last month |
| | `Income tax paid - <fy>` | + | Transfer Counterpart: the AMEX ATO line (FY2026) |

- **Net only** (owner, 2026-11-27): the Salary FT's Amount = Total incl GST less the month's GST and income tax (plus a
  quarter's GST rounding on its last month), matched to those lines, so Actual Amount = Amount. GST and income tax have
  no FTs; their totals come from the lines (Bank Category "GST", "Income tax"; gross from "Gross income"). The ATO
  payments are Transfers into the account. "GST paid" and "Income tax paid" lines before the bank history (to Feb 2026
  GST, FY2025 tax) were paid by BPAY from **ANZ Plus Everyday** ("BPAY TO TAX OFFICE PAYMENTS", same amounts; found
  2026-12-09). They stay Unmatched (owner: no reconciliation of old statements). `contract_link.py` only looks at Flex
  Saver and AMEX within 3 days, and two lines are dated before their payment (6 Jan 2025 paid 11 Feb, 1 Apr 2025 paid
  8 May), so pairing them needs a manual Transfer Counterpart (outstanding item 14).
- **Estimated tax** (Jun to Sep 2026): those four Salary FTs are net of the sheet's Est. Tax (33,575.00); their Notes
  and the `Income Tax - 2026-0x` lines say so. When the FY2027 assessment arrives, replace the four lines with the
  assessed amount split by Net Amount (cents on the last month), set each Salary FT's Amount to the new net (Invoice +
  GST + tax lines) and its Notes to final, and recalculate the rollups. No new FT.
- A year's tax is split over its months by Net Amount (cents on the last month): FY2025 = Sep 2024 to Jun 2025,
  77,415.45 paid 12 Nov 2025 from ANZ Plus Everyday; FY2026 = Jul 2025 to May 2026, 82,434.30
  paid 24 Nov 2026 on AMEX. Jun to Sep 2026 use the sheet's Est. Tax (33,575.00) and are owed.
- GST quarters follow the sheet's Total GST column (Sep 2024; Oct to Dec 2024; Jan to Mar, Apr to Jun, Jul to Aug,
  Sep to Nov 2025; Dec 2025 to Feb, Mar to May, Jun to Aug 2026). The six payments before the bank history are FTs
  "GST Payment (for <a> to <b> income)", Paid From Flex Saver, dated from the sheet's "GST Account Transfer Out Total"
  column (the first new date after the quarter). The owner confirmed the rule: the column's 27 Apr 2026 is the day the
  Dec 2025 to Feb 2026 GST was paid (the Flex line posted 28 Apr). Sep 2026 GST (1,750.00) is owed. (The GST
  Payment and Income Tax FTs were deleted on 2026-11-27, net only.)
- Owed amounts have one-off Planned Transactions with **Transfer To Delta Insights** and no Category: "GST Payment (for
  2026-09 income)" 1,750.00, 28 Feb 2027, Manual, AMEX; "Income Tax (for 2026-06 to 2026-09 income)" 33,575.00,
  24 Nov 2027, Estimated, no Paid From. The flow creates **Transfer** FTs from them (the tax is already off the net
  Salary FTs, so an Expense would count it twice). Then: add a `DeltaInsights_ATO_<date>` line (`GST paid - 2026-09..2026-09`
  or `Income tax paid - FY2027`, + the amount paid), match the Transfer FT to the bank payment line (-) with
  `split_match.py`, and set the ATO line Status Transfer with the bank line as Transfer Counterpart.
- The Salary FTs that existed (7, from 8 Apr to 7 Oct 2026, entered from the bank line) were moved to the invoice line.
- `contract_link.py` now links net: the invoice, GST and tax lines to the Salary FT, and pairs each ATO line with its
  bank payment (an Expense FT entered from a note for that payment, matched only to it, is deleted).


# Finance Tracker: decisions and pending items

Why things were built the way they were, and what is still open. Read this with [schema.md](schema.md)
and the rules in [../CLAUDE.md](../CLAUDE.md).

## Pending items

| # | Item | Who | Notes |
|---|---|---|---|
| 2 | Test Claude Code GitHub Actions | Owner | `.github/workflows/claude.yml` (added 2026-11-15) ran once on 15 Nov from an `issues` event and succeeded, including the Azure sign-in; the `@claude` comment run was skipped. Owner to confirm |
| 8 | Notes waiting for bank lines | Owner, then Claude | Notes before 9 Oct are entered. New rows are reconciled at the end of the next session once their lines are imported |
| 14 | Bank Rules for unmatched lines | Owner, later | Supermarket Slayer 8979 lines created from the rules 2026-11-28; the Mar 2026 AMEX and Wise lines are left for later (low priority) |
| 15 | Card payment pairing | Claude | `reconcile.py` could pair a card payment when the description names the card even with a same-amount rival |
| 12 | FY2027 income tax assessment | Owner, then Claude | When it arrives, replace the four estimated `Income Tax - 2026-06..09` lines and the net of their Salary FTs ("Estimated tax" in `statement-import.md`) |

2026-12-09: **Old ANZ Plus Everyday statements** (owner): 28 statements, 13 Dec 2023 (account opened, opening 0) to
31 Mar 2026, 2,409 lines, imported without reconciling (no FTs that far back). All 28 passed the parser's checks (running
balance on every line, closing balance, filename against period) and joined the existing Apr 2026 statement (closing
66.95 = its opening). The account now has 36 statements to 30 Nov 2026 with no period or balance gap; December's lines
come with the next statement. The first run posted one line per request (about 3.5 seconds each) and was stopped after
372 lines; the rerun found those as existing and wrote the rest in batches. The files were read from the mounted Drive
folder on the owner's PC (staged into the cloud session) and moved to Processed there by Remote Control.

2026-12-09: **ANZ Plus Growth Saver ("ANZ Save") Dec 2023 to Mar 2026 imported** (owner asked for all 28 statements, no
reconciliation: old statements with no FTs). 151 lines; the account's 36 statements now join from opening (13 Dec 2023, 0)
to 30 Nov 2026 with every running balance chaining. Their 30 interest credits got Interest FTs on 2026-12-09 (owner
asked, after first leaving them out). Files read through the Drive connector
in the cloud session and moved to Processed by Remote Control on the owner's PC.

2026-12-09: **HSBC Everyday Global imported** (owner asked for all 18 statements, no reconciliation: old statements with
no FTs). New Bank Account and bank "HSBC" (the bank was not in Dataverse). The parser reads columns by x position with
pdfplumber rather than pypdf text, because HSBC prints a day's balance only on its last line, wraps details over several
rows and puts the cashback credit for each purchase on its own line; the column position is the only reliable sign. The
foreign currency sub-accounts are all empty and are not imported. The empty Apr to Nov 2026 statements are created
(the same `statement_import.py` change as for Kogan below), so the account's periods join without a gap. The lines are
written with `dv.batch` now: one request per line took about 10 seconds through the proxy (1,125 lines would have taken
about 3 hours; batched they took 4 minutes).

2026-12-09: **Old Kogan statements** (owner): 13 statements, 17 Feb 2024 to 19 Sep 2025, 106 lines, imported without
reconciling (no FTs that far back). The Citi-era PDFs (to Feb 2025) have another layout, so `statement_parse.py` got a
second Kogan parser (`kogan_old`) rather than a separate script; it checks opening + lines = closing, the only totals
those statements print. `statement_import.py` now also creates a statement that has no lines (otherwise the 20 Aug to
19 Sep 2025 statement would leave a gap in the period chain). The first download of the 20 Mar to 21 Apr 2024 statement was a copy of Feb to Mar; the owner downloaded the real one
the same day (48 lines, incl. the 12,000 balance transfer), so the chain now has no gap.

2026-12-07: **Guessed categories confirmed** (owner): all the guesses from the note batches stand as entered, so no data changed. Café "Drinks" and the Lawson "Drink" are Food and Soft Drinks and bar "Drinks" Alcohol; the 31 Aug airport taxi is on Japan Tokyo Trip and its vapes on Payee "Just Vapes"; Washing Machine and Compact Freezer are Home and Hardware; dog hotel deposit Pets; Joy-cons, sleeping bags and Mask Wolf Shopping; Card Game Gambling; the gloves Clothing; Intercom App Access Rent; the BNE to Canberra flight on Canberra Ski Trip; Park Use Fee Travel; Bag for A Gifts; the July flight Flights.

2026-12-06: **Grocery as the description** (owner): "Grocery" was already the note word mapped to the Groceries category
and the more common description (about 54 rows against 27), and the category already carries the plural. 34 active FTs
renamed ("Groceries ..." and "Asian groceries" / "Asian Grocery" to "Grocery ..."); "Fruits and vegetables at Indian
grocery" and the AMEX gift card refund kept their names.

2026-12-06: **Kogan CSV export and inbox file names** (owner): the Kogan app's `Transactions.csv` is a Kogan interim
statement and `activity*.xlsx` is the AMEX interim; both are recorded in `statement-import.md`. The Kogan CSV is parsed by
`statement_parse.py` (period after the last final statement, read from Dataverse, because the CSV has no balances or
period). Pending rows (no "Processed On") are left out rather than imported with Is Pending: there is no logic to replace
a pending line by its posted one, and the posted description differs ("TRANSLINK TICKETING QLD" vs "... QLD AU"), so the
next export would flag a possible duplicate. The CSV replaces Screenshot rows like a PDF does (it is the better source),
and a row updated by an import now gets the importing statement's Source instead of always PDF.
Closed pending item 18: the Delta Airlines 52.39 and Arco 63.62 FTs are linked to the 2 Dec Flex "PAYMENT TO ANZ Access
Advantage" lines and redated to 7 and 8 Apr 2026.

2026-12-01: **A booking paid in parts is one FT dated at the first charge** (owner): the first charge is when it was
booked; the project puts it on the trip card whatever the date, and `split_match.py` links the later charge, so the date
does not affect matching. A friend's share makes it a split bill (Amount = my share, Mine) so it shows in "Owed to me".

2026-12-01: **Roll over** (owner; closes the pending item of 2026-11-29): what a week leaves (or overspends) rolls to the
next week, before a trip into the trip budget, and what the trip leaves (or overspends) to the week after it, "because if I
overspend in the trip, I need to save after the trip to cover". Computed on the page, not by a Monday flow writing the next
Allowance: notes and imports arrive days late, a written figure would drift, and editing the Allowance series rewrites its
open weeks. Starts 23 Nov 2026 (`FC.rollFrom`).

Done on 2026-11-15: the five formula columns were created and put on forms and views; base currency
verified as AUD; `lzw_KeepInboxSheetId` verified against the sheet URL; both connection references
verified as bound; confidence threshold agreed at 0.95. `verify.py`: 370 checks, 0 problems.

2026-11-25: **Claim columns** on Finance Transaction (owner): Claim Type (Employer, Income Tax), Claim Status (Pending,
Claimed), Claim Amount. Chosen over one four-value choice so views can filter on type or status alone, and Claim Amount
holds a half claim without Notes. One transaction has one type: the ATO allows no deduction for what the employer
reimburses. The claim keeps the full price as Amount (option 2, Amount = cost after the claim, was shown and not
taken: category totals would lose the claimed spend). "Owed to me" (first made in the app) is now built by `build_ui.py`:
Partly Reconciled with a negative difference, or Employer + Pending; "Claims" lists every claim. The 7 claimed rows
(Oct taxis and meals, two 7 Apr flights) were set Employer, Claimed; the 29 Apr Melbourne ticket and its surcharge Employer,
Pending; "TO CLAIM" was removed from their Notes. `create_transactions.py` takes an 11th field `claim`.
2026-11-25: Claims checked against the owner's Xero expense list. Oct 2026 Claim Amounts set to the Xero figures
(three NZD rows a few cents below Amount). 12 claimed rows from Oct 2024 to Nov 2025 created (no bank lines, so no
Paid From or matches), in three new projects dated from the Travel calendar (2-3 Oct 2024, 4-7 Sep 2025, 25-30 Nov
2025). Xero shows the 29 Apr Virgin Australia ticket at 262.50 paid; the row's Claim Amount 525.00 Pending and the
11.13 surcharge Pending are left as they are on purpose (owner has emailed HR about them).

2026-11-25: `reconcile.py --apply` posted each match without a check, so a connection reset during the TLS handshake
stopped the run (three times in one session) before the rollups were recalculated. The POST now checks for the match
before retrying, as `split_match.py` does. After a crashed run, run `recalc.py --days 1`.

2026-11-23: the cloud environment's setup script never installed its tools (`|| true` hid the errors): pip could not
replace the Debian `argcomplete`, and PAC CLI 2.x needs .NET 10, not 8. The script now uses
`--ignore-installed argcomplete` and `dotnet-sdk-10.0` and also installs the script dependencies. Its commands were
run in that session (`az` 2.93.0, PAC CLI 2.16.1); the script itself is proven only once a new session starts.

2026-11-23: `dv.py` signs the Azure CLI in as the service principal (AZURE_CLIENT_* variables) when it is not
signed in, because each cloud session starts in a new container without the previous sign-in. Tested from a
signed-out container: WhoAmI succeeded.

2026-11-21: the transaction-to-line window in `reconcile.py` and the web page's Reconcile tab is 4 days (was 7, owner's
request), so a weekly payment (Rent, W Support) 7 days away is no longer a rival candidate. It applies to estimated
transactions too.

Done on 2026-11-20: the Planned Transactions flow was tested with a dummy one-off appointment and a dummy
one-occurrence series, run manually at 00:32 Brisbane. All values came out as specified, including Paid
From and Category taken from the series, and the real Broadband instance due that day was processed. A
second run ended Cancelled (nothing due), so nothing is created twice. The owner asked for the test data to
be removed: the two test Finance Transactions, the one-off appointment and the series (with its instance)
were deleted after a backup outside the repo. The Broadband transaction is real and was kept.

Also on 2026-11-20: **the web page replaces the Keep Inbox sheet and its flow** (owner's decision). At the
owner's request the flow "Finance Tracker - Import Keep Rows" (off, never run) was backed up outside the
repo and deleted, so turning it on is no longer pending. `build_flow.py` stays for the helpers that
`build_recurring_flow.py` imports, but its `main()` only runs with `--recreate`. `verify.py` now checks that
the Keep flow is gone and that the Planned Transactions flow is on. GitHub Pages was confirmed on.

2026-11-27: **AustralianSuper and payslips imported as statements** (owner). Account Type options Super and Employer
added. Bank Accounts "AustralianSuper" (Super) and "Delta Insights" (Employer). The super CSV exports (FY24 to FY26 and
the current year) are 313 lines in four statements; every closing balance matches the annual statement, and the current
one (23,160.78 at 27 Nov) matches the app's estimate 22,916.83 once its estimated returns (-243.95, not yet credited) are
counted. Payslips (Sep and Oct 2026; the owner mentioned three, the inbox had two) are statements on the employer
account, which works as a clearing account (nets to 0 per payslip). Reasoning: the Salary FT cannot be matched to both
the payslip and the bank line, because Actual Amount sums every confirmed match; so income is recorded at **gross** on
the payslip line, PAYG tax and employer super get their own FTs, and the bank salary line and the super contribution are
**Transfers** from the employer account. This matches the Planned Transaction "Salary", already gross. Option shown and
not taken: keep super and payslips as files only (no bank line behind super). Rules: "AustralianSuper and payslips"
in `statement-import.md`.

2026-11-28: **Paxus pay advices Nov 2023 to Sep 2024** (owner asked to import "the payslips from Brisbane City Council";
the issuer is Paxus, the client Brisbane City Council). Bank Account "Paxus" (Employer), 40 weekly statements, treated
like the Delta Insights payslips. Paxus paid super monthly, so one contribution covers 2 to 5 pay advices: a Transfer
Counterpart is one line, so a per-advice "Superannuation paid" line could not pair. Chosen: a monthly
`Paxus_Super_<yyyy-mm>` statement with one line that pairs 1:1 with the contribution, as the contract invoices'
`DeltaInsights_ATO_<date>` statements pair the ATO payments; the account balance is then the super not yet paid. The
per-advice super is the month-to-date increase (exact) rather than the printed, rounded amount, so the months add up.
Net pay has no bank line (bank history starts 2026) and stays Unmatched. Rules: "Paxus pay advices" in
`statement-import.md`.

2026-11-27: **Contract invoices Sep 2024 to Sep 2026** (owner) from the Fiscal Planner "Salary" sheet, rows 2 to 24 and
27 to 30, treated like payslips: income at the invoice total incl GST, GST and income tax as Expenses. The owner wanted the
GST and tax payments linked to the months they cover, so each month has GST and tax lines on the Delta Insights clearing
account, the payment FT is matched to those lines, and the bank or AMEX payment becomes a Transfer into the account
(matching the FT to both would count it twice). The account balance is then what is still owed (35,325.00: Sep 2026 GST
and Jun to Sep 2026 tax), with one-off Planned Transactions on the due dates the owner gave. A year's tax is split by
Net Amount rather than the sheet's Est. Tax, so the lines add up to what was paid (FY2026 estimate 90,418.75, paid
82,434.30). Rules: "Contract invoices" in `statement-import.md`.

2026-11-27: **Net-only Salary** (owner). The Salary FT is the net, as a split bill is the cost after friends repay:
one Salary FT per payslip or invoice matched to the gross line (+) and the GST and tax lines (-) on Delta Insights,
so Actual Amount = Amount = net. The 11 GST Payment, 2 Income Tax, 3 Income Tax withheld and 3 Employer super FTs were
deleted (their matches moved to the Salary FTs, or removed for super). Reasoning: the owner reports on money that is
theirs to spend; gross, GST and tax stay on the clearing account lines, which now carry a Bank Category ("Gross income",
"GST", "Income tax", "Employer super") so reports can total them. Lost: Tax category totals among FTs. The ATO payments
stay Transfers into the account, so its balance is still what is owed (35,325.00). A quarter's GST rounding goes to the
Salary FT of its last month. **Estimated tax**: Jun to Sep 2026 are net of the sheet's Est. Tax; when the FY2027
assessment arrives the four lines and those Salary FTs are corrected (owner chose this over a separate adjustment FT).
**Owed payments** become Transfers: new column **Transfer To** on Planned and Recurring Transaction, and the flow
creates Type Transfer when it is set (an Expense would count the tax twice); the two owed Planned Transactions have
Transfer To Delta Insights and no Category. **Super**: locked until preservation age, so nothing inside the fund is an
FT: the payslip's employer super line and the AustralianSuper fees, insurance, contributions tax, tax benefits and
returns are Ignored (closes pending item 11); a voluntary contribution is an Expense FT, Category Investment (owner),
with its fund line Ignored. The Salary series became the Nov net pay, -12,557.33. The Paxus pay advices (imported the
same day with the gross rule) were converted the same way.

2026-11-28: **Salary series on payday** (owner): monthly on the 25th from 25 Dec 2026 (was the 5th, which the payslip
link could not pair with the payday). `payslip_link.py` reuses the flow's Salary FT (Source Recurring, any amount) from
1 day before to 2 days after the payday, so a weekend 25th paid on the Friday still pairs. The GST and income tax ATO
lines before the bank history stay Unmatched until those bank statements are imported (owner).

2026-11-28: **Weekly forecast** (owner): a **Forecast** tab on the web page, not a script (`forecast.py` was added and
removed the same day at the owner's request): one expandable line per week, Monday to Sunday, with an allowance from
past FTs, and the past and current week's FTs deducted from it. Trip FTs (Project set) are left out of the allowance because the
owner saves for holidays separately; weeks with no day-to-day spending (trip weeks) are left out of the average.
Amount, not My Cost, because the forecast is cash out of the owner's accounts. Read only, no schema change.
The allowance (585.35 a week from 2027, set 2026-11-28 with the savings plan: about 60% bills, 20% savings, 20%
day-to-day) is a Planned Transaction per week with the new Payment Type **Budget**, which the scheduled flow skips. Chosen
over a constant in the page so the owner can move money between weeks after overspending by editing the next week's row.
Then (owner, same day) GST Paid From set to AMEX, the AMEX bill being paid from Flex Saver. The December allowances
were recalculated from the AMEX bill and the money kept for the rest of that week.
**Budget Group** on Finance Category (Needs, Wants, Savings) for the 60/20/20 plan, shown per month on the Forecast tab.
A column on the category rather than a list in the page so the app and reports can use it. Fines, Personal Care,
Subscriptions and Taxi were put under Wants and Home and Hardware, Pets and Education under Needs (Claude's choice,
owner to correct in the app).

2026-11-29: **One-off buffer** (owner): one-offs (Fines, Parking Fines, Legal and Professional) are ad hoc, so they cannot
be planned, and counting them as day-to-day would blow single weeks and inflate the past-average fallback. From 7 Jun to
29 Nov 2026 they were 11 FTs, 3,923.40, about 157 a week, lumpy (2,329.40 in Jul 2026, none in Aug or Oct). So a weekly
150 is set aside as its own Budget series from 4 Jan 2027, taken from the allowance (585.35 to 435.35; owner chose this over
lowering savings), into a pot capped at 3,000 (above the worst month so far). The pot is worked out by the page, not
stored, so it cannot drift from the FTs; the cap is a page constant. Check the 150 and the cap after a few more months.
Taking on the Thailand EDC Trip (to 3 Jan 2027) is unaffected; one-offs before 4 Jan come from the November plan.

2026-11-29: **Trip budget on Finance Project** (owner): one budget per project is enough (few multi-week trips), so a
money column **Budget Amount** on Finance Project, entered by hand, rather than a Trip Budget table (created by mistake
and deleted empty the same day) or a Project lookup on Planned Transaction (owner declined). A trip paid from the weekly
allowance sets its weeks' Allowance to 0 and puts that money in the budget, with what the project's FTs had already cost,
so booking flights or rooms before the trip shows on the trip card, not in that week's allowance. Roll over of what a week leaves into the next week or a trip budget: decided 2026-12-01 (above). The EDC tickets (23 Jan 2026, Wise, THB
15,952.35 = 747.64) were entered as an FT on the project, Share A, and linked to their Wise line.

2026-11-28: **Partner's share is my expense** (owner): Partner does not pay back Partner's share, so every report counts
expenses at full Amount (the Forecast tab and its Monthly 60/20/20 already did; their text now says so). My Cost and
Partner Share stay as columns, for information only. Over 20 Apr to 28 Nov 2026 that puts Partner's share (20,996.22) in
the totals: 17,874.54 of it in Wants, 3,121.68 in Needs.
**AMEX payment** (owner): direct debit from Flex Saver on the 23rd of each month; the due date is the 27th. No Planned
Transaction for it (a payment between own accounts is not a Finance Transaction); the Forecast tab's AMEX line says it.
Why Flex Saver: Growth Saver pays its bonus interest only in a month its balance grows by 100 or more, so the money for
the AMEX bill is moved to Flex Saver before the 23rd. The debit moves to Growth Saver only once it can still grow by 100
a month after paying the bill (a condition, not a savings target).

2026-11-28: **Card annual fee is Travel** (owner): the AMEX annual fee (1,450.00, 13 Nov 2026) is not essential; the card is
kept for lounge access and the travel and dining credits, so it is a Want, not Fees and Charges (Needs). The FT was
moved to Travel and the Bank Rule "Annual Card Fee" now defaults to Travel. Bank fees stay Fees and Charges.

2026-11-28: **Leave in Google Calendar** (owner): the Oct 2026 payslip paid 152 hours, not 176; the owner's Xero
leave list showed Leave Without Pay 28 to 30 Oct (24 hours) and Annual Leave 26 to 27 Oct (16 hours, the payslip's
Annual Leave line), so it was right. Salary is annual / 12 (Nov 2026 paid 176 hours with 21 weekdays). The owner chose
a Google Calendar "Leave" over a Dataverse table `lzw_leave` (shown, not taken): the leave is entered once, where they
already plan, and the payslip import session reads it through the Calendar connector. The connector cannot create a
calendar, so the owner created it. Raised in the import session, not as a notification. Rules: "Leave check" in
`statement-import.md`, "Leave without pay" in `planned-transactions.md`. Editing one Salary instance is untested
against later series edits.

2026-11-27: **`dv.batch`** (owner): the contract link run made about 400 single requests (about a second each through
the proxy, 10 to 15 minutes). `dv.batch` sends 25 operations per `$batch` request, the writes as one change set (all or
nothing) and the reads (rollup recalculations) after them. A dropped request with a POST or DELETE is checked with the
caller's `done(chunk)` before it is resent, the same rule as `call()`. Tested against the environment: creates, updates,
deletes and rollups; a failing change set wrote nothing; `split_match.py --batch --apply` on throwaway rows. 25 keeps each
request well inside the proxy's 10-second limit. Used by `contract_link.py`, `split_match.py` and `payslip_link.py`;
the other scripts still write one request at a time.

## Decisions and reasoning

### Web page sign-in hint (2026-12-16)
- The owner saw Microsoft's "Pick an account" page on Android Chrome about every other day. Cause: a web page (SPA
  redirect URI) gets a refresh token that expires 24 hours after sign-in and is not extended by use
  ([Microsoft Learn](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token)).
  The page then tried the hidden frame with `prompt=none` but without an account, and the browser holds two Microsoft
  accounts, so Microsoft could not pick one (AADSTS16000,
  [Microsoft Learn](https://learn.microsoft.com/entra/msal/javascript/browser/single-sign-on#sso-between-different-apps))
  and the page fell back to the full sign-in page, which showed the picker.
- Fix: send `login_hint` (the `upn` of the last access token). The daily renewal itself is a Microsoft limit and cannot
  be changed for a page without a server.

### Closed accounts (2026-12-14)
- A statement gap check (every account, first statement to last completed cycle) found no missing statement. The
  owner confirmed ANZ Platinum Credit Card (last statement 16 Feb 2026) and ANZ Access Advantage Personal (last
  28 Mar 2024) are closed, so both Bank Accounts are set Inactive (Status) and no later statements are expected.
  Inactive accounts drop out of the web page's account lists, `balance.py` and `create_transactions.py`; their
  statements and lines stay.

### Build method
- **Web API scripts instead of the model-apps `app-builder` skill.** The skill's engine generates its own
  names and does not cover rollup columns, so it could not guarantee the exact logical names required.
  Its reference material was used for the app module and site map payloads.
- **Flow created through the Dataverse `workflows` table instead of the power-automate FlowAgent tooling.**
  FlowAgent builds flows on existing embedded connections. No Google Sheets connection existed and the
  requirement was connection references, so the flow was created as a solution-aware record, left off.
- **The Dataverse MCP server and the `dataverse` npm CLI were not used**, by rule (MCP is billed).
- **All writes are idempotent and re-check before retrying.** The session's network proxy drops requests
  that are silent for about 10 seconds while Dataverse still completes them. A blind retry would create
  duplicates, so `dv.py` re-checks existence after a dropped write.

### Naming
- Lookup columns follow the convention (`lzw_bankaccount`, `lzw_paidfrom`, `lzw_category`), except Bank
  Account.Bank, which is `lzw_bankid` as specified.
- Every primary column is `lzw_name`, including those displayed as "Description".
- Relationship schema names are `<child table>_<Lookup>` (for example `lzw_reconciliationmatch_FinanceTransaction`).
- Option values start at 859130000 (the publisher's option prefix).

### Rollup columns
- Created through the API by copying the exact structure of an existing rollup in the environment.
- Each has one filter: Match Status = Confirmed (amounts), Role = Sale or not Sale (asset totals).
- **Line Count counts active lines only.** A rollup without a filter had no known-good template, so the
  proven "active rows" filter was used.
- Money rollups aggregate through the base currency, which is now AUD.

### Formula columns
- History: Dataverse rejected calculated formulas sent through the API (error 0x80060424), so the five
  columns were first plain columns, then deleted to be recreated by hand as Calculated columns. Before
  that happened the owner chose **Formula** columns instead, because the Calculated behaviour is being
  discontinued.
- They are created by `build_formulas.py` as `DecimalAttributeMetadata` with `SourceType` 3 and the
  Power Fx text in `FormulaDefinition`. The API accepted this. Microsoft's developer documentation says
  that defining formulas with code is not supported, so if a later change is rejected, edit the formula in
  the maker editor and keep `spec.py` in step.
- **Decimal, not Currency.** A formula column cannot produce Currency. Currency inputs are wrapped in
  `Decimal()`. The columns show no currency symbol and do not follow the convention "Money has precision 2".
- Choices are compared by value (`Value(lzw_type) = 859130000`), which avoids display names in formulas.
- An empty input counts as 0, so these columns show 0 where a Calculated column would be blank.
- **Not audited.** Formula columns are computed when a row is read and never stored, so there is nothing to
  audit: setting `IsAuditEnabled` through the API returns success but the value stays false (tried
  2026-11-20). This is the one exception to "audit every column on a form".
- They are in the solution through their tables, which are included with all subcomponents (no separate
  column rows in `solutioncomponents`).
- Formulas (logical names):

| # | Table | Display name | Formula |
|---|---|---|---|
| 1 | Bank Statement Line | Unallocated Amount | `Decimal(lzw_amount) - Decimal(lzw_allocatedamount)` |
| 2 | Finance Transaction | Reconciliation Difference | `Decimal(lzw_amount) - If(Value(lzw_type) = 859130000, Decimal(lzw_actualamount) * -1, Decimal(lzw_actualamount))` |
| 3 | Finance Transaction | Partner Share | `If(Value(lzw_sharetype) = 859130001, Decimal(lzw_amount) * 0.5, Value(lzw_sharetype) = 859130002, Decimal(lzw_amount), 0)` |
| 4 | Finance Transaction | My Cost | `Decimal(lzw_amount) - lzw_partnershare` |
| 5 | Finance Asset | Net Cost | `Decimal(lzw_totalcost) - Decimal(lzw_saleproceeds)` |

### Amount instead of Estimated Amount (2026-11-20)
- Finance Transaction holds the **actual** income and expenses, and the owner wants real-time reporting. The
  costs were based on the Actual Amount rollup, which has a value only after a match is confirmed (weeks
  after the purchase) and then only after the rollup job or `recalc.py`.
- So the entered amount is the real amount: **Estimated Amount** (`lzw_estimatedamount`) was recreated as
  **Amount** (`lzw_amount`, Currency, positive, audited), and Partner Share and My Cost now use it. Recreated
  rather than renamed so the logical name matches the display name. Only one row existed (Broadband, copied).
- **Actual Cost** (`lzw_actualcost`) was replaced by **Reconciliation Difference**, which shows what the bank
  has not yet confirmed. The bank stays the check, not the source of the amount.
- Estimated transactions (Payment Type Estimated) get their Amount overwritten with the bank figure when
  they are reconciled.
- At the owner's request both old columns were deleted after backups outside the repo (definition, and the
  values of Estimated Amount). Nothing depended on them. The web page already used
  `lzw_amount` (merged in PR #14), so nothing broke.

### Reconciliation
- **Confidence threshold 0.95** (owner, 2026-11-15). AI matches at or above it are auto-confirmed, the
  rest are Proposed. Confidence is stored with 2 decimal places.
- **Reconcile on every inbox run** (owner, 2026-11-21). Processing the statement inbox always ends with
  reconciling the open bank lines against the Finance Transactions as far as the rules allow, so the owner
  does not have to ask for it separately.
- `scripts/reconcile.py` does it. Transfers need a transfer description on **both** lines, and a line that
  fits a Bank Rule is never a transfer (otherwise "PAYMENT TO ANZ ACCESS ADVANTAGE", an expense, paired
  with a Wise top-up of the same amount). Identical top-ups on the same day are paired either way. A pair
  with a rival is not written as a Proposed match: the web page would create a second match when the owner
  confirms it there, so it is listed in the session instead.
- Creating Finance Transactions from Bank Rules is left to the owner's go-ahead (pending): it would add
  hundreds of rows, including months where Keep notes (with their own category and project) were never
  entered.

### Views, forms and app
- Each table's default "Active" view was given useful columns and is the view used by form subgrids.
- **Editable grid is set per table, not per view**, so inline editing applies to every Reconciliation
  Match view, not only Proposed Matches.
- "Banks" in the site map is a table sub-area on Account with the title "Banks" (2026-11-26, was a URL
  sub-area). A table sub-area cannot pin a view, but the app holds only the Account view "Banks", so that
  view opens, and the sub-area shows the standard Account icon.
- Opening and Closing Balance allow negative values, because credit card balances can be negative.

### Flow
- Sheet headers with spaces are read with the connector's encoding (`Row_x0020_ID`, `AUD_x0020_Amount`).
- Rows are updated through the connector's own `__PowerAppsId__` column.
- "Get rows" defaults to 256 rows, so the flow asks for 5,000. Archive processed rows before that limit.
- The worksheet is set by name (`Inbox`). If the connector needs it picked from its list, re-select it
  in the designer.
- A row whose Row ID already exists is skipped and its Processed cell stays empty, as specified, so it
  is re-checked every hour.
- Each row runs inside a scope. A failure leaves the row unprocessed and the loop continues.
- The flow sets the row currency to AUD explicitly, because new rows otherwise take the base currency.

### Planned Transactions (Appointment and Recurring Appointment)
- Appointments are repurposed as planned payments. The tables are renamed **Planned Transaction(s)**
  (Appointment) and **Recurring Transaction(s)** (Recurring Appointment), environment-wide, and sit under
  Capture in the Finance Tracker app. Amount and Payment Type came from an older solution.
- The old lookups (Financial Account, Transaction Category) pointed at the old tables, so **new lookups**
  were added: Paid From (Bank Account) and Finance Category (Finance Category). "Finance Category", not
  "Category", because Appointment has an OOTB Category column.
- **On 2026-11-19 the owner asked for these deletions** (an exception to the no-delete rule): the four old
  lookup columns (removed from forms and views first; their relationship maps are system maps and went
  with the relationships), and the 1,823 planned-transaction appointments dated before 2026-11-19. 20 past
  appointments without an Amount were kept. Deleting all instances of the ended "Car Loan" series also
  removed the series itself. Backups of the deleted values were kept outside the repo.
- **Processed was removed on 2026-11-25** from both tables (owner's request: it has no purpose on the series, and
  Status Reason = Completed says the same on the appointment). The 6 appointments with Processed = Yes were set to
  Completed, the column was taken off the forms and views and deleted. Side effect: the old filter
  `lzw_processed eq false` skipped rows where it was null (12 Salary instances); the new filter does not.
- **Sign convention:** Amount on the series is positive = expense, negative = income (the reverse of the
  bank). The old data used negative = money out, so the open series were flipped on 2026-11-19 (the
  platform carried the change to their open instances). Appointments were not patched directly.
- **Updating a series rewrites all its open instances** (past and future), tested on Netflix: 21 open
  instances took the new amount, the 3 completed ones kept the old one. Completed and cancelled
  appointments are read-only. The flow checks for an existing transaction before creating one.
- The flow runs daily at 6 AM Brisbane and takes open or scheduled appointments and
  Start before tomorrow (Brisbane). Each gets a Finance Transaction: Description and Payee = Subject, Date =
  Start (Brisbane), Type = Income if Amount < 0 else Expense, Amount = abs(Amount), Share Type =
  Mine, Source = Recurring (new option 859130003), Source Row ID = appointment ID, currency = the
  appointment's currency (AUD if it has none). The flow then sets the appointment to Completed. A failed appointment
  stays Open, is retried next run, and the run ends Failed.

### Bills with a varying amount or date (2026-11-19)
- A planned amount is only a plan: the actual comes from the matched bank line (Actual Amount rollup).
  So varying bills get an estimate, flagged with Payment Type = Estimated, and the flow sets Needs Details =
  Yes on those so open estimates are visible.
- Regular bills use a series at the average amount on the typical debit day. Irregular bills (water: periods
  of 1 and 3 months) use one-off appointments from each invoice, which arrives about a month before it is due.
- "Utility (Electricity/Gas)" was every 4 weeks on Thursday at $117.49, which matched neither the dates
  (debits on the 23rd to 26th) nor the amounts. It is now monthly on the 24th from 24 Dec 2026 at $140.55,
  Estimated. Its open instance on 19 Nov was removed when the pattern changed, and the Oct bill ($122.22,
  due 24 Nov) is a one-off appointment. The series' previous values were backed up outside the repo.
- Exact-match reconciliation can never match an estimate, so estimated transactions match on payee,
  account and a 7-day window, at any amount (rule in `CLAUDE.md`).

### Owner's recurring list (2026-11-19)
- The owner's list is the source of truth for series. Six existing series were updated (the old salary
  series was renamed "Salary"), six were created. Pattern changes start from 19 Nov 2026, so each series'
  open instances were regenerated from that date. The list gave no day for Salary, so its 5th was kept.
- Bank Account "Manual" in the list is not an account: those series have no Paid From, so their
  transactions get Needs Details = Yes.
- Of the 27 old open series not on the list, the owner kept three car series, reshaped as Car Servicing,
  Car Insurance and Roadside Assist (Car Roadside Assistance merged into it) and Car Registration, and
  asked to delete the other 24 and the 59 cancelled series with an Amount. All were backed up outside the
  repo first. Deleting a series also deletes its instances.
- The list's description column went into the appointment Description, and the flow appends it to the
  transaction Notes. Descriptions are kept out of this repo because some name people.

### Lookups on series instances (2026-11-19)
- Earlier notes said custom columns are copied from a series to its instances. That holds for Amount,
  Payment Type, Description and currency, but not for the new lookups Paid From and Finance Category: after
  setting them on all 15 series, every open instance stayed empty, including instances generated afterwards.
- Patching the instances would not last (the platform keeps generating new ones), so the flow reads both
  lookups from the series when the instance has none. A one-off appointment keeps its own values.
- Categories chosen for the 15 series are in `CLAUDE.md`. Debatable choices: Mobile as Utilities, Super
  Duolingo as Subscriptions (not Education), Car Registration as Transport.

### Currency
- The base currency was NZD at build time. The owner has since changed it to AUD (verified 2026-11-15).
- On 2026-11-15, at the owner's request, CNY and CAD were added and every exchange rate was set from the
  Reserve Bank of Australia table for 13 Nov 2026 (units of foreign currency per 1 AUD):
  USD 0.6804, CNY 4.5380, EUR 0.6153, GBP 0.5142, NZD 1.2273, CAD 0.9701.
  Source: https://www.rba.gov.au/statistics/frequency/exchange-rates.html
- Rates are not updated automatically. A row keeps the rate it was saved with.
- The platform added `transactioncurrency` and `account` to the solution as references only.
- The GitHub secrets and Claude Code GitHub Actions are set up (owner, 2026-11-19).

### Categories (2026-11-21)
- At the owner's request every existing Finance Transaction (157, all but the two Transfers) got a Category by
  keyword rules on the description, and Claude now sets one on every transaction it creates (table in
  CLAUDE.md). Drinks covers all beverages, not only alcohol; Dining covers meals and snacks; anything bought
  "for <someone>" is Gifts. At the owner's request two categories were added (in `seed.py`): Gambling,
  Category Type Both, so wins and losses net against each other, and Accommodation under Travel.
- Owner, same day: "Drinks" renamed **Alcohol** and "Dining" renamed **Food and Soft Drinks** (meals,
  takeaway, snacks, non-alcoholic drinks); 16 non-alcoholic rows moved out of Alcohol. A meal with drinks
  is Food and Soft Drinks; the owner splits out the alcohol as its own line when it is the bigger part.
  Interlock device costs are Fines, not Car Maintenance.

### Events category (2026-11-23)
- Owner added the category **Events** (Expense, Parent Category Entertainment) for concert, festival, show and
  event tickets, and relinked 10 transactions to it: Post Malone, Together For Tomorrow (both, including the ticket
  bought for a friend, which was Gifts), ULTRA PRE-PARTY, Shokk Halloween, Guns N' Roses, Hardstyle Carnival,
  Ultra, YOASOBI, Blanc de Blanc.
- Kept in Entertainment by the owner's choice: club entry fees, karaoke, shisha bar. Attractions and sports tickets
  moved to Activities and Attractions later the same day (below).
- An event ticket bought for someone is Events, not Gifts, so the Events rule comes before the Gifts rule.

### Activities and Attractions (2026-11-23)
- Owner moved 9 transactions from Entertainment to **Activities and Attractions**: the three Disney Premier Access
  rows, Maze for two, Waiotapu Thermal Wonderland, Gondola and Ludge (Skyline Rotorua), Redwood Glowworms, Hot Tub
  Spa, and Baseball Tickets x2 (sports tickets are rare and bought while travelling). The two ski lift passes were
  already there.
- "Park Use Fee Perisher Kosciuszko National Park" (26 Jul) moved from Travel to Parking (Transport).
- Ice Skate stays in Sport and Fitness. Club entry, karaoke and shisha bar stay in Entertainment.

### Flights category and trip reporting (2026-11-23)
- Trip reports use the Finance Project (Project Type Trip), not travel copies of each category: one trip is its
  project grouped by Category; the overall report counts every transaction of a Trip project as Travel Expenses.
- New category **Flights** (Expense, Parent Category Travel). The 7 flight rows moved there from Travel, plus
  "Club Jetstar membership" (6 Sep), which also got the project Thailand EDC Trip.
- Projects for trip-like rows (owner): China Yunnan Trip on "Taxi from Home to Airport" (24 Oct) and "Taxi from
  airport to home" (2 Nov). No project, as the owner decided: 2 Oct fuel (before the road trip), the 24 Oct airport
  coffee and taxi home (seeing a friend off), 2 Nov Lotte Duty Free cosmetics (a gift, bought after the trip; its
  Category changed from Personal Care to Gifts).
- 24 Oct "Taxi from Airport to Home" and its refund combined into one transaction: Amount 24.12, Notes "31.37 - 7.25
  refund", the refund line's match moved to it, the refund transaction deleted. Reconciled, difference 0.
- New project **Ultra Beach Gold Coast 2027** (Project Type Event, 18 Apr 2027 from the owner's calendar event
  "Ultra Beach 2027"): "Ultra Tickets x2" and "Gold Coast Hotel at Surfers Chateau for Ultra x2 nights" (5 Nov).

### Foreign cash (2026-11-21)
- **One cash Bank Account per currency** (first: "CNY Cash", short name `CNYCash`, Account Type Other,
  Account Currency CNY, Statements Imported = No), reused on every trip so the cash left over carries on.
- **Last Rate on the Bank Account** (owner's choice over a rate history in statement lines): Last Rate
  (`lzw_lastrate`, 6 places, units of the account currency per 1 AUD, as the platform's currency rates) and
  Last Rate Date. A cash spend's AUD Amount = foreign amount / Last Rate. Update both whenever that currency
  is bought or received. The CNY rate 4.666043 (= 249.26 / 53.42) came from the Wise payment "Beer for two"
  on 30 Oct 2026, because the cash itself came from a friend paying their share of that bill.
- **Original Amount and Original Currency on Finance Transaction** (positive, as Amount). Amount stays AUD,
  so totals, shares and reconciliation are unchanged. Wise lines already carry the same pair.
- **Type = Transfer** (859130002) with **Transfer To** (Bank Account): my own money moving between accounts,
  out of Paid From and into Transfer To. Used when a friend pays back their share in foreign cash: the
  shared bill keeps only my share, and the friend's share becomes a Transfer from the paying account to
  the cash account. One bank line then matches both (split match, Method Manual).
  Reconciliation Difference treats Transfer like Expense (money out of Paid From); My Cost is 0 for a
  Transfer. Both formulas were updated in place (`build_formulas.py` now PUTs a changed formula).
- Cash accounts have no statements, so cash spends stay Unreconciled, like the AUD Cash account.
- **Foreign cash on the web page (2026-12-12)**: the owner asked bulk entry to take `Water IDR10 Mine Cash` under a date
  line `12 Dec A Wise Thailand EDC Trip` and to use the currency's cash account. `Cash` + a foreign amount maps to
  "<CCY> Cash" and is valued at that account's Last Rate (the rule above), not at the currency's exchange rate, because no
  bank line will replace the estimate. The date line also takes a share flag now, and `Mine` was added as the explicit
  flag to override it (blank still means Mine when the date line has no flag).
- **More foreign cash accounts (2026-12-10)**: the owner counted the notes left from earlier trips: USD 3.30, JPY 2,200,
  IDR 1,000, CZK 1,450, CNY 270, CAD 20. CNY Cash and JPY Cash already held exactly that, so they were left alone.
  USD, IDR, CZK and CAD Cash were added (Account Type Other, Statements Imported No). With no known purchase rate,
  Last Rate is the ECB reference rate of 9 Dec 2026 (USD 0.65911, IDR 12111, CZK 14.8137, CAD 0.93845 per AUD,
  via api.frankfurter.dev), Last Rate Date 2026-12-09. Each opening balance is an Other Income "Leftover <CCY> from
  Previous Trips" on 10 Dec, like the leftover CNY and JPY; its generated cash line reconciled it.
- **AUD Cash adjustment (2026-12-10)**: the owner counted AUD 1,271.30 after a 1,000 ATM withdrawal from Everyday;
  the cash lines (to 15 Nov 2026) came to 1,854.70. Untracked cash spending, so an Expense (Other Expense), not Income
  as the leftover foreign cash: "Cash Balance Adjustment" 1,583.40 on 10 Dec, sized to allow for the withdrawal's cash
  line that the next Everyday import generates (no partial interim statement was made for it: the rest of the December
  Everyday lines are unknown). Kept current by hand: see "AUD Cash balance check" in reconciliation.md.
  2026-12-12: the Everyday Transaction List (1 to 11 Dec) brought the withdrawal, dated 11 Dec; AUD Cash came to
  exactly 1,271.30, so the adjustment needed no change (outstanding item 22 closed).
- **China Yunnan Trip, 24 Oct to 1 Nov 2026** (entered 2026-11-21), with the owner's other notes of those
  days: all reconciled except the cash Tour Guide Tips and "Taxi from station to hotel" (no amount, Needs
  Details). The 2 Nov Health Insurance had been matched to the 26 Oct AHM line; the match was moved to the
  26 Oct note and the 2 Nov one waits for its own line. `reconcile.py` treats the same weekly payment 7
  days earlier as a rival (Rent, W Support), so those were confirmed by hand. Same-amount ties on one Wise day were confirmed where the note's merchant
  equals the line's merchant and no other open line has that merchant and amount (owner asked to
  reconcile). `reconcile.py` now applies this tie-break (rule 4 in CLAUDE.md); a replay of the trip with
  every match removed confirmed all 33 pairs with none left for the owner.
- **Notes of 21 to 23 Oct 2026** (entered 2026-11-21, 22 rows, Source Keep, 12:00 Brisbane then 10 minutes
  apart). Owner's answers: the David Jones belt is 48.96 (the AMEX line; the note said 48.06); the S Money
  payment (Flex 2032.14 for USD 1400 cash, used for the Yunnan tour x2) is one Travel expense, Share Mine,
  Original Amount USD 1400, no USD cash account; the Wise Duolingo Family top-up (USD 100) is Subscriptions.
  The 23 Oct TRIP.COM -5.05 is the China eSIM (Travel). 18 matched by `reconcile.py`, the two Translink
  commutes (one -1.00 line each day) by hand. The two bank Transfers and the cash casino loss stay
  Unreconciled (both bank lines already have Status Transfer).
- The eSIM (AUD 9.58 on AMEX) was paid back as CNY 70 cash. Valued at Last Rate 4.666043 that is AUD 15.00,
  so "Cash Received for eSIM from <friend>" is a Transfer of 15.00 (AMEX to CNY Cash) and the eSIM row is
  Income 5.42 (owner's decision: the friend paid more than the cost). The AMEX line is split -15.00 / +5.42.
  The rate was briefly set from the eSIM (70 / 9.58 = 7.306889) and set back at the owner's request.
- The web page does not know Transfer or foreign amounts yet (the owner enters trip notes through Claude
  Code for now). Its View list counts a Transfer as money out.

### Automation identity
- App registration **Finance Tracker Automation** (renamed **Power Platform Dev Automation** on 2026-12-06; single tenant) with a service principal, added to the
  environment as an application user with the **System Administrator** role (the owner's choice, so that
  automation can change schema as well as data).
- **GitHub Actions uses no secret**: two GitHub federated credentials for this repository,
  `repo:<owner>/finance-tracker:ref:refs/heads/main` (issues and conversation comments) and
  `repo:<owner>/finance-tracker:pull_request` (pull request events, added 2026-11-15 so that reviews and
  review comments can reach Dataverse). GitHub does not give an identity token to pull requests from forks.
- **Claude Code cloud sessions use a client secret** (owner's choice, 2026-11-15, to avoid the device-code
  sign-in in every session). It is stored only as environment variables in the owner's personal cloud
  environment. It expires and must be renewed in the app registration; device code is the fallback.
- The client ID and tenant ID are not stored in this repo. They belong in GitHub secrets.
- The workflow `.github/workflows/claude.yml` signs in with `azure/login` (OIDC, `allow-no-subscriptions: true`,
  `permissions: id-token: write`), passes `DATAVERSE_URL` from the secret and installs `azure-identity`.
  The scripts then get their token from the Azure CLI as usual. Claude is allowed to run `python scripts/*`.
- The Azure step uses `continue-on-error`, so a failed sign-in leaves Claude running without Dataverse access.
- Claude signs in with the secret `CLAUDE_CODE_OAUTH_TOKEN`.

### Statement review (2026-11-15)
- Every file in `Statements/Inbox` was read before any import, and the schema and reference data were
  extended to fit. Added columns: Bank Account **Account Number**; Bank Statement Line **Posted Date**,
  **Bank Reference**, **Line Number**, **Card Holder**, **Fee Amount**, **Bank Category**.
- **Getting the real file.** The Drive connector's text view of a PDF drops the credit and debit columns.
  `download_file_content` saves the binary to disk instead. Parsed by column position with `pdfplumber`,
  an ANZ statement's credit and debit totals matched its opening and closing balance exactly.
- **AMEX format.** The `.xlsx` export has one row per line with purchase date, processed date, card member,
  foreign amount, a unique reference, and a balance summary. The `.csv` has the same rows without balances.
  The PDF has neither the reference nor the processed date. So: xlsx, then csv, then PDF.
- **Wise** stays one account. (Superseded on 2026-11-20, see "First statement import": lines are in AUD,
  refunded rows and conversions are not imported, and a split purchase is one line.)
- **Categories.** "Dining and Drinks" was renamed "Dining" and "Drinks" split out (bars and liquor stores).
  New: Tobacco and Vape, Personal Care, Sport and Fitness, Home and Hardware, Pets, Tax, Fines, Legal and
  Professional, Cash Withdrawal, Reimbursement (income), and six children of Transport.
- **Accounts.** "ANZ Flex" and "ANZ Savings" were renamed to the statement names (ANZ Plus Flex Saver, ANZ
  Plus Growth Saver). Kogan Money Black Card was added. `seed.py` renames before it creates, so old names
  are not re-created.
- **Kept out of the repo** because they are personal: account numbers, projects other than the seeded one,
  and the Bank Rules (48 created). They live only in Dataverse.
- **Status instead of "Is Active".** The custom "Is Active" column was deleted from Bank Account, Bank
  Rule, Finance Category and Finance Project on the owner's instruction (every value was Yes). The built-in
  Status (Active / Inactive) is on the forms instead. Inactive rows drop out of lookups and default views.
- **The "never delete" rule was removed** by the owner on 2026-11-15.
- "Tobacco and Vape" was renamed "Smoking".
- **Project dates** come from the owner's Google Calendar "Travel" calendar (all-day events, end date
  inclusive). The seeded "Yunnan Trip" takes its dates from the calendar event for the same trip.
- **Bank Rules** only apply to statement lines with no Keep note. No script applies them yet: they are
  read during reconciliation.
- JPY, SGD, THB and IDR were added with the Reserve Bank of Australia rates for 13 Nov 2026
  (108.81, 0.8753, 23.02, 12385 per 1 AUD).

### First statement import (2026-11-20)
- Imported from `Statements/Inbox`: ANZ Plus Everyday, Flex Saver and Growth Saver (Apr to Oct 2026, PDF),
  AMEX (14 Mar to 13 Nov 2026, xlsx), Kogan Money Black Card (to 19 Oct 2026, PDF) and Wise (CSV, 9 Jan to
  1 Nov 2026). 34 Bank Statements, 1,729 lines, all Unmatched. Dataverse had no lines before.
- **Checks before writing:** every ANZ running balance, each statement's opening against the previous
  closing, the Kogan account summary, the AMEX "Transaction Summary" sheet, filename against period, and
  no gaps between statements. All passed. All 102 transfers between the three ANZ accounts pair up by
  receipt number (useful for reconciliation).
- **Kogan** keeps the period printed on the statement, even the first one (20 Sep 2025 to 19 Jul 2026):
  Kogan does not issue a statement for a period without transactions (owner).
- **AMEX supplementary card:** the owner wanted a column to mark these lines. The existing **Card Holder**
  already holds the card member on every AMEX line, so no new column was added (3 lines in this import).
- **Wise** (owner's rules, replacing the 2026-11-15 design): amounts in AUD so the account reads like the
  others; refunded rows (14) and conversions (11) are not imported; a split purchase (8) is one line.
  Rows paid from a foreign balance (33) get an estimated AUD amount from the last AUD conversion into that
  currency. CAD had no AUD conversion in the file, so the rate of an AUD-funded CAD card payment was used;
  SGD had no AUD rate at all, so a cross rate (SGD to USD conversion, then USD per AUD) of 0.907 SGD per
  AUD was used (the Reserve Bank rate in Dataverse is 0.8753). The rate and its source are in each line's
  Notes. The statement "Wise 2026" covers the whole year and is topped up from a newer export each month.
- **Dates:** ANZ Transaction Date is the Effective Date when the statement shows one (345 of 668 lines),
  Posted Date the listed date. Wise dates are as exported (the export is probably UTC).
- **No Exchange Rate column.** Original Amount / Amount gives it; the Wise estimate rate is in Notes.
- Parsing, checks and the import are in `statement_parse.py`, `wise_lines.py` and `statement_import.py`
  so the monthly imports repeat the same rules. `statement_compare.py` now fills the new line columns and
  the Original Currency, and uses Bank Reference to keep identical lines apart.

### ANZ New Zealand account (2026-11-21)
- The owner's ANZ NZ "Go" account was added as Bank Account "ANZ NZ Go" (short name `NZGo`, Account Type
  Everyday, Account Currency NZD) under a new bank "ANZ New Zealand" (separate from ANZ Australia).
- Owner's choice: the account is kept in NZD. Its Bank Statements and lines have row currency NZD and
  Amount, Opening / Closing / Running Balance in NZD exactly as printed, so the balance check holds.
  Original Amount and Original Currency repeat the NZD amount, so matching on the original amount works.
  Dataverse converts to AUD through the NZD exchange rate (base columns). The alternative, converting
  to AUD at one rate, was rejected because the balances would no longer match the statement.
- The PDF gives no text in pypdf layout mode, so `statement_parse.py` reads it with pdfplumber
  (the label words come out joined, for example "Statementperiod"). Transaction Date is the "Orig date"
  under Visa lines; Posted Date is the statement date. Checks: running balance per line, withdrawal and
  deposit totals, closing balance.
- First statement: 1 to 30 Oct 2026, 19 lines, NZD 35.36 to 104.28. Those lines (12 to 21 Oct, NZ trip)
  are mostly before the first Finance Transaction (21 Oct), so they stay unmatched until the notes are entered.

### Web page for transactions (2026-11-15)
- **Why.** The owner wanted to enter and reorder transactions directly instead of through Keep, the sheet
  and the hourly flow.
- **Transaction Date became date and time.** A Date Only column cannot be changed, so the column on Finance
  Transaction was deleted and recreated as date and time (user local) while the table was empty. Bank
  Statement Line keeps Date Only, so matching compares the date part in Brisbane time.
- **Static page on GitHub Pages**, calling the Dataverse Web API from the browser. Dataverse allows this
  for single-page apps that sign in with Microsoft Entra ID.
- **No library.** The sign-in (authorization code with PKCE) is about 40 lines in the page itself, so there
  is nothing to build or update.
- **Nothing private in the page.** The Dataverse URL, tenant ID and app ID are typed in once and kept in
  the browser's local storage, together with the sign-in tokens.
- **App registration "Finance Tracker Web"**: single tenant, single-page redirect to the Pages address,
  delegated Dataverse permission, consent granted for the tenant. No secret.
- **Tested** in a browser against the environment with the automation identity's token: load, add,
  reorder, edit, clear a lookup and bulk entry. The Microsoft sign-in itself could not be tested from a
  cloud session and waits for the owner's first use.
- The project "Yunnan Trip" was renamed "China Yunnan Trip".

### Icons
- `build_icons.py` creates one SVG web resource per table (`lzw_/icons/<table>.svg`) plus the app icon and
  sets `IconVectorName`. Run against the environment on 2026-11-15.
- The Account table is not given an icon: it is a standard table shared with the owner's other apps.
- Table icons match the built-in Fluent icons (2026-11-26, owner): 20 px, 1 px line, `currentColor` and no
  hard-coded colour, so the app colours them like the standard tables in light and dark. Microsoft
  recommends `currentColor` for `IconVectorName` icons
  (https://learn.microsoft.com/power-apps/developer/model-driven-apps/image-web-resources). The app icon keeps
  its navy tile.
- The first GitHub Actions run (issue 7) wrote the script but did not run it, although the workflow had
  signed in to Azure, because `CLAUDE.md` then described only the device-code sign-in. `CLAUDE.md` now
  tells Claude to run and verify scripts itself.

### Interim exports and the payee check (2026-11-21)
- The inbox held two mid-cycle exports, not statements: an ANZ Plus Flex Saver "Transaction List" (31 Oct to
  20 Nov, opening 1,529.61 = October closing, closing 148.27) and the AMEX current-cycle export (from 14 Nov,
  Previous Balance 2,219.35 = the 13 Nov statement, Total Balance 3,165.74). Both are imported as their own
  Bank Statement because the line comparison is per account and date range, so the final statement later
  creates only what is missing. The cost: those lines stay under the interim statement.
- One AMEX line (DiDi -15.24, 12 Nov, posted 14 Nov) was flagged as a possible duplicate of DiDi -11.22 in the
  closed 13 Nov statement. Different amount and its own Reference, so it was created (`--include-possible`).
- `reconcile.py` confirmed "Dinner Korean BBQ for All (Maru Grill House)" -239 against "ZLR*KINN IMM"
  (same amount, 2 days, AMEX) although the note names another restaurant. A Payee that shares no word with
  the line now sends the pair to the owner. The match was deleted and both rows reset.

- **Placeholder instead of a separate statement** (owner, same day): a mid-cycle export now creates a
  placeholder Bank Statement that the final statement takes over, so each period has one statement. The
  two exports above were converted. The marker is the Notes prefix "Interim" rather than a new column.
- **File names** (owner): processed files are renamed to the period end (the names already used in
  Processed), mid-cycle exports to start and end dates in `Processed/Mid-cycle`. The ANZ NZ statement was
  renamed from the bank's name, which holds the full account number, and its Bank Statement with it.

- **Reconciliation chained into the import, with a lock** (owner, same day). `statement_import.py --apply`
  runs `reconcile.py --apply` itself, so the step cannot be forgotten. The lock is an environment variable
  value in Dataverse, not a file, because sessions run in separate containers; it is taken with If-Match
  (tested: of three runs started at once, one got it). A lock older than 60 minutes counts as abandoned.
  reconcile.py now recalculates only the rows it matched, because `recalc.py --days 1` took over 10 minutes.
  Trade-off: the confirmed pairs are no longer reviewed in a dry run first; the rules (single candidate,
  payee fits) are what keeps them safe, and the output lists every pair written.
- **Parallel sessions** (owner, 2026-11-22). Several sessions may create Finance Transactions at once; only
  reconciliation is serialised by the lock. A session that finds the lock held waits and retries by itself
  instead of stopping, because the lock only means another run is writing, not that something is wrong.
  Duplicates and same-day ordering are avoided by giving each session its own notes.
- **Reconcile once, at the end** (owner, 2026-11-23). Parallel sessions spent their time queued behind each
  other's lock. Now they only create transactions and import lines (`--no-reconcile`), run their own
  `split_match.py` links together at the end, and one session runs `reconcile.py --apply` after all have
  finished. A reconcile run during creation left rows open anyway, so the final run was needed regardless.
  A lock per account was rejected: transfers and split matches span two accounts.

- **Split bills** (owner, 2026-11-21): one transaction per bill linked to the charge and every repayment or
  refund, so Actual Amount is what was really paid and the matches list shows all the money involved. Chosen
  over a separate Transfer or "Paid for Others" transaction per friend: fewer rows, and the bill reads as one
  item. Applied to two shared dinners, two rideshare trips with refunds and one cash bill. `split_match.py`
  does it; matching the Notes automatically is not built, because the Notes use nicknames and one repayment
  can cover two bills.

- **Cash lines** (owner, 2026-11-21): generated Bank Statement Lines for cash, so cash reconciles like a bank
  account. One open-ended statement for AUD cash; foreign cash one statement per trip or project. Withdrawals
  and deposits are Transfers to and from Cash. Generated by a script step in `reconcile.py` (every import),
  not by a flow (owner: not needed). Lines are in AUD with the foreign amount as Original Amount, like the
  transactions. First run: 25 lines (18 withdrawals since April, 7 transactions), 8 cash transactions Reconciled.

- **Identical rows and payee rivals** (owner, 2026-11-21): totally identical transactions and lines are paired
  one each, and a candidate whose payee does not fit no longer blocks a pair. With the 4-day window this
  confirmed 9 November pairs that had been left for the owner (two bars, a vineyard, a karaoke bar, a
  restaurant booking).

### Supermarket Slayer Card 3054 (2026-11-23)
- New Bank Account "Supermarket Slayer Card 3054" (`Special3054`) and its statement from the owner's screenshot:
  Load 250.00 (12 Jun, Transfer paired with the AMEX SPECIAL.GIFT LANE COVE -250.00 line), ALDI 153.29 (16 Jun),
  ALDI 15.54 (7 Jul), ALDI 80.42 (31 Jul), Woolworths 2596 0.75 (14 Aug). Balance 0. The four purchases have no
  Finance Transaction (no notes for those days).

### Supermarket Slayer Card 8979 (2026-11-23)
- Bank Account "Supermarket Slayer Card 8979" (`Special8979`) and its Bank Statement added like card 7850, with the
  10 lines from the owner's screenshot: Load 200.00 (23 Dec 2025), then ALDI, WW Metro, Woolworths and Coles
  purchases to 17 Feb 2026 totalling 200.00 (balance 0, so the check passes). Dates as shown in the app.
- The Load has no counterpart: no "SPECIAL.GIFT" charge of 200.00 in Dec 2025 is imported (bank lines start
  9 Jan 2026). It stays Unmatched until that statement is imported. The purchases have no transactions
  (no notes for that period).

### Card 9873 (2026-11-23)
- Bank Account "Supermarket Slayer Card 9873" (`Special9873`) added like the others, with its Bank Statement
  (11 Mar to 23 Nov 2026, balances 0) and 9 lines from the owner's screenshot: Load 200.00 (11 Mar) and 8
  purchases (Coles x3, Seasons Supermarkets, IGA Bowen Hills, ALDI x2, Woolworths 0.05) totalling 200.00.
- No "SPECIAL.GIFT" charge for the Load: no -200 bank line near 11 Mar exists on any account, so the
  Load stays Unmatched (like card 7195's). The purchases have no notes or transactions yet.

### Repository
- No solution export is committed, because it contains the publisher's display name.
- The publisher unique name and environment URL are read from environment variables, never stored here.
- Statement files and parsed lines stay outside the repo (see `.gitignore`).

## 2026-11-25: cheaper note entry and reconciliation
Owner's request, to use less of the plan allowance:
- `scripts/create_transactions.py`: Claude turns the notes into a fixed-format file and the script does the
  lookups, duplicate check, order times and writes, instead of new Python per batch. Tested 2026-11-25: a dry run
  with a duplicate, a new row and a bad row (nothing written, every problem listed), then one test row written
  (all fields as expected, time one minute after the day's last row), a rerun found it, and it was deleted.
- `scripts/report.py`: `reconcile.py` and `cash_lines.py` print counts and the pairs for the owner (at most 15
  of each kind); every detail goes to a file outside the repo. Script output stays in the conversation and is
  re-sent every turn, so long lists were costly.
- Reconcile once at the end of every session, not after each import: `statement_import.py --apply` no longer
  reconciles unless `--reconcile` is given (the old `--no-reconcile` is now the default).
- `docs/decisions.md` is read only before changing the schema, flows, scripts or web page. The note-batch logs
  (32 sections) moved to `docs/decisions-archive.md`; text unchanged, checked line by line.

## 2026-11-25: CLAUDE.md split into topic files
- Owner's request, to use less of the plan allowance: CLAUDE.md (58 KB) was sent with every turn of every session.
  It now holds only the rules every session needs (16 KB) and a table of topic files in `docs/`: entering-notes,
  statement-import, reconciliation, planned-transactions, web-page, outstanding. A session reads the one its task
  needs. The text was moved unchanged (checked line by line); only the links and the "keep this file current" rule changed.

## 2026-11-25: Sonnet as the default model
- Owner's request, to use less of the weekly plan allowance: Opus uses up the limits faster than Sonnet
  (https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan).
- Set in the committed `.claude/settings.json` (`"model": "sonnet"`), not `settings.local.json`: a cloud session
  starts from a fresh clone, so a git-ignored file would not reach it. The model name is not sensitive.
- Claude cannot change the model of its own session, and a Sonnet subagent run from an Opus session would still
  pay for the Opus turns, so the rule in CLAUDE.md is to stop and suggest `/model opus` when the rules are unclear.
- Check in the next new session (`/model`) that it starts on Sonnet. A model chosen when starting a cloud session
  in the app may take precedence over the file.

## 2026-11-23: why linking is slow

- Measured: every Web API call through the proxy takes about 1 second, whatever its size. A `reconcile.py` dry run
  is 15 reads, 17 seconds. One `split_match.py --apply` makes about 12 to 15 calls (lock, match, line status, two
  rollups, transaction status, release), about 25 to 30 seconds, so 27 transactions took 13 minutes.
- Time grows with the number of writes in a run, not with the size of the tables: reads are paged 5,000 rows at a
  time and the matching is in memory.
- Removing the lock would save only its 6 calls per run and lose the protection for parallel sessions, so it stays.
- `split_match.py --batch` (owner's request): all transactions in one run. It reads the transactions and lines with a
  few `In()` filters, checks the whole batch before writing anything, takes the lock once, and recalculates and sets
  each line once after its matches (a line shared by two transactions in the batch is shared out in order). The line
  step is in a `finally`, so after a failed write the lines still show what was written and a rerun cannot allocate
  them twice; the line status comes from the recalculated Allocated Amount. A transaction that already has matches
  gets its rollup recalculated first (one rollup each), as before.
- Tested 2026-11-23 on four temporary transactions against three open 8 Jul lines (one line shared -20 / -10, so
  Partly Matched), then removed: all four Reconciled, lines correct. 28 calls, about 26 seconds plus one proxy drop
  (a dropped call costs about 25 seconds: the proxy cuts it after 10 silent seconds and `dv.py` waits 15 before the
  retry). The old way made about 15 calls per transaction.

### W Support series (2026-11-25)
- Created the weekly Monday W Support series ($1,000, Flex, Support Payments, Auto) from 23 Nov 2026, because the
  earlier one was missing. Payee: the flow sets Payee from Subject, so "Joint Main" is only in the Description.
  Pending: let the flow take Payee from the appointment (needs a flow change, Opus).

## 2026-11-26: inbox run, Kogan screenshot

- `statement_import.py` accepts a statement of kind "Screenshot" (Source Type and line Source Screenshot), so app
  screenshots go through the same compare and placeholder path as mid-cycle exports instead of hand-written rows.
  Used for the Kogan app screenshot (no export exists between statements).
- The Drive connector shows `canEdit` and `canMoveItemWithinDrive` false on every file the owner uploads (also the ones
  already in Processed); only items it created itself (the Mid-cycle folder) are true. A move tried on 2026-11-27 failed for
  all five files: "The request's OAuth scopes do not allow moving this file." The allow rules in `.claude/settings.json` only
  skip the prompt; they cannot widen the connector's access. The 21 Nov cloud session (ANZ NZ Go import) moved its PDF with the same connector call
  (`update_file` with `parentId` = the Processed folder) and it worked, so the connector's Google access has since narrowed
  (most likely a reconnect). Until the owner reconnects Google Drive with full access, the files stay in the inbox and the
  owner moves them; checked again 2026-11-28 (AustralianSuper CSVs and payslips: `canEdit` and `canMoveItemWithinDrive` false).
  Decision (owner, 2026-11-27): statement imports run from the Windows desktop session, which renames and moves the
  files on the mounted `G:\My Drive\Statements` with PowerShell; cloud sessions only report the names.
- The 23 Nov AMEX "DIRECT DEBIT RECEIVED" +1,000 and the 24 Nov Flex "PAYMENT TO AMERICAN EXPRESS" -1,000 were paired as a
  transfer by hand: `reconcile.py` did not pair them (another -1,000 Flex line the same day, W Support). Same for a 0.01
  test transfer between Everyday and Growth Saver on 25 Nov.
- Pending: `reconcile.py` could pair a card payment when the line descriptions name the card ("AMERICAN EXPRESS") even with
  a same-amount rival on another payee.

## 2026-11-28: outstanding items reviewed with the owner

- **Keep components deleted** (owner): the Keep-to-Dataverse flow idea is abandoned, the web page replaced it. The
  environment variable `lzw_KeepInboxSheetId` (with its value) and the connection reference
  `lzw_FinanceTrackerGoogleSheets` were deleted after checking that no flow used them. The Google Sheets connection
  itself (in Power Automate, not a solution component) is left. `build_flow.py` now holds only the helpers that
  `build_recurring_flow.py` uses; `verify.py` checks the two are gone.
- **Payee on Planned / Recurring Transactions** (flow change): text column `lzw_payee` (Payee, 200) on `appointment`
  and `recurringappointmentmaster`, on both forms and views, in the solution (`build_appointments.py`). The flow sets
  Finance Transaction Payee = the appointment's Payee, else its series' Payee, else the Subject
  (`build_recurring_flow.py --update-on`). Like the lookups, the platform does not copy Payee from a series to its
  existing instances (checked after patching six series), so the flow reads the series. Series Payees set from the
  owner's 26 Nov list: Rent, Health Insurance, W Support, Broadband, Utility (Electricity/Gas), YouTube Premium.
- **`statement_compare.py --apply` removed**: every import writes through `statement_import.py`, which uses the same
  `compare()` and `line_body()` and has run on real rows many times, so the second write path (one POST per line, AUD
  only) was not needed. The CLI only prints the comparison.
- **Editable grid in the solution** dropped (owner rarely edits in the app).
- **AustralianSuper lines**: all 313 are handled (300 Ignored, 13 Transfer), so the old pending item was removed.
- **Identical same-day lines**: `reconcile.py` already treats identical lines and transactions as interchangeable
  (transfers and transaction-to-line pairs), so that item was removed.
- **"Income Tax 82,434.30 AMEX"** (25 Nov note): not a single row; it is spread over the contract payments of that
  financial year to show net income (owner).
- `reconcile.py` now lists each line a Bank Rule fits in its details file (`rule:` with the rule, payee and category).
- Reminders (scheduled tasks in the cloud session): 5 Dec 2026, chase the third Duolingo repayment; 4 Jan 2027, import
  the Wise export after the Thailand trip.
- **Later the same day (owner's answers):**
  - Bank Rules: the six Supermarket Slayer 8979 lines that fit a rule were created as Finance Transactions (Groceries,
    payee from the rule, Mine) with `create_transactions.py` and matched with `split_match.py --batch`. The AMEX and
    Wise lines of March 2026 are left: they are before the change in the owner's finances and matter little for analysis.
    The three 8979 Coles lines (no rule) and its Load stay Unmatched.
  - Web page: no Transfer or foreign cash entry will be added. Transfers come from the statement imports; foreign
    spends stay in the notes and are entered with the Wise import through Claude Code.
  - "Hotel Deposit" (15 Oct): a card hold that was cancelled. Nothing to enter.
  - The 24 Oct "Taxi from Home to Airport" correction was reverted (owner misread it): project China Yunnan Trip, Mine.
  - **Payee copied from series to instances:** the platform copies a custom series column to its instances only when the
    series column's `LinkedAttributeId` is the instance column's MetadataId (Microsoft Learn, "Link custom columns of the
    recurring appointment master and appointment tables"). Amount and Payment Type were already linked; Payee was not,
    which is why the first patch did not reach the instances. `build_appointments.py` now sets the link (PUT of the
    column definition). Re-patching each series' Payee then filled all its open instances (W Support 53, Rent 53,
    Health Insurance 52, Broadband 14, Utility 15, YouTube Premium 14). The lookups (Paid From, Finance Category,
    Transfer To) are not linked; the flow still reads them from the series.
  - Paid From, Finance Category and Transfer To were linked the same way (owner). Before the change every open
    instance had them empty (none had its own value), so each of the 16 series was re-saved with its lookups: every
    open instance now matches its series. The flow keeps its fallback to the series.

## 2026-11-29: category from keywords on the web page

Owner asked the web page to set the Category from known starting words. The words were taken from the 1,441
non-transfer FTs: a first word (or first two) used at least twice with one category at least 80% of the time; the owner
removed "Snacks for" and the cuisines (Thai, Japanese, Korean, Chinese, Indian: future notes read `Lunch Korean`).
They live in a new multiline column **Keywords** on Finance Category (owner's choice, so they are edited in the app,
not in the page). Longest phrase wins. Claude added `Parking Fine` (Parking Fines) and `Uber Eats` (Food and Soft
Drinks) so the longer phrase beats `Parking` and `Uber`, as the entry rules say. The Create form never overwrites a
category the user picked; bulk entry now sets Category too (it was empty by design before), shown as a dropdown in
the preview grid so missing ones can be filled before saving.


## 2026-12-02: bulk entry above the form, account word and bracket notes

Owner moved Bulk entry above the New transaction card (it is used more often). Bulk lines now take
`... Amount [A|AA] [Account] [Project] [(Notes)]`: the account is the single word after the amount (and the flag)
matched exactly to a Short Name, so a project can follow the account on the same line, and text in brackets at the
end goes to Notes (for example a reminder to change the FT's date on reconciliation). Because a project name can hold
a number (`MVP Summit 2026 Trip`), the amount is no longer simply the last number: it is the last number whose
following words read as flag, account, project; with none, the old rule (last number) applies and Check flags it.
- Same day: a typed project year (2006 for the MVP Summit 2026 Trip) gave "project not found" and the row would have
  been saved without its project. The preview now reads a near-miss name as the closest project (edit distance) and
  shows Project as a dropdown, so the owner can check or pick it before saving.

## 2026-12-03: posted-date lines and instructions in Notes

- **Final statement over a Transaction List placeholder**: the ANZ Transaction List gives the posted date only, the
  statement gives the effective date (up to 4 days earlier). The Everyday import found 16 "new" lines, of which 14 were
  already there under their posted date; the compare matched on the effective date and on running balance (which
  differs when the export orders a day's lines differently). `statement_compare.py` now matches a row dated the line's
  posted date, and a same-day row with another balance, one for one (Bank Reference and Posted Date must agree where both
  sides have them, so a redated row is not taken again on a re-run). Such rows are updated and redated to the effective
  date, so Transaction Date stays the purchase date on every account. Balance was dropped from these two steps because
  one-for-one counting already keeps identical lines apart.
- **Instructions in FT Notes** (owner): the owner can leave an instruction for Claude Code in a Finance Transaction's
  Notes, carried out when it is reconciled (Reconciliation rule 8). Claude replaces the instruction with a record of
  what was done, so it is not carried out twice. An instruction tied to reconciliation waits until a line fits.
- **Crunchyroll from the flow**: the Nov FT came out in NZD 6.66; it was converted to AUD 5.43 like the Oct one and
  linked by hand, then set Reconciled (rollup difference 0).
- Later the same day (owner): a cloud session **copies** imported statements into Processed under the new name (the
  connector cannot move, rename or delete the owner's uploads) and the owner deletes the inbox files. Instructions in
  Notes start with `CC:`; the web page explains this in a tooltip next to Notes (a hover or tap tooltip rather than the
  click-to-open help paragraph of Bulk entry, so it stays out of the way of the form). The two MVP trip FTs are paid
  from Flex Saver as entered and wait for the Dec statement.
- Interest credits (owner): their FTs are always created on import without asking (statement import rule 11), unlike
  other Bank Rule lines, which wait for the owner's go-ahead. They are linked by hand because the line text never
  contains the Payee.

## 2026-12-05: wait for the web deployment

The Pages deploy failed twice in a row on GitHub's side (4 and 5 Dec: "No artifacts named github-pages", then "Deployment
failed, try again later") while the merge itself was fine, so the owner saw an old page. Rule in `CLAUDE.md`: wait for
the run, retry up to 3 fresh `workflow_dispatch` runs. "Re-run failed jobs" does not work here: the second attempt found
both attempts' artifacts and failed with "Multiple artifacts named github-pages". The same rule is in the time tracker
repo's `CLAUDE.md`.

## 2026-12-06: Dataverse CLI for single lookups

- **The Dataverse CLI (`dataverse`) is allowed for its data and `api` commands; `dataverse mcp` stays banned.** The
  earlier rule left out the CLI together with the MCP server, but only MCP tool calls are billed in Copilot Credits
  (since 2025-12-15, for agents built outside Copilot Studio). The CLI's other commands call the Web API like the
  scripts do.
- Measured in a cloud session (same reads both ways, three rounds): count, get one row, a top-5 query and a 59-row list
  took 1.5 to 2.7 seconds with the CLI against 3.7 to 4.8 seconds with a Python script, and the commands were 52 to 131
  characters against 228 to 301 for the scripts. The CLI printed more: the 59-row list was 5.3 KB as a table and
  10.3 KB as `--json`, against 2.0 KB from a script printing only the names.
- So the CLI is for one-off lookups and single edits; loops, batch writes, JSON rewriting, schema and long lists stay
  in the scripts.
- The cloud environment's setup script installs it and sets `DATAVERSE_TELEMETRY_OPT_OUT=1`.
- The application user was renamed **Power Platform Dev Automation** (Entra app registration and Dataverse app user)
  because the same identity serves other projects.

## 2026-12-07: foreign amounts and date line defaults on the web page

- **The web page takes foreign amounts** (owner; this reverses the 2026-11-28 answer that it would not). During a trip the
  owner enters spends in THB and wants the trip budget in AUD, so the page saves Original Amount / Currency and an AUD
  Amount estimated from the currency's exchange rate. The rate lives on `transactioncurrency.exchangerate` (units per
  1 AUD, the platform's own column, already the project's convention) rather than a new column: THB was set to
  22.238945 (AUD 312.54 = THB 6,950.56, the owner's figure for a Wise payment). FTs keep row currency AUD, so changing a
  rate moves nothing already stored. No rate goes into Notes: the estimate is replaced on reconciliation.
- **Same foreign amount** match: a transaction with a foreign Original Amount and no matches yet pairs with a line of the
  same original amount and currency (score 0.95, between same amount and the line-original-equals-AUD rule). Confirming
  it sets Amount to the line's AUD, in `reconcile.py` as for estimated Planned Transaction FTs, and on the page.
- **Date line defaults**: `<date> [currency] [account] [project]` applies to the lines below until the next date line;
  a line's own currency, account or project wins and `NoProject` clears the project. A line with a leading date starts
  without defaults, so a pasted dated line never inherits a trip's currency.
- Keyword `parking fines` added to Parking Fines: "Parking Fines ..." read as Parking, because a keyword matches whole
  words and only `Parking Fine` was there.
- Keyword `dentist` added to Health (owner, 2026-12-07).
- Keyword `Bar Entry` added to Entertainment, as Club Entry (owner, 2026-12-07).

## 2026-12-07: card payments with a same-amount rival

- `reconcile.py` missed the 23/24 Nov AMEX payment because the AMEX side, "DIRECT DEBIT RECEIVED",
  was not a transfer description, so the card line never became a candidate; the tie-break on a description that names
  the card already existed. "DIRECT DEBIT RECEIVED" was added to the transfer descriptions. A plain bank "DIRECT DEBIT"
  (a bill) still is not one. With no description naming the card, two same-amount counterparts are still left for the
  owner.
- Offline tests: `python -m unittest discover tests` runs `reconcile.py` as a dry run on stub Dataverse data (no
  sign-in needed).

## 2026-12-07: the flow converts non-AUD Planned Transactions

- Outstanding item 17 (owner approved). The Crunchyroll series is NZD and its FT was converted by hand each month.
  The flow now reads the appointment's currency row (per-item List rows on `transactioncurrencies`) and, when it is
  not AUD and has a rate, writes Amount = abs(Amount) / `exchangerate` rounded to cents (`formatNumber(..., 'F2')`),
  Original Amount / Original Currency = the foreign figure and currency, row currency AUD, and the rate in Notes.
- The rate is the platform's (units per 1 AUD), changed only when the owner asks, as for the web page's estimate.
  The bank's NZD line is matched on Original Amount; the AUD figure is an estimate, as on any foreign entry.
- A currency without a rate (or AUD, or none) keeps the old behaviour.
- Applied to the live flow on 2026-12-08 (owner approved). The scripts still named the connection reference
  `lzw_FinanceTrackerDataverse`, which no longer exists; the flow uses `lzw_MicrosoftDataverse`, so the first run
  failed after turning the flow off. The scripts and docs now use `lzw_MicrosoftDataverse`; the update was applied
  with it and the flow turned back on.

## 2026-12-08: the Salary category was renamed

The Finance Category "Salary and Contract Income" was renamed "Salary" in Dataverse on 2026-11-29 (same record, created by
`seed.py`). `payslip_link.py` failed on the old name; it and `contract_link.py` now take "Salary" and fall back to the old
name, `seed.py` seeds "Salary" (so a rerun does not create the old one again), and the docs say Salary. `web/index.html`
still lists "Salary and Contract Income" in `FC.planned`; harmless (that list filters expenses and Salary is income), so it
was left until the next web change.


**Pending lines replaced when they post** (owner, 2026-12-09). Is Pending existed but no import cleared it, and a
pending screenshot row was only replaced on the same date and amount, so a line that posted on a later date (Kogan dates
by processed date) or for another amount (a hold, a tip) was created again. `statement_compare.compare()` now matches a
pending row to its posted line within -1 to +7 days (same amount first, then same description), closest date first,
and `statement_import.py` updates it (date, amount, Is Pending = No, statement). Seven days covers the posting delays
seen so far; a pending row older than that stays in "Pending Lines" for a manual check rather than risk a wrong pair.

## 2026-12-09: Wise 2021 to 2025 imported

- The owner uploaded full-year Wise exports for 2021 to 2025 (account opened 14 Oct 2021); 858 lines, no FTs, not
  reconciled (owner: old statements).
- 2021 and 2022 were NZD only, so the file had no AUD rate: `wise_lines.py --rates` takes one from the other years'
  exports instead of failing, but only where the year's own file has none, so a year's figures do not depend on
  later uploads when it has its own rates.
- A payment in AUD from a foreign balance (16 NZD-funded spends in Australia in Oct to Dec 2023, a 2022 transfer, a
  2025 SGD payment) was estimated at another payment's rate, although the CSV gives the AUD exactly. It is now the
  target amount plus the fee at the payment's own rate, and such payments also count as rates for that currency
  (closer in time than the old fallbacks: 2025 SGD rows use 0.8616 from 31 Dec 2025 instead of a cross rate of 0.8102).
  No "Wise 2026" line is affected (none paid in AUD from a foreign balance), so it was not re-parsed.
- Four original currencies were missing (FJD, VND, CZK, TWD), so the import stopped; they were added with the Wise rate
  of the last row in each, rather than leaving Original Currency empty.
- A per-currency balance replay of all exports goes negative from the first row: transfers paid straight from a bank
  have no "money added" row. So the Wise statements have no balances and completeness is checked by Wise ID only.

## 2026-12-09: ANZ Plus Flex Saver Nov 2024 to Mar 2026 imported

- 17 statements from the Inbox (account opened 6 Nov 2024), 67 lines, no FTs, not reconciled (owner: old statements).
  The owner then asked for Interest FTs: 47 created (Flex Saver 17, Growth Saver 30, "Credit Interest" / "Bonus Credit
  Interest", Payee ANZ) and linked with `split_match.py --batch`, difference 0. Rule 11 applies to old statements too.
- The gap check over all Flex Saver statements found the 30 Nov 2026 statement's running balances did not chain: 9 rows
  first created from the mid-cycle Transaction List kept its line numbers and balances (posted-date order), because the
  final import found them as existing and did not refresh those fields. They were patched to the PDF's values (no links
  touched). The importer was not changed: a later final statement should be followed by the same chain check.
- Outstanding item 14 assumed the pre-Apr 2026 ATO payments came from Flex Saver; these statements show none. A search of
  every imported account found all 7 on ANZ Plus Everyday (BPAY TO TAX OFFICE PAYMENTS, same amounts). The AMEX and HSBC
  "TAX OFFICE GPO" lines in Fortitude Valley are a venue, not the ATO. Left unpaired (no reconciliation of old statements).

## 2026-12-09: ANZ Access Advantage Personal Nov 2023 to Mar 2024 imported

- The owner's classic ANZ account (014274-653423393) had no Bank Account: created "ANZ Access Advantage Personal"
  (`AccessPersonal`, Everyday, bank ANZ, AUD). The name keeps "Personal" because "ANZ Access Advantage" alone is the
  payee of the joint-account payments (Support Payments).
- 3 statements (8 Nov 2023 opening 0 to 28 Mar 2024 closing 0), 70 lines, no FTs, not reconciled (owner: old statements).
  New parser `anz_access()`; the layout differs from ANZ Plus (see statement-import.md).
- The account received the Paxus pay of 20 Nov to 18 Dec 2023 (5 lines), so outstanding item 20's "paid elsewhere"
  advices before 13 Dec 2023 are here. Its own transfers out went to the joint account 014010 654872334.
- No ATO or tax payment in these statements (the pre-Apr 2026 ones were found on ANZ Plus Everyday, outstanding item 14).

## 2026-12-10: Wise split into one account per balance

- The owner asked first for the Wise lines to add up to the app's balance (13.97 AUD). A replay of all exports found
  card refunds into foreign balances skipped as REFUNDED (they are money in; Wise marks the refund row, not the
  payment), and 21 transfers paid straight from a bank with no money-added row. Both are now lines.
- A single AUD account then needed a yearly exchange difference line (spends from foreign balances at estimated rates
  never net to the AUD converted; 122 AUD over five years). After an example the owner chose one account per balance
  instead (decision card), keeping the AUD lines as they were: 748 AUD lines stayed (176 reconciled), 419 foreign
  lines and the 4 FX lines were deleted and rebuilt in nine "Wise <CCY>" accounts (493 lines with the 29 conversion
  pairs). 4 FTs linked to moved lines were re-linked (two were split AUD + JPY payments, two foreign) and set
  Reconciled by hand; 3 money-added lines paired with ANZ transfers were re-paired.
- Why it works without estimates: each balance is exact in its currency, conversions are transfers, and the FT keeps
  its own AUD (web page estimate at the platform rate, or the line Notes' Wise-rate estimate for old lines).
  `reconcile.py` now pairs a foreign line only on the foreign amount and does not overwrite the FT's Amount; transfers
  into a foreign balance from an ANZ account pair on the AUD sent (the line's Original Amount). Before this guard a
  0.01 SGD money-added line was paired with a 0.01 AUD ANZ payment.
- The bank-funded test uses a 2-day window because a top-up often lands just after the transfer it pays for
  (5 Mar 2024: transfer 04:36, money added 04:38); with 4 days a later top-up is taken as the funding.
- `statement_compare.compare()` keeps support for a `recalculated` line (update by reference whatever the amount), made
  for the FX lines; nothing uses it now.


## 2026-12-10: Wise Interest returns entered by hand

Wise adds Interest returns to the AUD balance daily but leaves them out of the transaction export, which explained the
0.06 gap between Dataverse and the app. Owner's choice: one "Wise Interest <Month>" line and Income FT per month,
dated the 1st of the next month, and at every Wise import ask for the balance and the Interest overview screenshot to
tally (rule in the Wise section of `docs/statement-import.md`).

2026-12-14 (owner): each month's line is dated the 1st of its own month instead. Oct (0.02) moved to 1 Oct, Nov (0.03)
to 1 Nov (lines, Duplicate Keys and FTs), and Dec 0.01 to date entered on 1 Dec and linked.


## 2026-12-11: Old ANZ NZ Go statements

The 45 ANZ NZ Go statements from 19 Aug 2022 to 30 Apr 2026 were imported as old statements (no FTs, left
unreconciled), so the account now chains from opening 0. Two parser changes: the first statement's "START" period, and
no gap report when a period ends on the month's last business day and the next starts on the 1st with the same balance
(a period ending before a public holiday, such as Matariki, is otherwise flagged although nothing is missing).

## 2026-12-12: Forecast adjustments and the trip roll over

"Balance Adjustment" and "Leftover ... from
  Previous" FTs are not spending, so the weekly budget, its average and the trip budgets leave them out (matched by name,
  since the AUD cash adjustment is an Other Expense and the leftovers are Other Income with no category of their own).
  The monthly 60/20/20 is unchanged. The week before a trip now passes what it leaves to the trip budget from the trip's
  first day, read as "the trip's first date" rather than the Monday of its first trip week, so the trip row shows its full
  budget once the trip starts (owner's request: "Once that is the first date of the trip, roll over the budget from the last week").
- **Forecast in another time zone (2026-12-12)**: in Thailand (UTC+7) the page showed this week's allowance as 0.00. The
  Allowances are dated midnight Brisbane (14:00 UTC the day before), so in a browser behind Brisbane each one fell on the
  Sunday of the week before: 7 Dec got the 14 Dec Allowance of 0 and was taken for a trip week. Planned Transactions are
  now placed by their calendar date in Brisbane; FTs still use the browser's local time.

## 2026-12-13: Wise app statements preferred over the CSV export

- The owner uploaded the app's per-balance .xlsx statements and asked which format to use. Preferred from now on: each
  row has a running balance, so every file proves itself complete and the balance check needs no replay; amounts already
  include fees; IDs are the same as the CSV's (with `CARD-` for `CARD_TRANSACTION-`), so both formats can be mixed.
  What is lost (category, Wise's cleaned merchant name) is not used by reconciliation. `wise_lines.py` stays for older
  CSV exports. Pending: the first "Converted" row in the app format, to confirm `wise_app_lines.py` handles it.

## 2026-12-13: account balances on the web page and the Wise top-up check

- The owner asked for the current balance of each account under Bulk entry, worked out from the statement lines plus the
  transactions not yet linked, with a per-account choice of always shown or shown only when expanded. Starting point:
  the newest running balance or closing balance, because older statements are not all imported (the sum of all lines
  is only right for Cash and the Wise balances). Unreconciled transactions count only when dated after that point:
  earlier ones are either already on the statement but not yet reconciled, or stale (April 2026 AMEX rows).
- The choice of shown accounts is kept in the browser, not Dataverse: it is a display preference and needs no schema.
- The owner asked to be told when Wise is short for the next day's charge. A daily scheduled task (see "Wise top-up
  check" in `planned-transactions.md`) rather than Planned Transactions for the hotel charges, since the flow would turn
  those into duplicate Finance Transactions.
- First check against the apps (owner, 2026-12-13): Wise 1,409.96 vs 1,409.90 (the Wise app statement's running balance
  leaves out the interest returns, so the Interest lines are now added) and Flex 85,802.63 vs 86,802.63 (the 1,000 top-up
  to Wise that morning had no Flex line yet, so unmatched Wise "Money added" lines are now taken off Flex). After the fix:
  Flex exact, Wise 0.01 short = December's interest so far, entered on 1 Jan.
- Owner, 2026-12-13: "If the amount is exact match and there's no other potential ones around that date, link those."
  Applied in `reconcile.py` as a standing rule (Reconciliation rule 4, "Exact amount with no rival"), limited to the
  transaction's own account so an FT without an account is still checked by hand.
- Owner, 2026-12-13: when Linn's PC is offline, do not post a Remote Control request for the Inbox clean-up; tell Linn
  to delete the Inbox file by hand.
- Owner, 2026-12-13: every reconcile that auto-matches reports each linked pair (FT date, description, amount; line
  date, merchant, amount) so a wrong match can be flagged. `reconcile.py` prints them uncapped; sessions relay them.
- Owner, 2026-12-13: no exchange rate details in Finance Transaction Notes (the web page no longer adds
  `rate <Last Rate> (...)`); after entering FTs or importing statements, report the balance of each account involved.
- Owner, 2026-12-13: cash currency exchanges are recorded like Wise conversions, two paired lines and no FT
  (`cash_exchange.py`), so the exchange no longer shows as a transfer in a trip's list. The 12 Dec AUD 150 -> IDR
  1,714,000 Transfer FT was deactivated (not deleted) and replaced. Notes no longer say which balance paid.

## 2026-12-15: Wise running and closing balances backfilled

- Owner, 2026-12-15, asked to backfill the running balances from the Wise app statements zip (15 Oct 2021 to 13 Dec
  2026) onto the older Wise lines (imported from the CSV, which has no balance) and to set the closing balance of each
  yearly Wise statement. 1,189 lines got a running balance (15 already had one). 19 statements (2021 to 2025) got a
  closing balance, each checked against the sum of the account's lines to 31 Dec. The 2026 statements were left empty
  on purpose (see "Running and closing balances" in `statement-import.md`).
- The backfill showed the web page's "last line of the day" rule (the line whose balance no other line starts from)
  fails on a day that returns to an earlier balance (NZD 1,824.05 in and out on 15 Feb 2026 showed 1,824.05). It also
  showed Wise IDR 928,862 instead of 0 before the backfill. Now the day's end follows the chain from the opening balance,
  else opening + the day's lines. After the fix every Wise balance matches: Wise AUD 204.87 (unchanged), all others 0.
- A closing balance comes from the raw app rows, not the import's lines: Wise SGD on 31 Dec 2025 ended with a reversed
  5.17 card check that the import skips, so the last line's running balance (142.64) was not the day's end (147.81).


## 2026-12-17: THB Cash and the ATM fee split

- The owner withdrew THB 3,000 at an SCB ATM with the Wise card; Wise charged AUD 150.18, which includes the ATM's THB 250
  fee. Claude split the charge pro rata by THB (Transfer 138.63 for the cash, Expense "ATM Fee" 11.55) so the fee is
  an expense and THB Cash's Last Rate (21.640338) values later spends at the cash's true cost. Pending: link both to
  the Wise line with `split_match.py` when the Wise statement brings it. Done 2026-12-17 from the Wise connector line.

## 2026-12-17: TAGTHAi Easy Pay wallet

- Owner, 2026-12-17: opened the TAGTHAi Easy Pay wallet (KBank tourist e-wallet) on 16 Dec and asked for a new Bank
  Account and the top-up lines. The receipt shows a cash-only top-up of THB 394.80, fee 0. No THB cash was recorded, and
  THB 394.80 is exactly AUD 20 at 19.74, a KBank booth rate, so the top-up was read as AUD 20 of Cash exchanged at the
  booth and recorded with `cash_exchange.py` (Cash -20.00, TAGTHAi +20.00 / THB 394.80, no FT). The owner confirmed
  on 2026-12-17: AUD 20 cash paid at the booth.
- The wallet is treated as foreign cash (Account Type Other, currency THB, Last Rate). Rather than naming it "THB Cash",
  `cash_lines.py` now also treats any Account Type Other account in a foreign currency as cash; the Supermarket Slayer
  cards (also Other) are AUD, so they are unaffected. The dry run after the change created, updated and removed nothing.
- Owner, 2026-12-28: deactivate the account. Balance THB 0, every transaction reconciled, no open Planned or Recurring
  Transaction on it. Set Inactive like the EDC wristband.
  The AUD was one cent out from rounding (20.00 in, 20.01 spent), so on the owner's yes "Dinner Street Noodle" (19 Dec)
  went from 3.55 to 3.54, its first in, first out value (cumulative cents); FT, line and match changed, THB unchanged.

## 2026-12-17: Foreign cash spends at the account's last exchange rate

- Owner, 2026-12-17: every FT in a foreign currency on an account like THB Cash or TAGTHAi gets its AUD from the last
  exchange into that account before the FT. Until now the web page used the account's current Last Rate whatever the
  date, and `create_transactions.py` needed the AUD typed. New `scripts/fx.py` builds each account's exchange history
  from Conversion lines and Transfers in, and both the script and the web page now take the rate for the FT's date.
- Scope: accounts with a Last Rate only (cash accounts, TAGTHAi). Wise `<CCY>` and ANZ NZ Go stay at the platform rate,
  because their bank lines are in that currency and the Actual Amount rollup converts at the platform rate; another rate
  would leave a reconciliation difference.
- Friend cash paybacks are Transfers into a cash account valued at Last Rate. They reproduce the rate in use, so they
  are skipped as exchanges (otherwise rounding would drift the rate: CNY 100 = AUD 21.43 gives 4.666356, not 4.666043).
- Check of existing FTs: 27 on rate accounts, 1 differs ("Leftover IDR from Previous Trips", 0.08 against 0.09, valued
  at the ECB rate before the first IDR exchange). Left for the owner to decide.

## 2026-12-17: Wise lines from the Wise connector

- Owner, 2026-12-17: connected the Wise MCP server (claude.ai custom connector, read-only) and asked for Wise lines
  since the last import to be created from it and linked to the FTs entered through Claude, with a balance tally.
- What the connector gives: `wise_list_activities` (last 90 days only) with the Wise ID, merchant, merchant amount and
  the AUD charged (fee included), pending and declined states; `wise_list_multi_currency_accounts` with each balance's
  available and reserved amount. It gives no interest, dividend or Assets payouts (those filters return nothing), no
  running balance, no fee split and not which balance paid. So the Interest screenshots stay.
- Chosen: type the activities as Screenshot lines into "Wise <year>" (`wise_mcp_lines.py`), pending ones with Is
  Pending, and let the next app statement finalise them by Wise ID. Two script changes make that work:
  `statement_compare` rule 0 now updates (instead of keeping) a row found by reference and amount when the row is pending
  and the line is not, or when an export (CSV kind) meets a Screenshot row; `statement_import` sets the Bank Reference
  when it updates a row (a pending row typed without one gets the posted line's).
- Balances: the connector lines have no running balance, and the last running balance was on 13 Dec, the same day as 7
  of them. The running-balance base day used to skip every line of that day; now a Wise line on that day without a
  running balance is counted (`balance.py` and the web page). Interest lines were already counted that way.
- Tally on 2026-12-17: running balance 1,409.90 (13 Dec) + settled connector lines 13.21 + Interest lines 0.35 (Oct
  0.02, Nov 0.03, Dec 0.30) - pending holds 477.45 = 946.01 = Wise's available balance; reserved 477.45 = the three
  pending card payments. No interest was missing.

## 2026-12-17: Wise sync runs by itself after Wise FTs

- Owner, 2026-12-17: "Can you sync wise automatically when FT with Wise is created in Claude code?"
- Chosen: a standing rule (CLAUDE.md "Parallel sessions", "Wise connector" in `docs/statement-import.md`, the notes
  file steps) plus a `NEXT: sync Wise` line that `create_transactions.py --apply` prints when it wrote rows paid from a
  Wise account. The script cannot run the sync itself: the activity list comes from the claude.ai Wise MCP connector,
  which only a Claude session can call, so the session does it at the end of the batch.
- Limits: needs a session with the Wise connector on; the connector reaches back 90 days; it has no interest, so a
  few cents' difference is still reported and waits for the owner.

## 2026-12-22: Foreign spends valued by first in, first out

- Owner, 2026-12-22: use up the cash of one exchange at its rate before the next rate, with a mixed rate for a spend across
  two, so the AUD of the THB cash expenses equals the AUD exchanged; recalculate the trip's THB cash from the start. Then:
  the same for future expenses in any foreign cash, and in foreign currency held in Wise (a conversion or a merchant
  refund). This replaces the latest-rate rule of 2026-12-17.
- Exact tally: each AUD is the difference of two rounded running totals, not foreign / rate rounded, because rounding each
  spend leaves cents over. The cost is that equal amounts can differ by a cent.
- The wristband was revalued too: THB 2,360 of the cash went through it, so without it the cash would not tally.
  Its AUD balance was 1.57 at THB 0 before, 0.00 after.
- Other accounts start with transactions created after the owner's message; their old expenses keep their AUD.
- A Wise foreign balance is read from its lines. A refund has no AUD of its own, so it takes the rate of the purchase it
  refunds (as the owner chose for the Bali hotel). A conversion from another foreign currency uses the currency's exchange
  rate. Actual Amount still converts at the platform rate; the FT is set Reconciled anyway, as before.
- The web page keeps its latest-rate estimate rather than a second copy of the rule; `reconcile.py` corrects it.

## 2026-12-22: Waived split app debts reduce the friend's bills

- Owner's choice: keep the lunch and beers the friends paid at a discounted amount, rather than A$0 with my own bills raised
  to their full cost. The total is the same (what left my accounts) and each category still shows what was consumed.
- The remainder is valued at the AUD the offset shares cost me, not at the friend's bill rate, so the total tallies exactly
  (the bill rates would leave it A$1.09 short).

## 2026-12-24: Foreign ATM withdrawals no longer reach AUD Cash

- `cash_lines.py` matched "Cash withdrawal" in a Wise line's name (THB 3,000, AUD 150.18, 17 Dec) and generated an AUD Cash
  line as well as the THB Cash one, so AUD Cash was 150.18 too high (751.48). Bank lines in a foreign currency are now
  skipped. On the owner's approval the line was removed (by the script's own clean-up); AUD Cash is 601.30.
- Removing a generated cash line now reopens its counterpart only when that line's Status is Transfer: the Wise line is
  matched to its Transfer and ATM Fee transactions and has to stay Matched.

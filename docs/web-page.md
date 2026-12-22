# Web page and Keep Inbox sheet

The entry page and the retired Keep sheet layout it still accepts. Part of the project rules: read with [../CLAUDE.md](../CLAUDE.md).

## Web page (`web/index.html`)

A single static page, published with GitHub Pages by `.github/workflows/pages.yml`, for entering and editing
Finance Transactions. It has no build step and no dependencies.

- First tab **Transactions** (owner, 2026-12-05; it was two tabs, Create and View): Bulk entry, then the
  single-transaction form, then the date range and the transaction list, with reordering. Editing a row from the list
  opens it in the form (the page scrolls to it); saving, cancelling or deleting scrolls back to the list.
  The edit form has **Delete** (owner, 2026-12-04): after a confirm it deletes the transaction and returns to the list;
  it refuses one with any Reconciliation Match (remove the matches first).
- Second tab **Reconcile**: Finance Transactions with Reconciliation Status other than Reconciled, and Bank
  Statement Lines with Status Unmatched or Partly Matched (both active only), filtered by account and search.
  Both lists are newest first (owner, 2026-12-04); the suggested pairs are best first.
  Suggested pairs: same remaining amount (or, for a transaction entered in a foreign currency and not yet matched, a line
  with the same Original Amount and Original Currency: "same foreign amount", which sets the transaction's Amount to the
  line's AUD when confirmed; or the line's original amount equal to the AUD amount; or for an estimated transaction the
  same account and a shared payee word), the same account when the transaction has Paid From, within 4 days;
  best first, each row used once; a pair with another equally good candidate is flagged. Each pair has a
  checkbox, ticked by default except flagged pairs (never auto-confirm those). Confirm (one pair) or Confirm
  selected (the ticked pairs, one after another, stopping at the first error) creates a match with Method Rule. Manual: one transaction with several lines (each line gives its remaining amount)
  or one line over several transactions (each takes its remaining amount, the last takes the rest), Method
  Manual. Matches are Confirmed with Confirmed On. The page then recalculates the rollups
  (CalculateRollupField), sets the line to Matched (nothing left) or Partly Matched, and the transaction to
  Reconciled (difference 0, or "fully reconciled" ticked) or Partly Reconciled; an estimated transaction
  that is reconciled gets Needs Details = No.

- Third tab **Forecast** (owner, 2026-11-28; read only): one line per week, Monday to Sunday (browser local time; a Planned Transaction is placed by its date in Brisbane, `apDate`, so travelling does not move an Allowance into the week before, 2026-12-12), for
  the previous, current and next two weeks (columns: week, bills, day-to-day), with bills and day-to-day spending (no income or net:
  the owner finds them not useful weekly, 2026-11-28). Click a
  line to see that week's open Planned Transactions (done ones are left out, owner 2026-12-04: their FT is listed) and
  Finance Transactions, each tagged with how it counts. The lists of a week (and of a trip or the buffer) share fixed column widths (date,
  name, tag, amount), so they line up (owner, 2026-12-05).
  - **Day-to-day** = Expense FTs at Amount (before any Partner share) with no Project (trips are saved for separately),
    not Source Recurring, and not in a planned-bill category (Support Payments, Rent, Utilities, Insurance,
    Subscriptions, Fees and Charges, Investment, Car Maintenance, Transport, Tax, Salary and Contract Income) or a
    one-off category (Fines, Parking Fines, Legal and Professional). The lists are `FC.planned` and `FC.oneOff`.
  - **Allowance** = the week's Planned Transactions with Payment Type Budget ("Weekly forecast and allowance" in
    `planned-transactions.md`); they are not counted as bills. A week without one falls back to the average weekly
    day-to-day spending of the last 13 complete weeks, leaving out weeks with none (trip weeks). Past and current weeks show what was spent of it (left or over); the current week counts the larger of
    the two; future weeks count the allowance.
  - **Roll over** (owner, 2026-12-01; computed, nothing stored, so a late FT changes it at once): from `FC.rollFrom`
    (Mon 23 Nov 2026) what a week leaves, or overspends, is added to the next week's allowance (the row shows the totals,
    for example 1,276.37 left; opening the week says how much was rolled over). A **trip week** (its Allowance is 0 while a Finance Project with a Budget Amount runs) passes the
    roll over it receives, and its own day-to-day spending, to that trip's budget instead; the week after the trip gets
    what is left (or over) of the trip budget. Only weeks up to the current one pass anything on, except that from the
    trip's first day (owner, 2026-12-12) the week before the trip passes its roll over into the trip budget at once (Sat
    12 Dec for the Thailand EDC Trip, not Mon 14 Dec); that week's details say how much went to the trip. `fcRoll` in `web/index.html`.
  - **Not counted** (owner, 2026-12-12): Finance Transactions named "... Balance Adjustment" (for example "Cash Balance
    Adjustment") or "Leftover <CCY> from Previous ..." are tagged "adjustment" (shortened from "adjustment, not counted", owner 2026-12-12): they are left out of the
    day-to-day spending, the past average, the roll over and the trip budgets (`isAdjust` in `web/index.html`). The monthly
    60/20/20 still counts them.
  - **Bills** = the week's bill FTs plus its open Planned Transactions (a done one already
    has its FT). Open Planned Transactions with Transfer To (the ATO payments) are added to bills as transfers. FT
    Transfers between own accounts are listed but not counted.
  - **Monthly 60/20/20** (owner, 2026-11-28): from April 2026, newest first, each month's income (Income FTs) and the
    share of it spent on Needs and Wants (Expense FTs by their category's **Budget Group**; an expense whose category has
    none counts as a want) at full **Amount**: Partner's share is my expense, spent on Partner, who does not pay it back
    (owner, 2026-11-28; My Cost and Partner Share are only for information), and Savings = income left over (Savings-group expenses such as Investment shown as
    "invested"). Targets 60 / 20 / 20: green when needs and wants are at or under, savings at or over. Transfers are left out.
  - **One-off buffer** (owner, 2026-11-29): below the weeks and trips (the last row, owner 2026-12-01), a collapsible row like a week: weekly amount and start; the
    one-offs taken with weeks to full below; pot / cap (3,000, `FC.bufferCap`) with what is left to go (or short); opening it lists
    those one-offs. The pot = the "One-off buffer" Planned Transactions (Payment Type Budget) dated up to today, each
    adding at most what the cap still allows, less the one-off expenses (`FC.oneOff`, no Project) from the first
    instance on ("One-off buffer" in `planned-transactions.md`). Budget Planned Transactions with that Subject are left
    out of the week's allowance and tagged "one-off buffer" in the week's list.
  - **Trip budgets** (owner, 2026-11-29): among the weeks (owner, 2026-12-01): before a trip and during it, just before the
    first week that starts after both this Monday and the trip's first day; once it has ended, before the first week after
    its End Date (1 Dec: previous, this, next, trip, week after; during the trip: previous, this, trip, next, week after;
    4 Jan: previous, trip, this, next, week after). One collapsible row per Finance Project with a **Budget Amount**
    whose Start and End Date overlap last week to the week after next, laid out like a week (no heading; budget = Budget Amount plus the roll over, see "Roll over"): the project
    name with its dates; left per day with days left below (from today or the start, to the End Date inclusive); spent /
    budget with left (or over) below. Spent = every active Expense FT of the project at Amount, any date. Opening the row
    lists all the project's active FTs; income, transfers and adjustments are tagged just "income", "transfer" or "adjustment" (owner, 2026-12-13; still not counted). Nothing shows when there is none.
    Project FTs stay out of the weekly allowance. A week's trip and one-off FTs are only listed (tagged) when the week is
    opened: the trip and buffer rows count them (owner, 2026-11-29).
  - **Balances**: the closing balance of each account's latest statement that has one (employer accounts and zero
    balances left out; super shown, not in the total). **AMEX**: the last closed statement (name without "to") less
    every credit line since, and the latest balance. The AMEX exports have no due date: the bill is paid by direct debit
    from Flex Saver on the 23rd of each month, the due date is the 27th (owner, 2026-11-28).

- **Balances under Bulk entry** (owner, 2026-12-13): a card between Bulk entry and the form with each account's current
  balance (`balLoad` / `balRender` in `web/index.html`; `scripts/balance.py` does the same from the command line).
  Balance = the latest known balance (the running balance of the account's newest line when it is on or after its latest
  statement, else that statement's Closing Balance), plus the lines dated after it, plus the active **Unreconciled**
  Finance Transactions dated (local day) after it: Paid From out (Income in), Transfer To in. Cash accounts have no
  balances: the sum of all their cash lines plus the transactions with no cash line yet (Bank Reference `FT-<id>`, with
  `-in` / `-out` on transfers). Wise lines have no Line Number: the day's end is found by following the chain of running
  balances from the opening balance (the starting point plus the lines before that day, Interest lines left out),
  because a day can come back to an earlier balance (money in and straight out); when the chain breaks (a merged card
  payment carries its last row's balance, a skipped reversed card check) it is the opening plus the day's lines.
  `balance.py` does the same (`day_end`). A foreign account is in its currency (line Original Amount when it is in that
  currency, as on foreign cash lines, with the sign of Amount because cash lines keep it positive, else Amount; a transaction's Original Amount in that currency, else Amount x the
  account's Last Rate), with the AUD at its Last Rate or the currency's rate. "incl. ... not on statement (n)" lists those
  transactions on hover. Two additions (owner, 2026-12-13): Wise interest lines (Bank Category Interest, no running
  balance) are added even when dated before the running balance, because Wise's running balance leaves the returns out
  (Wise read 1,409.96 against a running balance of 1,409.90: 0.05 entered for Oct and Nov, 0.01 for Dec so far); and a
  Wise "Money added from" line still Unmatched and dated after Flex's starting balance is taken off Flex (top-ups come
  from Flex; listed as "Wise top-up (Flex line not imported yet)"). A Wise line on the running balance's own day with no
  running balance (typed from the Wise connector or an app screenshot) is also added (2026-12-17). Employer accounts are left out. A star per account: filled = always shown, empty = only under
  "Other accounts" (collapsed; accounts at 0 are left out there). Kept per browser in localStorage `ft_balpins` (account
  ids); default Flex, AMEX, Wise, Cash, IDR Cash (short names). Loaded at start and after Save all, Add/Save and Delete;
  Refresh reloads it. Partly Reconciled transactions are not added, and an unreconciled one dated on or before the
  starting balance's date is taken as already in it (old unreconciled AMEX rows from April 2026 would otherwise count),
  except on the day of a running balance (Wise): that day's lines are known, so a transaction of that day counts unless
  one of them has its amount (2026-12-13: two Wise spends entered after the morning's import).

- **Notes tooltip** (owner, 2026-12-03): an ⓘ next to Notes on the form shows, on hover or on a tap (tap elsewhere or
  Escape closes it), how to write an instruction for Claude Code: start it with `CC:`, one per note, say where the bank
  line is, give the amount as charged and the right Paid from, and use the purchase date for a late entry
  (Reconciliation rule 8). The ⓘ next to Bulk entry works the same way (owner, 2026-12-03, replacing the help paragraph
  that expanded on click) and holds the line formats, including that instructions go in the brackets. Both icons use the
  accent colour; the box is green. Any `.tip` element behaves like this: `placeTip` keeps the box on screen and opens it
  below the icon when there is no room above (under the sticky header).
  The Forecast tab's explanation (allowance, past average, roll-over) is behind the ⓘ next to "Weekly forecast (Monday to
  Sunday)" (owner, 2026-12-13), with its Reload as a ↻ icon button right after it.
- The page is public, so it contains no environment details. On first use it asks for the Dataverse URL,
  tenant ID and app ID and keeps them in the browser. Never put those values in the file.
- Sign-in is the owner's own Microsoft account (authorization code flow with PKCE) through the app
  registration "Finance Tracker Web". Rows are created as the owner, not as the automation identity.
- **Loading** (owner, 2026-12-07): the page shows the Transactions tab at once, its lists filled from the reference data
  cached in the browser (`ft_ref` in localStorage: accounts, categories with keywords, projects). Add, Delete, Preview,
  Save all, Load and the Reconcile and Forecast tabs stay disabled until the fresh reference data is in; values typed
  meanwhile are kept (the lists keep a chosen value when they are refilled).
- **Expired session** (owner, 2026-12-07): a token is renewed in the background: refresh token, then Microsoft sign-in in
  a hidden frame with `prompt=none` (`silentSignIn`; the page does nothing when it runs inside that frame). Only when
  both fail (Microsoft session ended, or the browser blocks the frame's cookies, as Safari does) does the page go to
  the Microsoft sign-in page, after saving the new transaction and the bulk lines being typed (`ft_draft` in
  sessionStorage), which come back on return. Returning to the tab renews an expired token straight away.
- **Account hint** (2026-12-16): the page keeps the signed-in account (`upn` claim of the access token, `ft_hint` in
  localStorage) and sends it as `login_hint` on both the hidden-frame and the full-page sign-in. Without it, a browser
  signed in to more than one Microsoft account fails the hidden frame (AADSTS16000) and stops at "Pick an account".
  Microsoft still limits a web page's refresh token to 24 hours, so a renewal through Microsoft sign-in is needed
  once a day; with the hint it goes through without a prompt while the Microsoft session lasts. Sign out and
  "Forget these values" clear the hint.
- The time part of **Transaction Date** is the order within a day. A new row for today gets the current
  time; for another day, one minute after that day's last row. Reordering hands the day's existing times
  out again in the new order. Bulk entry saves the rows of a day 10 minutes apart in the pasted order
  (closer together if they would pass midnight).
- Bulk entry's format help is behind the info icon next to its heading (shown on tap). The preview grid shows the date as d MMM (2 Nov), Share as
  Mine, A or AA, the account by its first Short Name (Everyday, Flex, AMEX ...), and Category as a dropdown of names
  without the parent; Check lists a row's problems (no amount, unknown flag, account or project not found, skipped).
  Merchant, Project, Notes and Check are shown only when at least one row has a value in them. Project is a dropdown too
  (owner, 2026-12-02): a project name that is not exact is read as the one project within a few characters of it
  (1 per 8 characters, at least 1, and no other project as close), so `MVP Summit 2006 Trip` becomes `MVP Summit 2026 Trip`
  and Check says so; a name with no close match leaves the dropdown empty, outlined in red, counted in the info line,
  to be picked before saving (a row saved with it empty has no project). Exact account and project names are tried on
  every number before a near miss, so a near miss never moves the amount.
- **Foreign amounts** (owner, 2026-12-07; replaces the 2026-11-28 decision that the page would not get them): the form
  has **Original amount** and **Original currency** (the currencies other than AUD). Typing them fills Amount (AUD) while it
  is empty or was filled this way: original / the currency's exchange rate in Dataverse (`transactioncurrency.exchangerate`,
  units per 1 AUD, set when the owner gives a rate; THB 22.238945 from AUD 312.54 = THB 6,950.56 on 2026-12-07), rounded
  to cents. A currency without an original amount is not saved; the currency stays chosen for the next row. In bulk
  entry the amount takes a currency code glued in front (`THB4839.06`, `AUD124`), and a `k` after the number means
  thousands (`IDR12k` = 12,000, `1.5k` = 1,500; owner, 2026-12-12, also in the form's amount fields); the preview shows an Original column,
  the AUD with `~`, and the rate used in the info line. The row currency stays AUD. Reconciling on the same foreign
  amount replaces the estimate with the bank's AUD (Reconciliation rule 5).
- **Date line defaults** (owner, 2026-12-07; share flag 2026-12-12): a date line can go on with
  `[currency] [A|AA|Mine] [account] [project]`, the first three in any order (`8 Dec THB Thailand EDC Trip`, `9 Dec THB Wise`,
  `12 Dec A Wise Thailand EDC Trip`); the lines below take them unless they give their own (`AUD124`, `Mine`, `AA`, an
  account word, a project), and `NoProject` (or `No project`) clears the project. `Mine` is the explicit "not shared" flag
  that overrides an `A` on the date line. The next date line, or a line with a leading date, starts again without defaults.
  `parseHeader` in `web/index.html`.
- **Foreign cash in bulk entry** (owner, 2026-12-12): the plain `Cash` account with a foreign amount (the line's, the date
  line's) is saved Paid From that currency's cash account (`Water IDR10000 Mine Cash` = IDR Cash; matched by Account
  Currency and a name ending in Cash, or the name `<CCY> Cash`, or the short name `<CCY>Cash`). A foreign cash account is
  valued at its rate on the line's date (the latest exchange into it on or before that day, else Last Rate: "Exchange
  rate of a foreign cash account" in `entering-notes.md`; owner, 2026-12-17), not the currency's exchange rate; the
  page loads the Conversion lines and the Transfers into these accounts with the reference data. The single form does
  the same when Paid From is a foreign cash account in the original currency. The info line shows the rate used, and
  Notes get nothing about it (owner, 2026-12-13: no exchange rate details in Notes). A foreign account
  named on a line without a currency code gives the currency (`Snack 20000 IDRCash`, `Taxi 300 WiseTHB`). No cash
  account for the currency is a Check problem and the row stays on plain Cash; an AUD
  estimate that rounds to 0.00 is flagged too. An account word is matched to an exact short name, then an exact name, and only then to a short name that contains it,
  so `Cash` is the Cash account and not CAD Cash (`CADCash`), which it picked from 10 to 12 Dec 2026.
  The page's AUD is an estimate at the latest rate: `reconcile.py` replaces it with the first in, first out value
  (owner, 2026-12-22; "Exchange rate of a foreign cash account" in `entering-notes.md`).
- Bulk entry takes `Description [at Merchant] Amount [A|AA] [Account] [Project] [(Notes)]` lines (owner, 2026-12-02):
  text in brackets at the end of the line goes to Notes; the account is the single word after the amount (and after the
  share flag), matched exactly to one of its Short Names; the words after it are the project
  (`Fuel at Arco 63.62 Flex MVP Summit 2026 Trip (change the date on reconciliation)`). The amount is the last number
  whose following words read that way (so a number inside a project name is not taken); with no account word, the
  whole tail may be a project or an account as before; when nothing fits, the last number is the amount and the rest the
  account (flagged not found). The first ` at ` with words on both sides splits off the Merchant:
  `Beer x2 at The Met 24.50 A Kogan`. `parseFreeText` in `web/index.html`. Or
  `Date | Description | Merchant | Amount | Share flag | Account | Project or Notes` (tab or `|`). A line
  with only a date (`19 Nov`, `19/11`, `2026-11-19`) sets the date below it; without a year it is this year,
  or last year for a month after the current one.
- A negative amount is saved as Type = Income with a positive Amount. The last field is the project when it
  matches one, otherwise it goes to Notes: the owner writes how a split bill was shared there (who owes
  what), which is used to reconcile refunds and friends' transfers back.
- Cash payments use the Bank Account "Cash" (short name `Cash`, Account Type Other, no bank, no statements;
  its lines are generated, see "Cash lines").
- **Category from keywords** (owner, 2026-11-29): Finance Category **Keywords** `lzw_keywords` (multiline text) holds
  the starting words of a description, one phrase per line, edited in the app. A description matches a phrase when its
  first words are the phrase's words (case ignored, whole words; a leading count such as `2 Beer` or `2x Beer` is
  skipped). The longest phrase wins, so `Parking Fine` beats `Parking` and `Uber Eats` beats `Uber`. A phrase on two
  categories goes to the one loaded first (alphabetical); keep each phrase on one category.
  - Create form: typing a description fills the Category while it is empty or was filled from the keywords. A category
    the user picked is never overwritten. After Add, an auto-filled category is cleared for the next row; a picked one
    stays.
  - Bulk entry: Preview fills each row's Category from the keywords and shows it as a dropdown in the grid (rows
    without one are outlined in red and counted); Save all saves the chosen category.
  - Ambiguous starting words are left out on purpose (Drinks, Drink, Snacks, Club alone, Ice, Car, Water, Night,
    Shopping, Cake, Card, Transfer, Refund), and cuisines (Thai, Korean ...) because the owner writes `Lunch Korean`,
    `Dinner Thai`.
- The page writes the amount to Finance Transaction `lzw_amount`.
- Page entries have Source = Manual, bulk entries Source = Keep.
- Test changes with a browser against Dataverse before merging, and remove the test rows afterwards.

## Keep Inbox sheet

**Retired on 2026-11-20.** The web page replaces the sheet and its flow. The flow "Finance Tracker - Import
Keep Rows" was deleted (backup outside the repo).
The environment variable `lzw_KeepInboxSheetId` and the connection reference
`lzw_FinanceTrackerGoogleSheets`, used only by that flow, were deleted on 2026-11-28 (owner: the web page replaces
the idea). Pasted entries get the Category the keywords give (see above). The page will not get Transfer or foreign cash entry
(owner, 2026-11-28): transfers come from statement imports. Foreign amounts were added after all on 2026-12-07 (see
"Foreign amounts" above).

The layout below is kept because the web page's bulk entry accepts rows pasted from the sheet as they are.

| Col | Header | Notes |
|---|---|---|
| A | Row ID | Unique. Stored as Source Row ID; a row whose ID already exists is skipped |
| B | Date | yyyy-mm-dd |
| C | Description | Rows with an empty description are ignored |
| D | Merchant | Becomes Payee |
| E | AUD Amount | Becomes Estimated Amount. Not a number: left blank and Needs Details = Yes |
| F | Share Flag | empty = Mine, A = Shared with Partner, AA = All for Partner |
| G | Account | Bank Account Short Name (first account whose Short Name contains it) |
| H | Project | Finance Project name (exact) |
| I | Currency | Ignored by the flow |
| J | Original Amount | Ignored by the flow |
| K | Processed | Set to "Processed" by the flow. Leave empty for new rows |
| L | Processed On | Set by the flow (Brisbane time) |

Columns K and L and the `__PowerAppsId__` column were used only by the deleted flow.

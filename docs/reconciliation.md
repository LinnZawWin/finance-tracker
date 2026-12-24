# Reconciliation

Matching bank lines to Finance Transactions, cash lines, split bills, refunds and claims. Part of the project rules: read with [../CLAUDE.md](../CLAUDE.md).

## Reconciliation rules

1. **Rules first**:
   - Pair transfers: opposite amount, two of my accounts, within 3 days. Set Status = Transfer and
     Transfer Counterpart on both lines. ANZ shows the same receipt number (Bank Reference) and the other
     account's number (Bank Account **Account Number**) on both sides. Credit card payments and Wise top-ups
     ("PAYMENT TO" my own name) are transfers too. On the card side the AMEX payment reads "DIRECT DEBIT
     RECEIVED". A bank line that names the card ("PAYMENT TO AMERICAN EXPRESS") beats a same-amount rival
     payment to another payee, so `reconcile.py` pairs it without the owner.
   - Exact matches: same amount, date and account.
   - Bank Rules (`lzw_bankrule`) by priority (lowest number first) for payee, description, category and
     share type defaults. The rules are data in Dataverse, not in this repo.
   - **Estimated transactions** (Source = Recurring, Notes contain "Payment Type: Estimated"): they never
     match on amount. Match a bank line with the same payee (directly or through a Bank Rule) on the same
     account, within 4 days of the Transaction Date, any amount. Auto-confirm only when exactly one line
     fits; otherwise Proposed. After confirming, set Needs Details = No (the bank line gives the actual).
2. **Then AI** for the rest.
3. Auto-confirm at or above a confidence of **0.95**. Otherwise set Match Status = Proposed and ask in the session.
4. **Never auto-confirm** a pair whose transaction Payee shares no word with the line (spaces in the line
   ignored, so "Didi" fits "DIDIMOBILITY"): for example "Maru Grill House" against "ZLR*KINN IMM".
   **Never auto-confirm** when more than one candidate shares the same amount, date and account, unless
   the transaction's Payee equals the line's merchant (for example "Qrcode7684 - Alipay") and no other
   open line with that merchant fits: then it is not ambiguous. `reconcile.py` applies this.
   Not rivals: a candidate whose payee does not fit (the first rule above would never confirm it), and
   **totally identical rows**: transactions with the same account, amount, day, description and payee, and
   lines with the same account, amount, day and description, are interchangeable and paired one each
   (for example two "Beer jug" transactions and two identical karaoke bar lines on the same day).
   Candidates are within 4 days, so the same weekly payment a week away is never a rival.
   **Exact amount with no rival** (owner, 2026-12-13): the payee rule above does not block a pair with the same amount
   on the transaction's own account (Paid From) when no other candidate fits either side within the 4 days (here every
   candidate counts as a rival, payee or not; identical twins excepted). `reconcile.py` confirms it ("exact_alone"):
   EatClub deals ("PAYPAL *EATCLUB" lines, FT Payee the venue), a venue billed under its operator (OBGA = Suncorp
   Stadium, DESTINATION BRISBANE = Aloria). A transaction with no Paid From still goes to the owner; link it by hand
   with `split_match.py` when amount and date agree and nothing else fits, and set its Paid From.
   **Report every auto-match** (owner, 2026-12-13): `reconcile.py` prints each pair it links, uncapped
   (`confirm: FT <date> <description> <amount> <-> line <date> <merchant> <amount> [reason, payee differs, days]`).
   After every `reconcile.py --apply`, list these pairs to the owner in the reply (Finance Transaction date,
   description and amount; bank line date, merchant and amount), so a wrong match can be flagged and unlinked.
5. For **Wise**, match on Original Amount in the original currency, not AUD. A Finance Transaction entered with a foreign
   Original Amount and Currency (its Amount an estimate, from the web page) pairs with a line of the same foreign amount
   and currency ("same foreign amount", `reconcile.py` and the web page); when confirmed on a "Wise" (AUD) line, its Amount
   becomes the line's AUD. On a foreign account (Wise <CCY>, ANZ NZ Go) the line is in that currency: `reconcile.py`
   pairs it only on the foreign amount and the FT keeps its AUD Amount (Wise <CCY>: first in, first out, `fx.py`; ANZ NZ Go: platform rate);
   Actual Amount converts the match at the platform rate, so it can differ: set Reconciled (as `reconcile.py` does). A payment split across the
   AUD and a foreign balance is two lines (one per account), both linked to the FT (`split_match.py`, then Reconciled by
   hand). When no line has the AUD amount, look for the original amount by hand the same way.
   **Payslips and super**: run `payslip_link.py --apply` after importing payslips (before `reconcile.py`). The bank
   salary line of a payslip is a Transfer from the employer account, not a match to the Salary FT (see "AustralianSuper
   and payslips" in `statement-import.md`). The Salary FT is the net (earnings and tax lines); the payslip's super line
   and the AustralianSuper lines other than employer contributions are Ignored (no FTs inside the fund). Paxus pays
   super monthly: its `Paxus_Super_<yyyy-mm>` line is the Transfer Counterpart of the contribution ("Paxus pay advices").
6. After writing matches, run `python scripts/recalc.py` to recalculate the rollup columns, then update Bank Statement Line Status and Finance Transaction Reconciliation Status.
7. Then suggest a Payee for every linked Finance Transaction that has none (see "Payee" under Categories).
8. **Instructions in Notes** (owner, 2026-12-03): before reconciling, list the open Finance Transactions whose Notes
   hold an instruction to Claude Code: a part starting with `CC:` (the web page's Notes tooltip asks for that), or older
   wording such as "upon reconciliation", "when reconciled", "change the date" (a plain description of the purchase is
   not one). Trust the FT's Paid From unless the note says otherwise. Find their bank lines by hand (the date in the
   instruction, any account, AUD or the original currency; `reconcile.py` looks only 4 days around the FT date, so it
   misses an FT entered months later), link them, then carry out the instruction and replace it in Notes with what
   was done ("Date changed from 2 Dec 2026 to 7 Apr 2026 on reconciliation, 2026-12-03"). An instruction that depends
   on reconciliation waits while no line fits: leave the FT and report it. After the run, read the Notes of every
   Finance Transaction linked in the session the same way.

### Cash lines

Cash has no bank statement, so `cash_lines.py` generates its Bank Statement Lines (Source **Generated**) every
time `reconcile.py` runs (with each import). Cash accounts are those named "Cash" (AUD) and "<CUR> Cash", plus any
other Account Type Other account in a foreign currency (the cash-only wallet "TAGTHAi Easy Pay", THB).
- **Statements**: one "Cash" for AUD cash; foreign cash one per project, "<account> - <project>" (for example
  "CNY Cash - China Yunnan Trip"; "- No project" when the transaction has none). No period, no balances,
  Source Type Other.
- **One line per cash transaction** (Paid From or Transfer To a cash account), Bank Reference
  `FT-<transaction id>`, in AUD like the transaction (foreign cash also gets Original Amount / Currency).
  Expense -Amount, Income +Amount, Transfer out of cash -, into cash +. A split cash bill whose Notes start
  with the bill total ("76.35 - ...") gets the total, so with the repayments linked it reconciles to 0.
  Expense and Income lines are matched to their transaction (Manual, Confirmed) and the transaction becomes
  Reconciled when its difference is 0. Transfer lines get Status Transfer (not matched: the other side is
  already a bank line), with Transfer Counterpart when that side has one line.
- **Currency exchanges** (owner, 2026-12-13) are hand-typed Conversion line pairs from `cash_exchange.py` ("Foreign
  cash" in the entry file), not transactions: `cash_lines.py` only manages Generated lines, so it keeps them.
- **Withdrawals and deposits** on bank lines ("ANZ ATM", "NON-ANZ ATM", "... WITHDRAWAL", "CASH DEPOSIT"):
  a Cash line with the opposite amount, Bank Reference `BL-<bank line id>`, both lines Status Transfer and
  each other's counterpart. "VISA DEBIT DEPOSIT" is a card refund, not cash.
  AUD only: a withdrawal in a foreign currency (the bank line has a non-AUD Original Currency, or its account is a
  foreign one, such as a Wise card ATM withdrawal in THB) gets no AUD Cash line; its Transfer transaction puts it in
  "<CUR> Cash" (since 2026-12-24).
- **AUD Cash balance check** (owner, 2026-12-10): counted AUD 1,271.30 after a 1,000.00 ATM withdrawal from Everyday.
  The Expense "Cash Balance Adjustment" (Other Expense, Cash, 10 Dec, 1,583.40) brings the cash lines to that. The
  withdrawal came in with the Everyday Transaction List of 1 to 11 Dec (imported 2026-12-12), dated 11 Dec ("NON-ANZ
  ATM ... FORTITUDE VAL"): AUD Cash was then exactly 1,271.30 (75 lines), so the adjustment was left as it is.
  **Whenever a cash transaction dated on or before 11 Dec 2026 is entered, or an Everyday import brings another cash
  withdrawal or deposit up to 11 Dec, change the adjustment's Amount** so AUD Cash is 1,271.30 after the 11 Dec
  withdrawal, and tell the owner.
- Editing a cash transaction (including its Type) updates its line and match on the next run; deleting or deactivating it removes
  the line. Never edit generated lines by hand.

### Split bills and refunds

One Finance Transaction per bill, linked to **every** bank line involved: the charge, each friend's repayment
and any refund. Its **Amount** is my share as the Notes work it out (the bill less what each friend paid, for
example "419 - <friend> 60 - <friend> 60 - <friend> 60" = 239; "<friend> 26 from 53.80" = 26 of a 53.80
repayment belongs to this bill). The charge is allocated in full (negative), each repayment or refund with its
amount (positive), so **Actual Amount** = what I really paid and **Reconciliation Difference** = 0 when
everyone has paid. Until then the difference shows what is still owed. A repayment covering two bills is
split between them (`line=amount`). No separate transactions for the friends' shares. `reconcile.py` does not
find these (no line equals the Amount): after an import, look for open transactions whose Notes subtract
amounts, find the "PAYMENT FROM" credits (Everyday) and refunds with those amounts within 14 days, check the
dry run of `split_match.py`, then `--apply`. A friend paying back more than their share: the excess is Income
(Reimbursement). A note "Repayment for <bill> ..." is not a Finance Transaction: it names the friend's
"PAYMENT FROM" line, which is linked to the bill. A note "Refund for <item> ..." works the same way: no transaction of its own; the bill's Amount is
the charge less the refund (Notes "89.48 - 12.35 refund ...") and the refund line is linked to the bill.
**A bill a friend paid, my share settled later by Wise transfer** (owner, 2026-12-19, trips with a split app): one
Finance Transaction for my share in the foreign currency (Original Amount), no Paid From, valued at the Wise card rate of
the trip (the latest Wise THB charge: THB 3,090 = AUD 140.60 on 18 Dec 2026), Notes saying who paid the bill. When the
Wise transfer to that friend arrives, set Paid From Wise and link the transfer line (split between bills with
`line=amount` when it settles several, and netted against what the friend owes me as in "A repayment netted" below).
**Split app settled with no money moving** (owner, 2026-12-22: friends waived what I still owed them): keep every
transaction. The bills I paid keep my share; the bills the friend paid drop to what was offset, so each friend's bills =
the AUD of the shares that friend owed me (from the Notes), spread over their bills in proportion to my share. Original
Amount = my share less the waived part. The total is then exactly the AUD that left my accounts. No income, transfer or
bank line; Paid From stays empty on the friend's bills. Notes say what was waived and offset (keep the "total - ..."
start on the bills I paid: `cash_lines.py` reads it), and all are set Reconciled by hand although their Reconciliation
Difference is not 0.
A split cash or wallet bill a friend pays back in full has Amount 0 and Notes starting with the total ("37.50 - <friend>
37.50"), so its cash line keeps the total and the transaction stays Partly Reconciled in "Owed to me".
**One purchase, two kinds of item** (a note like "Pants 39.99, the rest shared with A"): one Finance Transaction
per part, each with its own Category and Share Type, and the one bank line split between them
(`split_match.py <ft> <line>=<-part>` once per part): 5 Oct TK Maxx 82.96 = Pants 39.99 (Clothing, Mine) +
Household items 42.97 (Home and Hardware, A).
**A repayment netted against what I owe that friend** (1 Aug: a friend owed 24.40 for a lunch and I owed them 20.88 for
badminton they paid, so they sent 3.52): the badminton is its own transaction, and the 3.52 line gets two matches
by hand, +24.40 on the bill and -20.88 on the badminton (`split_match.py` cannot: it allows only the line's sign).
**Poker** with friends: one Gambling transaction per settlement line, Payee the friend, Income when they paid me.
**A charge on my card spent by Partner and paid back in full** (PayID credit on AMEX): no Finance Transaction.
The charge and the credit are paired like a transfer (both Status Transfer, each other's Transfer Counterpart,
set by hand: same account, so `reconcile.py` does not pair them). 9 and 11 Jul 2026, owner's choice 2026-11-24.
A transfer to Wise that bounced back ("PAYMENT RETURN FROM <own name> WISE" on Flex) is paired the same way with the
original "PAYMENT TO <own name>" line (29 Apr / 13 May 2026), no Finance Transaction.
An AMEX Travel Credit is a refund of the booking it paid for (12 Aug Finnair flight: +450 linked, Amount 1,608.60 - 450).
A refund on another account than the charge is linked too (7 Oct ALDI container refund on Everyday against a
1 Sep grocery paid with Supermarket Slayer card 7850). Paid back in cash: no bank line, so use the Foreign cash rule (Transfer to the cash
account). **Bill paid in cash, repaid by bank transfer**: link the repayments; the difference stays at the
cash paid (it has no bank line), so the transaction stays Partly Reconciled until its cash line is generated (see "Cash lines"), then it is 0.
**Claims** (columns since 2026-11-25, owner): **Claim Type** (Employer, Income Tax), **Claim Status** (Pending, Claimed)
and **Claim Amount** (the part of Amount to claim; empty = all of it). A note saying "to claim" (work trip) sets Employer,
Pending; a note saying it is for the tax return sets Income Tax, Pending. Amount stays the full price. Not in Notes any more.
- **Employer**: repaid by the employer ("ANZ INTERNET BANKING TRANSFER EXPENSE CLAIMS ..." on Everyday). Link the claim
  credit to those transactions, split by the part each one claims (`line=amount`). When the linked credits reach the
  Claim Amount, set Claim Status = Claimed and the transaction to Reconciled by hand (the Reconciliation Difference then
  equals the claimed part, so `split_match.py` leaves Partly Reconciled). While anything is still to come, Claim Status
  stays Pending and the transaction Partly Reconciled: the "Owed to me" view lists Employer + Pending.
  A booking for both of us whose my half is claimed is AA (I paid for Partner's seat), Claim Amount = my half.
  25 May Delta Insights claim 471.50 = 262.50 (29 Apr own Melbourne ticket, Claim Amount 525.00, so still Pending) +
  131.00 (7 Apr booking for both, NJ9VFI) + 78.00 (7 Apr own ticket JW44UJ).
  Claim Amount is what the employer's expense system (Xero) shows as claimed: on NZD rows it can be a few cents below
  Amount (14-15 Oct: Sushi 16.05, Uber 20.63, dinner 24.36, set 2026-11-25).
  Claims from before the first imported bank line (Oct 2024 Sydney conference, Sep and Nov 2025 NZ trips, 12 rows) were
  created from the Xero list as Employer, Claimed, with no Paid From or match (no bank lines to reconcile), each in its
  trip project (Sydney Microsoft AI Tour 2024 Trip; New Zealand Palmerston North and Auckland for NZTA and DI Team Event
  2026 Trip; New Zealand Palmerston North and Wellington NZTA NZBAS Trip).
  The 29 Apr Melbourne ticket (Claim Amount 525.00, 262.50 received 25 May) and its 11.13 surcharge stay Employer,
  Pending: the owner lodged the rest on 2026-12-08 as one claim of 273.63 (262.50 + 11.13), expected in the **Savings**
  account in December 2026. When that credit is imported, link it with `split_match.py` (ticket 262.50, surcharge 11.13),
  then set both to Claimed and Reconciled by hand.
- **Income Tax**: no bank line. Set Claim Status = Claimed when the tax return that includes it is lodged.
- The ATO allows no deduction for what the employer reimburses, so one transaction has one Claim Type.
A claim paid at another rate than the
platform's leaves a few cents of Actual Amount on the foreign rows (6 Nov claim: 0.41 on the two NZD meals).

Interest credits are the exception to the go-ahead below: their FTs are always created on import (statement import
rule 11). Bank Rules are for statement lines that have no Keep note behind them (rent, salary, interest, tolls, card
fees, supermarkets). When such a line stays unmatched, the first rule whose Match Text fits its description
supplies the payee, category and share type for a new Finance Transaction. A line that matches a Keep note
never needs a rule: the note's own category wins.

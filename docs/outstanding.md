# Outstanding work

Open items. Part of the project rules: read with [../CLAUDE.md](../CLAUDE.md).

Details and reasoning are in [decisions.md](decisions.md). State as of 2026-12-03:
Finance Transactions start on 9 Oct 2026 (notes entered back to that day, plus older notes as listed in item 8); bank lines go back to March (ANZ Access Advantage Personal to Nov 2023, ANZ Plus Everyday to Dec 2023, Kogan to Feb 2024, AMEX to Oct 2025, HSBC to May 2025).

| # | Item | Who |
|---|---|---|
| 1 | Claude Code GitHub Actions (`.github/workflows/claude.yml`): one run on 15 Nov from an `issues` event succeeded, including "Sign in to Azure"; the `@claude` comment run was skipped. Owner to confirm whether that was the test, or comment `@claude` on an issue and check the run | Owner |
| 3 | Bank Rules: the six Supermarket Slayer 8979 lines were created from the rules and matched (2026-11-28). The owner decided (2026-12-08) not to create FTs from the rules for lines before April 2026: AMEX 13 to 20 Mar (DiDi, Uber, BWS, BP, Uber Eats) and the Wise bookings 9 to 30 Mar (Airbnb, Trip.com, Booking.com) stay open; `reconcile.py` still lists them as `rule:`. The 1 Apr Booking.com line is now "Hotel Utah Green River" and the 2 Dec Airbnb line is linked (item 19) | Owner |
| 4 | Import the next Wise export after the Thailand EDC Trip (12 Dec 2026 to 3 Jan 2027) into "Wise 2026". The 8 Dec 2026 export is imported (28 Oct +100 `TRANSFER-2457903123` matched); Wise is now one account per balance (see `statement-import.md`). Pass every other year's export with `--rates`. Reminder set for 4 Jan 2027 | Owner, then Claude |
| 8 | Notes before 9 Oct 2026 are entered (see decisions-archive for the batches and the rows asked about). New rows wait for their bank lines and are reconciled at the end of the next session: on 2026-11-29 still open in Nov were Parking Fine 129 Kogan (25 Nov), Lunch Burger 54.25, the 28 Nov The Met rows on Kogan (Club Entry, Beer x4), Beer Carton 50 and DiDi 12.12 (29 Nov): they wait for the Kogan and AMEX statements. Public Transport 0.50 (26 Nov), Rent 560 (29 Nov) and Crunchyroll (NZ Go) were linked on 2026-12-03; Lottery 6.30 was linked to TATTS ONLINE the same day (owner). | Owner, then Claude |
| 12 | The ticket sale row (26 Jun, Amount 0, Partly Reconciled) waits for the earlier ticket resale payment to me: the owner will find that statement and import it | Owner, then Claude |
| 13 | Contract invoices (2026-11-27): the two are Planned Transactions (future estimates). When the flow creates the Transfer FTs of "GST Payment (for 2026-09 income)" (28 Feb 2027) and "Income Tax (for 2026-06 to 2026-09 income)" (24 Nov 2027), add the ATO line and pair it with the bank payment; when the FY2027 assessment arrives, correct the four estimated tax lines and their net Salary FTs ("Contract invoices" in statement-import.md) | Owner, then Claude |
| 14 | The 7 Delta Insights ATO lines before Apr 2026 (GST paid Sep 2024 to Nov 2025 quarters, Income tax paid FY2025 77,415.45) have their bank payments on **ANZ Plus Everyday** ("BPAY TO TAX OFFICE PAYMENTS" 24 Oct 2024, 11 Feb, 8 May, 18 Aug, 12 Nov x2 2025, 27 Feb 2026; same amounts; found 2026-12-09). Not paired: the owner asked for no reconciliation of the old statements. When wanted, set them as Transfer Counterparts by hand (`contract_link.py` only checks Flex Saver and AMEX within 3 days) | Owner, then Claude |
| 20 | Paxus net pay: the Everyday statements now go back to Dec 2023, so the 35 "PAY/SALARY FROM PAXUS AUSTRALIA" lines (22 Dec 2023 to 16 Sep 2024) could be paired as Transfers with the Paxus `Net pay - bank` lines (the pay advices of 20 Nov to 18 Dec 2023 were paid into ANZ Access Advantage Personal, imported 2026-12-09). Not done: the owner asked for no reconciliation of the old statements | Owner, then Claude |
| 23 | Flex lines of Dec 2026 left open (2027-01-01), owner to say: 1 Dec -1,000.00 to own name, 20 Dec +2,000.14 and 22 Dec +2,000.00 ("LZW") from own name (the other accounts are not known; ING Orange Everyday and HSBC statements may show them), 24 Dec -2,000.00 to ANZ Access Advantage (W Support is 1,000.00 a week). The 24 Dec AMEX payment -86,097.95 waits for the AMEX statement of 13 Jan 2027 | Owner, then Claude |
| 24 | Statements missing on 2027-01-01: HSBC 19 Dec 2026, ANZ NZ Go Dec 2026, Delta Insights payslip Dec 2026, Wise app statement from 13 Dec 2026 (see item 4). ING (Orange Everyday, Maximiser, Booster to 31 Dec 2026) is due about mid January | Owner, then Claude |

Done 2027-01-01: item 18, the Melbourne claim of 273.63 was paid into Savings on 11 Dec 2026 and linked.

Done 2026-12-25: item 22, the 31 May +17.00 "Thai Food bill split" is a friend's share of the 10 May Kinn Imm Thai dinner
(owner): linked, the dinner's Amount 35.76 to 18.76, still Reconciled.

Done 2026-12-25: item 21, the 2 Apr Uber 35.58 was an Uber voucher the owner sent to a friend for the ride home: the FT
is now "Uber voucher for <friend> ... to Home" (35.58, AA, Taxi), Reconciled.

Done 2026-12-07: item 17, the Planned Transactions flow converts a non-AUD appointment (the NZD Crunchyroll series)
to an AUD Finance Transaction itself ("Planned Transactions" in planned-transactions.md); no more hand fixes.

Done 2026-12-07: item 16, `reconcile.py` now pairs the AMEX direct debit with the Flex "PAYMENT TO AMERICAN EXPRESS"
line even when another same-amount Flex payment competes (tests in `tests/test_reconcile.py`).

Done 2026-11-28: the Keep flow's environment variable `lzw_KeepInboxSheetId` and connection reference
`lzw_FinanceTrackerGoogleSheets` were deleted; `statement_compare.py` became compare-only (imports write through
`statement_import.py`); the editable grid item was dropped (owner rarely edits in the app); the ING Savings Booster
+200.36 is paired as a Transfer (ING statements imported); "Income Tax 82,434.30 AMEX" is spread over the contract
payments of that financial year. Later the same day (owner): the web page will not get Transfer or foreign cash entry
(transfers come from statement imports; foreign spends stay in the notes and are entered with the Wise import through
Claude Code); "Hotel Deposit" was a card hold that was cancelled, so nothing to enter; the 24 Oct "Taxi from Home to
Airport" was put back on China Yunnan Trip, Mine.

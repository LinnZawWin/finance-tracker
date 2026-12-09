# Outstanding work

Open items. Part of the project rules: read with [../CLAUDE.md](../CLAUDE.md).

Details and reasoning are in [decisions.md](decisions.md). State as of 2026-12-03:
Finance Transactions start on 9 Oct 2026 (notes entered back to that day, plus older notes as listed in item 8); bank lines go back to March.

| # | Item | Who |
|---|---|---|
| 1 | Claude Code GitHub Actions (`.github/workflows/claude.yml`): one run on 15 Nov from an `issues` event succeeded, including "Sign in to Azure"; the `@claude` comment run was skipped. Owner to confirm whether that was the test, or comment `@claude` on an issue and check the run | Owner |
| 3 | Bank Rules: the six Supermarket Slayer 8979 lines were created from the rules and matched (2026-11-28). The owner decided (2026-12-08) not to create FTs from the rules for lines before April 2026: AMEX 13 to 20 Mar (DiDi, Uber, BWS, BP, Uber Eats) and the Wise bookings 9 to 30 Mar (Airbnb, Trip.com, Booking.com) stay open; `reconcile.py` still lists them as `rule:`. The 1 Apr Booking.com line is now "Hotel Utah Green River" and the 2 Dec Airbnb line is linked (item 19) | Owner |
| 4 | Import the next Wise export after the Thailand EDC Trip (12 Dec 2026 to 3 Jan 2027) into "Wise 2026". Check that the 28 Oct "Money added" +100 (`TRANSFER-2457903123`, now a Transfer) is recognised, not duplicated. Reminder set for 4 Jan 2027 | Owner, then Claude |
| 8 | Notes before 9 Oct 2026 are entered (see decisions-archive for the batches and the rows asked about). New rows wait for their bank lines and are reconciled at the end of the next session: on 2026-11-29 still open in Nov were Parking Fine 129 Kogan (25 Nov), Lunch Burger 54.25, the 28 Nov The Met rows on Kogan (Club Entry, Beer x4), Beer Carton 50 and DiDi 12.12 (29 Nov): they wait for the Kogan and AMEX statements. Public Transport 0.50 (26 Nov), Rent 560 (29 Nov) and Crunchyroll (NZ Go) were linked on 2026-12-03; Lottery 6.30 was linked to TATTS ONLINE the same day (owner). | Owner, then Claude |
| 12 | The ticket sale row (26 Jun, Amount 0, Partly Reconciled) waits for the earlier ticket resale payment to me: the owner will find that statement and import it | Owner, then Claude |
| 13 | Contract invoices (2026-11-27): the two are Planned Transactions (future estimates). When the flow creates the Transfer FTs of "GST Payment (for 2026-09 income)" (28 Feb 2027) and "Income Tax (for 2026-06 to 2026-09 income)" (24 Nov 2027), add the ATO line and pair it with the bank payment; when the FY2027 assessment arrives, correct the four estimated tax lines and their net Salary FTs ("Contract invoices" in statement-import.md) | Owner, then Claude |
| 14 | The ATO lines before the bank history (GST paid to the Sep to Nov 2025 quarter, Income tax paid FY2025) stay Unmatched until those Flex Saver statements are imported; then `contract_link.py` pairs them as Transfers | Owner, then Claude |
| 18 | Melbourne trip claim (2026-12-08): the owner lodged the rest of the 29 Apr ticket and surcharge, 273.63, expected in Savings in December 2026. When imported, link it to the two FTs ("Claims" in reconciliation.md) | Owner, then Claude |
| 19 | Kogan statement 20 Mar to 21 Apr 2024 is missing (the Inbox file `KoganMoneyBlackCard_20240421.pdf` is a copy of the Feb to Mar 2024 one and was left there). Download the real one and import it: it should take the balance from 1,180.89 to 11,979.50 owed | Owner, then Claude |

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
| 19 | Airbnb Choeng Thale Phuket 17 to 22 Dec (16 Feb FT, my half 568.48): the 2 Dec charge 568.47 is linked; still to link the 16 Feb 568.51 charge (imported 2026-12-09 on "AMEX 2026-03-13") and a friend's 568.50 repayment, due later in Dec 2026. Partly Reconciled until then | Owner, then Claude |
| 20 | AMEX 2 Apr 2026 "UBER TRIP HELP.UBER.COM" -35.58 (reference AT260930003000010285332): the owner does not recognise it and Gmail has no Uber receipt for it (none between 23 Mar and 18 Apr). Owner to ask Uber (app: Help, then the trip or "I don't recognise a charge"), then AMEX if Uber cannot explain it. No FT until then | Owner |

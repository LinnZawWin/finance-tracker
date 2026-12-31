# Entering notes

How to turn the owner's notes into Finance Transactions: foreign cash, categories, payees, assets, projects and gift cards. Part of the project rules: read with [../CLAUDE.md](../CLAUDE.md).

## Notes file (`scripts/create_transactions.py`)

Enter notes in two steps, so no creation code is written per batch:

1. Turn the owner's notes, however they are written, into a notes file in the scratchpad (outside the repo),
   one line per Finance Transaction with every field filled from these rules (Category, Payee, account, project):

   ```
   date | description | payee | amount | share | account | project | category | notes | original | claim
   2026-11-24 | Lunch Burger | Grill'd | 21.90 | A | AMEX | | Food and Soft Drinks
   2026-10-23 | Dinner | Some Restaurant | 42.86 | | CNYCash | China Yunnan Trip | Food and Soft Drinks | | CNY 200
   ```

   Amount is AUD, negative = Income; on a foreign cash account (THB Cash, TAGTHAi, ...) with an Original in its
   currency (also on a Wise `<CCY>` balance), leave it empty (`-` for Income) and the script works it out ("Exchange rate of a foreign cash account"). Share: empty (Mine), A, AA or P (Paid for Others). Account: the Bank Account
   name or a Short Name alias. Original: a foreign amount (`CNY 200`) for Original Amount / Currency. Claim: `Employer` or `Tax`, with the part to claim when
   it is not all of it (`Employer 262.50`): Claim Type, Claim Status Pending, Claim Amount (see "Claims" in the reconciliation file).
2. `python scripts/create_transactions.py <file>` (dry run: counts, duplicates and problems), then `--apply`.
   It writes nothing while any line has a problem. Rerunning the same file creates only what is missing.
   The duplicate check ignores the Payee: two real purchases with the same date, description, amount and account ("Entry x2"
   THB 100 at two temples, 26 Dec 2026) need the second one created under a different description and renamed afterwards.
   When it wrote rows paid from Wise it prints `NEXT: sync Wise`: run the "Wise connector" sync in the import file
   at the end of the batch without being asked (owner, 2026-12-17).

Lines whose meaning is unclear (no amount, unknown account or payee, no category rule fits) are not put in the
file: ask about them all in one list. What the format cannot hold is created by hand as before: Transfers, split
bills with friends' shares, one purchase split into parts, assets (Finance Asset and Link), foreign cash spends
that need a rate worked out, netted repayments. Keep the script output short: do not pass `--verbose` unless a
row needs checking.

## Foreign cash

- One cash Bank Account per currency, reused across trips: "CNY Cash" (short name `CNYCash`, Account Type
  Other, Account Currency CNY, no statements), "JPY Cash" (`JPYCash`, added 2026-11-23), and "USD Cash", "IDR Cash",
  "CZK Cash", "CAD Cash" (added 2026-12-10, Last Rate = the ECB reference rate of 9 Dec 2026), "THB Cash" (`THBCash`,
  added 2026-12-17). Add others the same way.
- **Foreign ATM withdrawal on a card** (Wise card at an SCB ATM, 17 Dec 2026: THB 3,000 cash plus a THB 250 ATM fee in one
  Wise charge of AUD 150.18): the charge is split pro rata by THB. A Transfer from the card account to the cash account for
  the cash (AUD 138.63, Original THB 3,000, no Category) and an Expense "ATM Fee" (Fees and Charges, Payee the ATM's bank,
  AUD 11.55, Original THB 250), both linked to the one bank line when it arrives (`split_match.py`). The cash account's
  Last Rate = cash / its AUD share (THB Cash 21.640338 from 17 Dec 2026).
- **TAGTHAi Easy Pay** (`TAGTHAi`, added 2026-12-16): the KBank tourist e-wallet in the TAGTHAi app, Account Type Other,
  Account Currency THB, Statements Imported No, Account Number = the wallet ID. It is topped up only with cash at a KBank
  booth, so it works like a foreign cash account: a top-up from AUD cash is a `cash_exchange.py` pair (no Finance
  Transaction) that sets its Last Rate, and a spend is an FT Paid From `TAGTHAi` with the THB as Original Amount, valued first in, first out
  (the web page estimates it at the latest rate). `cash_lines.py` generates its lines. Initial
  top-up 16 Dec 2026 19:58 Thailand time: AUD 20.00 cash = THB 394.80, fee 0 (Last Rate 19.74).
  The wallet was spent to THB 0 on 28 Dec 2026 and the account deactivated the same day (owner), so it is out of the account
  pickers and `create_transactions.py`; its lines stay. Reactivate it (Status) before entering another top-up or spend.
- **EDC 2026 Wristband** (`EDC`, added 2026-12-18): the EDC Thailand festival's cashless wristband, set up like TAGTHAi
  (Account Type Other, Account Currency THB, no statements, `cash_lines.py` lines). It is topped up by Wise card at the
  festival (merchant "Rsp Future Vibes"): THB 3,000 credited for a THB 3,090 charge (THB 90 card surcharge). **A top-up
  has no Finance Transaction** (owner, 2026-12-19: "just bank statement transfer line like Flex transfer to Wise"): a
  hand-typed line "Top-up from Wise" on EDC (statement "EDC 2026 Wristband - Conversions", Amount = the AUD charged,
  Original THB 3,000, Bank Category Conversion so `fx.py` takes its rate, Source Screenshot, Status Transfer, Bank
  Reference `TOPUP-<Wise reference>`, Notes "Top-up THB 3000 with 90 for card surcharge"), paired with the Wise card line
  as each other's Transfer Counterpart. The surcharge stays in the account's rate, not a separate fee.
  A top-up with THB cash (19 Dec 2026, THB 2,000) is the same kind of pair between THB Cash ("Top-up to EDC 2026
  Wristband", statement "THB Cash - Conversions") and EDC ("Top-up from THB Cash"), AUD by THB Cash's batches (91.86), no FT (also THB 160 and 200 on 20 Dec). The festival ended with the wristband
  at THB 0, so the account was deactivated on 2026-12-21 (owner: keep it out of the account pickers); `cash_lines.py`
  still reads inactive accounts, so its lines stay. Spends: Payee "EDC Thailand", THB as Original. 18 Dec: AUD 140.63
  and AUD 140.60. Its spends are valued by first in, first out like THB Cash.
- **Hotel tab paid at checkout** (owner, 2026-12-30): charges to the room are entered one by one, Paid From a Bank Account named
  after the hotel, set up like the wristband (Account Type Other, the hotel's currency, no statements, Last Rate = the latest Wise
  card rate, only an estimate). Nothing is put in until checkout, so its balance is negative: **what the bill should be**
  (`balance.py <short name>`). A charge missing from the notes shows as a difference to the hotel's bill: enter or correct it first.
  At checkout the payment has **no Finance Transaction**: type a line "Payment from <account>" on the hotel account (statement
  "<hotel> - Conversions", Amount = the AUD charged, Original Amount = the amount paid in the hotel's currency, both positive, Bank Category
  Conversion, Source Screenshot, Status Transfer, Bank Reference `TOPUP-<payment reference>`), paired with the card line as each
  other's Transfer Counterpart (from THB Cash: the same pair as its wristband top-up). `fx.py --fifo --apply` then revalues the
  charges to the AUD paid. The balance must be 0; then deactivate the account.
  - **River Kwai Resotel** (`RiverKwaiResotel`, THB, added 2026-12-30): paid from Wise on 31 Dec 2026, THB 2,972.90 = AUD 135.87,
    balance 0, account deactivated. The bill had one charge missing from the notes (a THB 300 ferry). The room was prepaid through
    Agoda ("Hotel Booking Kanchanaburi", 8 Dec).
- **A cash tip added to a card-paid FT** (owner, 2026-12-31, "add this to the same FT as the taxi"): the FT stays Paid From the card account;
  Amount = the card AUD + the cash AUD (first in, first out), Original Amount = both THB parts. The cash has no generated line, so type one
  by hand on the cash account's trip statement ("Tips for ...", Amount and Original Amount negative, Source Screenshot, Bank Category
  **Conversion** so `fx.py` counts it as money out, Bank Reference `TIP-<date>-<account>-<amount>`) and link it with `split_match.py`.
- **Amounts on single-currency accounts** (owner, 2026-12-19): an amount the owner gives against `TAGTHAi`, `EDC`, `RiverKwaiResotel` or
  `THBCash` is in THB, not AUD (leave Amount empty and put it in Original). `THB` alone at the end of a note line
  ("Water 20 THB") means THB Cash (owner, 2026-12-26); write `THBCash` in the notes file.
- **Exchange rate of a foreign cash account: first in, first out** (owner, 2026-12-22; replaces the latest-rate rule of
  2026-12-17): each amount put into a foreign account is a batch with its own AUD. Expenses use up the oldest batch at
  its rate before the next one; an expense across two batches is part at each rate. The AUD of the expenses then adds up
  to exactly the AUD exchanged (equal amounts may differ by a cent, and that is right: do not "fix" it).
  - It covers every foreign cash account (`<CCY> Cash`, TAGTHAi, the EDC wristband) and **every Wise `<CCY>` balance**
    (owner, 2026-12-22): a conversion from AUD or money added from AUD is a batch at its AUD; a merchant refund kept in the
    foreign currency is a batch at the rate of the purchase it refunds (else the currency's exchange rate). A Wise card spend
    charged from the AUD balance keeps the AUD Wise charged. ANZ NZ Go is not covered (platform rate).
  - THB Cash and the wristband were revalued from their first day (17 Dec 2026). On every other account only Finance
    Transactions created since the rule (`SINCE` in `fx.py`) are valued this way; older ones keep their AUD.
  - `create_transactions.py` works the AUD out when the amount is left empty (file order), and says when the account is
    short: then record the exchange or sync Wise and run `python scripts/fx.py --fifo --apply` (dry run without
    `--apply`). `reconcile.py` runs the same step first, so an entry made late or on the web page (which still
    estimates at the latest rate) is corrected at the next reconciliation, and later expenses may move a cent or more.
  - Only Expenses and top-ups between two foreign accounts are revalued. Transfers to other accounts and split bills are
    listed as "NOT changed" for the owner. Income (leftover cash) is valued at the latest exchange.
  - `fx.py [account]` lists the exchanges; `fx.py --sync --apply` sets Last Rate / Last Rate Date to the latest one (run it
    after entering a Transfer into a cash account by hand). Last Rate only gives the approximate AUD of a balance.
- **Refundable cash deposit** (owner, 2026-12-24 and 29): paid = an Expense from the cash account. When it comes back, no Income
  FT: type a line on the cash account's trip statement by hand ("Hotel Deposit Refund", Source Screenshot, Bank Category
  **Refund**, Amount = the AUD of the deposit, Original Amount the notes, both positive, Bank Reference `REFUND-<date>-...`), set
  the deposit FT's Amount to 0 with Notes "<AUD> - <AUD> refund ..." (keep its Original Amount: the paid line needs both) and link
  the line with `split_match.py`. `fx.py --fifo` counts a Refund line as a batch at the AUD paid; it does not set Last Rate.
- Bank Account **Last Rate** (`lzw_lastrate`, units of the account currency per 1 AUD, 6 places) and
  **Last Rate Date**: the latest exchange (above). A cash spend: Amount (AUD) by first in, first out (above); Original
  Amount = the foreign amount, Original Currency = the account currency, Paid From = the cash account. **No exchange
  rate details in Notes** (owner, 2026-12-13: not the rate, the Last Rate, nor how the AUD was worked out; the Original
  Amount and the account say it), and no note on which balance paid (owner, 2026-12-13: "Paid from the Wise IDR
  balance ..." removed; Paid From says it). When that currency is bought or received, update Last Rate and Last Rate Date.
  CNY Cash: 4.666043 from 30 Oct 2026. IDR Cash: 11426.666667 from 12 Dec 2026 (AUD 150 changed
  to IDR 1,714,000 cash at a Canggu money changer; before that 12043.569611 from the Bali hotel charge on Wise, still the
  IDR exchange rate). Buying foreign cash with AUD cash (owner, 2026-12-13): **no Finance Transaction**, like a Wise
  conversion. `python scripts/cash_exchange.py <date> Cash <AUD paid> <CCY>Cash <notes received> [--notes "..."] --apply`
  writes a "Converted to <CCY>" line on Cash and a "Converted from AUD" line on the cash account (statements
  "<account> - Conversions", Bank Category Conversion, Source Screenshot so `cash_lines.py` leaves them, Status Transfer,
  each other's counterpart, Bank Reference `CONV-...`; Amount = the AUD, Original Amount = the notes received, signed
  like Amount) and sets the cash account's Last Rate. The 12 Dec 2026 AUD 150 = IDR 1,714,000 exchange was moved to this
  form (its Transfer FT deactivated). Until the first in, first out rule, IDR was converted by the account used (owner,
  2026-12-12): an IDR spend Paid From IDR Cash at its Last Rate (11426.666667), one paid from the Wise IDR balance (Paid From
  "Wise IDR", holding the Bali hotel refund) at the Wise IDR rate 12043.569611 (the Bali hotel charge); its Wise line is in
  IDR, so the AUD stays at that rate. Cash a friend pays back is valued at Last Rate, not at the bill.
  Cash left over from an earlier trip: Income (Other Income) Paid From the cash account, valued at Last Rate
  (23 Oct 2026 "Leftover CNY from Previous China Trip", CNY 200 = AUD 42.86, project China Yunnan Trip, changed
  from a Transfer on 2026-11-23; 22 Aug "Leftover JPY from Previous Japan Trip"; 10 Dec 2026 "Leftover <CCY> from
  Previous Trips", no project, the opening balances of USD 3.30, IDR 1,000, CZK 1,450 and CAD 20 Cash). Its cash line is matched and
  the transaction is Reconciled.
- Finance Transaction **Original Amount** (positive) and **Original Currency**: the foreign amount. Fill them
  for Wise rows too (the CSV / Keep columns Currency and Original Amount). Amount is always AUD and the row
  currency stays AUD.
- **Transfer** (Type = Transfer, Paid From = the account the money leaves, **Transfer To** = the account it
  goes into): my own money moving between accounts. My Cost is 0. A friend paying back their share of a
  bill in foreign cash: the bill keeps only my share (Amount and Original Amount less theirs) and their
  share is a Transfer from the paying account to the cash account; the one bank line is split between the
  two (Method Manual). When the cash (at Last Rate) is worth more than my share, the bill becomes Income
  of the difference: eSIM AUD 9.58 paid back as CNY 70 = AUD 15.00 gives a Transfer of 15.00 and Income
  5.42 on the bill; the AMEX line is split -15.00 / +5.42.
- Since 2026-12-07 the web page takes foreign amounts (`THB100`, or a date line `8 Dec THB Thailand EDC Trip`; see
  "Foreign amounts" in `web-page.md`): it saves Original Amount / Currency and an AUD Amount estimated from the
  currency's exchange rate, which the bank line replaces on reconciliation. Since 2026-12-12 it also takes foreign cash
  spends (`Water IDR10000 Cash` = IDR Cash at its Last Rate, see "Foreign cash in bulk entry" in `web-page.md`). Transfers
  still go through Claude Code.
  Note lines: `Description Amount [A|AA] [Account] [Project]` or `Description|Merchant|AUD|Share|Account|
  Project|Currency|Original Amount`; `CNY100` = a foreign amount; a date line may end with the project
  ("Yunnan Trip" = "China Yunnan Trip"). Fill Payee, Paid From and Original Amount from the matching Wise
  line when the note has none. Reconcile once at the end of the session (`reconcile.py`).

## Categories

Every Finance Transaction Claude creates gets a Category from its description (the payee only when the
description says nothing). Transfers have none. The first rule that fits wins; when none fits, ask.
The web page uses the shorter list in Finance Category **Keywords** ("Category from keywords" in `web-page.md`);
when a keyword and a rule below disagree, the rule below wins for Claude's entries and the owner is told.

| Description says | Category |
|---|---|
| Concert, festival, gig, show or event tickets (also clubbing event tickets such as "ULTRA PRE-PARTY"; also a ticket bought for someone). Not sports tickets, club entry or attractions | Events (under Entertainment) |
| "for <someone>" (for example "for Mom"), gift, present, souvenir (also snacks or cosmetics bought for someone, and AA trip items such as a keychain or balloon) | Gifts |
| Hotel, accommodation | Accommodation (Travel) |
| Flight, airline membership (Club Jetstar) | Flights (Travel) |
| Tour guide tips, other trip costs | Travel |
| W Support (Joint Main) | Support Payments |
| Rent | Rent and Housing |
| Insurance | Insurance |
| Utility, broadband, electricity, water, mobile | Utilities |
| YouTube, Claude Pro, Prime Video, Crunchyroll, Spotify, Duolingo, DiDi Pass | Subscriptions |
| Credit card annual fee (AMEX: kept for lounge access and the travel and dining credits; Bank Rule "Annual Card Fee"; owner, 2026-11-28) | Travel |
| Bank fees | Fees and Charges |
| Interlock device | Fines |
| Parking fine, car tow (owner, 2026-11-25) | Parking Fines |
| Moving house: van or truck rental, removalists (owner, 2026-11-26) | Moving & Relocation |
| eBike or scooter rental (Lime, ARIO, Hello Bike) | Transport |
| Fuel | Fuel (Transport) |
| Taxi, DiDi, Uber (not Uber Eats) | Taxi (Transport) |
| Train, metro, commute, Translink | Public Transport (Transport) |
| Pokies, casino, betting (win or loss) | Gambling (Category Type Both) |
| KiwiSaver or other retirement / investment contributions, a voluntary super contribution (its AustralianSuper line is Ignored, see "AustralianSuper and payslips" in `statement-import.md`) | Investment (added 2026-11-24) |
| Attractions and paid activities: ski lift pass, ski gear hire or upgrade, theme park passes (Disney Premier Access), maze, gondola and luge, thermal park, glowworms, hot tubs, massage or spa (owner, 2026-12-14); also sports tickets (rare, while travelling) | Activities and Attractions (under Entertainment) |
| National park entry or park use fee | Parking (Transport) |
| Club entry, bar entry, cover charge, beach club locker hire (owner, 2026-12-15), cat cafe entry, shisha bar, karaoke | Entertainment |
| Ice skating, gym | Sport and Fitness |
| Clinic, dentist, vaccination, supplements, chemist | Health |
| Haircut, laser hair removal, cosmetics (own) | Personal Care |
| Grocery | Groceries |
| Dinner, lunch, breakfast, takeaway, food delivery (GrabFood, also when AA; owner, 2026-12-26), KFC, noodles, sushi: a meal, even with drinks ("Dinner and drinks") | Food and Soft Drinks |
| Beer, wine, spirits; "drinks" at a bar, pub or club; bottle shop | Alcohol |
| Cold, isotonic or sports drinks, juice, matcha, coffee, café or dessert-bar drinks, snacks, ice cream, yoghurt, restaurant reservation | Food and Soft Drinks |
| Keychain, T-shirt for myself; clothes, jewellery, cosmetics or body care bought on a trip, also when AA (owner, 2026-12-26; wins over the Gifts rule unless the note says gift or "for <someone>") | Shopping |
| Income: refund | Refund |
| Income: interest, savings bonus | Interest |
| Income: a friend paying back more than my cost | Reimbursement |
| Income: salary | Salary |

A "Weekly Allowance" note, or any note marked Transfer between two of my bank accounts (for example a Wise top-up
from Flex), is my own money moving between my accounts (the bank lines are already paired as a transfer): do not
create a Finance Transaction for it. The one for 25 Oct (3,000.00 Growth Saver to Flex Saver)
was deleted on 2026-11-21 at the owner's request.

The owner writes drinking at a restaurant as its own line (for example "drinking at Korean restaurant") when
more of the bill went on alcohol than on the meal; that line is Alcohol. A plain "Drink" from a shop is
Food and Soft Drinks unless it names alcohol.

The categories are data in Dataverse (`lzw_financecategory`); add one only with the owner's agreement.

**Payee** is the real business name, not the bank descriptor ("WW METRO 2885 FORTITUDE VLY" = Woolworths
Metro, "DIDIMOBILITY AUSTRALIA" = DiDi). For a booking or ticket platform the owner decides: EatClub lines
take the venue, Fever lines stay "Fever". When the descriptor names no business (an LS / Pty Ltd name,
an Alipay QR code), ask. A friend's cash repayment takes the friend as Payee; a cash tip, the person's role
("Chinese Tour Guide"). As of 2026-11-22 every Finance Transaction linked to a bank line has a Payee.
**Whenever a bank line is linked to a Finance Transaction that has no Payee** (by `reconcile.py`, `split_match.py`,
the web page or by hand), suggest a Payee from the line by this rule in the session, as a table (transaction,
bank line, suggested Payee, basis), and write it once the owner agrees. Check unclear descriptors online and
give the source. Do this after every reconciliation run, including the one at the end of an inbox run.

## Other entry rules

**Utilities are Mine** (owner, 2026-11-26): every transaction in Utilities (electricity, gas, water, broadband,
mobile) has Share Type Mine, including the Altogether and water bills that were A.

**Translink fares** (owner, 2026-11-26): name them "Public Transport", Payee Translink, Paid From Everyday (card 1793),
Mine. Translink posts the charge about 3 to 5 days after the trip, so link a fare to the next open Translink line
after its date, not a line dated before it. A Translink line with no note behind it gets a "Public Transport"
transaction of its own (Source Import, dated as the line).

**Grocery, not Groceries** (owner, 2026-12-06): a grocery shop's Description is "Grocery", or "Grocery <kind or item>"
in title case ("Grocery Asian", "Grocery Japanese", "Grocery Milk"), even when the note says "Groceries" or "Asian
groceries". The Category stays Groceries. All existing FTs were renamed this way on 2026-12-06 (34 rows).

**Asset purchases** (for example "Washing Machine from Appliances Online Mykin 8kg ..."): the Finance Transaction
Description is the item name only ("Washing Machine") and the rest of the note goes to its Notes. Create a
Finance Asset with the same name (Asset Type, Brand, Model, Notes with the full item text and where it was
bought) and a Finance Asset Link (Role Purchase, Allocated Amount = the transaction Amount), then recalculate the
asset's Total Cost. Assets so far: Washing Machine, Compact Freezer (1 Oct 2026, AMEX), Outdoor sleeping bags x2 (3 Aug, Cash, A),
Switch Joy-con x3 (6 Aug, Cash), Men's Snow Drift Gloves (11 Jul, Everyday), Jean Pants x2, Shoes White and Green,
Shoes Navy Blue Tommy Hilfiger, Underwear three pack x2 (12 Jul, AMEX), Mask Wolf (14 Jul, AMEX), Office Chair
(12 Jun, Cash, Furniture), Air Fryer (1 Jun, Everyday, Appliance, bought on Marketplace), Small desk (27 May, Everyday, Furniture, bought on Marketplace),
Vacuum cleaner (28 Apr, Appliance, Marketplace 189.00: two transactions, 175.00 Cash and 14.00 Everyday, both linked), Washing machine (6 May, Cash 150.00, Appliance, bought on Marketplace; not the 1 Oct one), Ear plugs (18 Apr, AMEX, Other: one pair of the shared "Ear plugs x2" 51.00, so its Purchase link is 25.50).

**A booking paid in parts** (owner, 2026-12-01; an Airbnb deposit and the rest charged about 2 weeks before the stay):
one Finance Transaction dated at the first charge, linked to every charge line with `split_match.py` once each is
imported. When a friend pays part back, it is a split bill ("Split bills and refunds" in the reconciliation file):
Amount = my share, Share Type Mine, so it shows in "Owed to me" until the repayment line is linked. 16 Feb 2026
"Airbnb Choeng Thale Phuket 17 to 22 Dec" (Thailand EDC Trip, AMEX): 1,136.98 = 568.51 (16 Feb) + 568.47 (2 Dec),
two friends paid 386.57 and 250.14 (8 Dec, Flex Saver), so my share is 500.27 (about 44%, owner 2026-12-09). All four
lines linked, Reconciled.

Projects: Start Date and End Date are the travel dates from the owner's Google Calendar "Travel" calendar.
They are a guide only. Flights, hotels and tickets are often bought earlier, and the Keep note says which
project they belong to.

**Paying for someone who pays back into another of my accounts** (12 Oct: a money order and its envelope
for a friend, paid back in NZD into ANZ NZ Go): one Transfer per charge (Paid From the charged account,
Transfer To the receiving account, no Category), each matched to its charge line. The receiving line gets
Status Transfer with the largest charge line as Transfer Counterpart; Notes give the rate.
Paid in cash instead (6 Aug: NZD 160 money order for a friend's passport, AUD 133.40 out of a 173.40 Australia Post
withdrawal): the Transfer is Paid From Cash, so its generated Cash line and the NZ Go repayment line are each other's
Transfer Counterpart (set by hand), and the transaction is set Reconciled by hand (it has no match).

Foreign cash bought from a friend for a trip that is over, and spent on it, is one Travel expense with Original
Amount / Currency, no cash account (USD 2,900 bought for Yunnan, 13 Sep USD 1,500 and 22 Oct USD 1,400: "Yunnan Trip Tour for Mom and me",
31 Oct (paid to Mom that night), USD 2,850 = AUD 4,053.08 at the blended rate 1.422134, linked to both exchange lines;
the other USD 50 = AUD 71.11 is "Gift for <brother>" (Gifts, 31 Oct), split off the 22 Oct line). Exception: when the notes list the cash spends, the cash is
a Transfer into the currency's cash account and each spend is entered from it (JPY 40,000 for Tokyo, paid back on
1 Sep 2026: two Transfers Everyday to "JPY Cash", 30,000 dated 22 Aug (the line is 1 Sep) and the 10,000 "Cash from <friend>" on 30 Aug, sharing
the one Everyday line; Last Rate 110.619469). Leftover JPY 1,500 from an earlier Japan trip is Income
(Other Income, 22 Aug, owner's choice, as the CNY leftover above), the 30,000 spent without notes is one
"Cash Trip Expenses" (Travel, A, 22 Aug), and JPY Cash ends at JPY 2,200 as in the notes.

Supermarket Slayer cards: Bank Accounts `Special<last 4 digits>` (2486, 3054, 4481, 7195, 7850, 8979, 9873), Account Type Other.
Add a card the same way when a note names a new one.
A card received as a gift: its Load is Income (Other Income) Paid From the card, matched to the Load line
(7195: 28 Jul, 70.00, from a friend).
Each card has one Bank Statement named after it (no statements from the issuer: lines typed from screenshots of the
card's activity in the app, opening and closing balance 0, period from the first Load to the screenshot date).
The Load is a Transfer paired with the "SPECIAL.GIFT ..." charge on the card that bought it (7850: AMEX, 3 Jul;
3054: AMEX 250.00, 12 Jun).
8979 (added 2026-11-23): Load 200.00 on 23 Dec 2025 and 9 supermarket purchases to 17 Feb 2026, balance 0. Its Load
stays Unmatched: the charge that bought it is before the first imported bank line (9 Jan 2026).

Payments to "ANZ Access Advantage" are an expense (Support Payments), not a transfer. NZD payments from Wise to
the owner's own name belong to the project "NZ House".

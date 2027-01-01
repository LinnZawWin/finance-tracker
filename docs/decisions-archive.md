# Finance Tracker: note-batch logs (archive)

How past batches of notes were entered and which open lines were closed by hand, moved out of
[decisions.md](decisions.md) on 2026-11-25 to keep it short. History only: the rules they led to are in the topic
files listed in [../CLAUDE.md](../CLAUDE.md).

### Notes of 18 to 20 Oct 2026 (entered 2026-11-22)
- 17 rows (Source Keep, 12:00 Brisbane then 10 minutes apart), all Reconciled: 10 by `reconcile.py`, 7 by hand
  (W Support, whose payee never fits "ANZ ACCESS ADVANTAGE", and the 6 ANZ NZ Go rows).
- Not created: "Weekly Allowance" (Growth Saver to Flex 3,000) and "Wise Top-up for Vapes" (Flex to Wise 50),
  both own-account transfers whose bank lines were already paired.
- ANZ NZ Go rows: Amount = NZD / 1.2273 (the platform NZD rate), so the rollup of the NZD match gives a
  difference of 0. The alternative, the Wise NZD rate of the same days (about 1.226), would leave a few cents
  of difference on every row.
- Owner's answers (2026-11-22): "Breakfast Dumplings NZD12" is the NZ Go line "EP Uncle Eric" (Uncle Eric's
  Dumplings, Taupo); it and "Breakfast Pumpkin Soup" are AA. "Taxi from Airport to Home with DiDi" (TO CLAIM)
  stays Mine (the claim pays it back) and belongs to the NZ trip project. The Gondola payee is "Skyline Rotorua".
  Own-account Transfer notes are never created as Finance Transactions. Still guesses: Swimming Pants =
  Shopping (as the T-shirt rule), Vapes = Smoking, Waiotapu, Gondola and the Hardstyle tickets = Entertainment.

### Notes of 9 to 12 Oct and 22 Nov 2026 (entered 2026-11-22)
- 29 rows (Source Keep, 12:00 Brisbane then 10 minutes apart), Paid From taken from the matching bank line. 28 are
  Reconciled: 17 by `reconcile.py`, 11 by hand with `split_match.py` (same-amount Oktoberfest rounds paired by
  merchant, the 12 Oct commute, W Support, the envelope, and the two split dinners). Fuel (22 Nov) was not reconciled
  at the owner's request.
- Split dinners (owner): the "Repayment for Dinner ..." notes are the friends' PAYMENT FROM lines, not transactions.
  Dinner Korean (Gamdang 163.30) = 81.30 after 40 + 42; Dinner Vietnamese (LS Rung 392) = 196 after 98 + 98.
- Money order 794 (Everyday) and envelope 8.15 (AMEX) for a friend, paid back as NZD 1,002.31 into ANZ NZ Go
  (owner: Transfers). Two Transfers to ANZ NZ Go; the NZ Go line is Status Transfer, counterpart the 794 line.
  AUD 802.15 = NZD 1,002.31 (1.249530) is in the Notes. The NZ Go side is not a match, so no rate difference shows.
- Payee "Hamilton's Hospility" in the notes was written as "Hamilton's Hospitality" (the bank line). The 28.00
  "Square Australia FoodFruitGourmet" round is the Hamilton's Hospitality Strathfield line.

### Notes of 5 and 18 to 26 Sep 2026 (entered 2026-11-22)
- 49 rows (Source Keep, 12:00 Brisbane then 10 minutes apart), 48 linked and Reconciled (24 by `split_match.py`, 24 by another session's
  `reconcile.py` run while this one waited for the lock; every difference is 0).
  Paid From from the note, else from the matching bank line. Claude Pro (note 5 Sep) is the AMEX line of 4 Sep, Khao
  Kluk Kapi (note 20 Sep) the AMEX line of 19 Sep.
- Salary (25 Sep): Amount and Payee from the Everyday line ("SALARY DELTA INSIGHTS P", 5,318.67), Income.
- "Refund for Taxi from Superordinary to home" (19 Sep note, AMEX +1.22 on 18 Sep) is no transaction of its own:
  the taxi is 7.16 - 1.22 = 5.94 with both lines linked. "Refund Taxi from Juan to Home" (AMEX +13.48 on 18 Sep) belongs
  to the 5 Sep "Taxi from Juan to Home" (owner): 30.92 - 13.48 = 17.44, both lines linked, Reconciled.
- A friend's flights for the Auckland team event (AA, project Delta Insights Team Event Auckland Trip): BNE to AKL on
  Flex (Jetstar 319, booking reference in Notes, linked) and AKL to BNE on ANZ NZ Go (NZD 367 = AUD 299.03 at 1.2273,
  linked 2026-11-22 to the Air New Zealand line -367.00 NZD on 24 Sep, Manual, Reconciled, difference 0).
  Payee changed from "Jetstar" to Air New Zealand (owner agreed, 2026-11-22), as on the line.
- ANZ NZ Go statements May to Sep 2026 imported 2026-11-22 (13 lines, balances chain 53.28 to 35.36 into
  October's opening). The lines before September (a Crunchyroll share, insurance, KiwiSaver, a ticket sale
  transfer, two repayments from a friend) have no Finance Transactions (those start in Sep).
- Payees as written in the notes (Quitmed for the Kogan line "Quick Rx Pty Ltd", Urban Purveyor Group for
  "WINGHAS"), except "DiDi" for "DiDi Mobility" and "Yuen's Market" for "Yeun's Market" (as on 13 Sep).
- Car wash = Car Maintenance (owner agreed). Khao Kluk Kapi stays on 20 Sep, the note's date (owner); the
  AMEX line is dated 19 Sep. Claude Pro: the AMEX charge is dated the 4th every month, the notes the 5th.

### Notes of 20 and 21 Aug and 23 Nov 2026 (entered 2026-11-23)
- 10 rows (Source Keep, 12:00 Brisbane then 10 minutes apart). 8 linked to their lines with `split_match.py`:
  Travel eSIM Japan 500MB x8 days (Trip.com, Wise 3.53 = USD 2.52, Travel, Japan Tokyo Trip), two Commutes (Translink
  1.50, Everyday), Coffee (The Lord Lamington Bar 7.49, AMEX, AA), W Support (Joint Main 1,000, Flex), Internet (Rush
  Broadband 71.95, AMEX, Utilities), Beer (3.40) and "Beer and wine with <two friends>" (41.33, me&u line, Alcohol, Mine;
  first entered as "for others" under Gifts, renamed by the owner), both AMEX with Payee Brunswick Hotel and the note's merchant in Notes.
- Pokies 50 (20 Aug, Cash, Gambling): its cash line is generated by the next `reconcile.py` run.
- Toll Road Top-up 20 (23 Nov, Tolls): no account and no bank line yet, like the 22 Nov Fuel.

### Notes of 23 Aug 2026 (entered 2026-11-23)
- 10 bank rows (Source Keep, 12:00 Brisbane then 10 minutes apart), each linked to its line with `split_match.py`
  and Reconciled. Project Japan Tokyo Trip except Rent (Madison Heights 560, Everyday, Rent, Mine, no project: the
  owner marked it as an Australian transaction). Wise rows: Love Hotel (Stellate 138.41, JPY 15,730, A,
  Accommodation; its Wise line was redated from 22 to 23 Aug at the owner's request, see below), Costume and Alcoholic Drinks at
  Love Hotel (12.32, Alcohol, owner), Lunch (Gyukatsu Motomura 51.22), Hotel Early Check-in (Hotel Ginza Daiei 8.79,
  Accommodation), Beer (FamilyMart 2.74, Alcohol), Shopping Clothes (Uniqlo 226.06, Clothing, Mine), Socks
  (Cocokarafine 22.87, Clothing, Mine), Alcoholic Drinks (FamilyMart 14.07, Alcohol, owner).
  AMEX: Hotel Booking for Matsumoto Hotel Morschein (Agoda 295.77, A, Accommodation).
- JPY cash (owner's choice, 2026-11-23): Bank Account "JPY Cash" (`JPYCash`, Account Currency JPY, Last Rate
  110.619469 from 1 Sep 2026) was added. The 1 Sep "Japanese Cash in Tokyo Trip 40k" (AUD 361.60, JPY 40,000,
  bought from a friend) changed from a Travel expense to a Transfer from Everyday into JPY Cash (still matched to
  its Everyday line, no Category), so the cash spends are recorded one by one instead. Cash spends on 23 Aug at
  that rate: Orange Juice (JPY 350 = 3.16, AA), JPY cash gift to a friend (JPY 200 = 1.81, AA, Gifts), Cash Card
  Topup (JPY 950 = 8.59, Public Transport). Whatever of the JPY 40,000 is not entered stays on JPY Cash.
- A Wise line's date can be corrected by hand (the Love Hotel line, Wise ID CARD_TRANSACTION-4228729316, 22 to 23
  Aug; Notes say so). So that the next export does not create it again, `statement_compare.py` now first pairs
  incoming and existing lines with the same Bank Reference and amount, whatever the date (tested offline).
- Wise 23 Aug lines Big Echo Ginzasukiyabas 40.04 (JPY 4,550) and Lawson 10.11 (JPY 1,148) are in the 24 Aug notes
  (created on the note's date, lines left on 23 Aug).

### Notes of 30 Aug 2026 (entered 2026-11-23)
- 12 rows (Source Keep, 12:00 Brisbane then 10 minutes apart in the note's order). Rent (Madison Heights 560,
  Everyday, Rent, Mine, no project), linked and Reconciled. The rest project Japan Tokyo Trip.
- "Cash from <friend> JPY10000": Transfer Everyday to JPY Cash, AUD 90.40 at 110.619469, Payee the friend. The JPY
  40,000 paid back on 1 Sep (PAYMENT TO <friend> -361.60) included it, so "Japanese Cash in Tokyo Trip 40k"
  became JPY 30,000 / 271.20 (name kept, Notes say so) and the line is split -271.20 / -90.40 (Method Manual).
- Cash spends at JPY Cash Last Rate: Takoyaki (JPY 700 = 6.33, A), Shaved Ice (500 = 4.52, AA), Bomber Jacket Ueno
  (6,600 = 59.66, Mine, Clothing). No Payee (the note names none). Food and Soft Drinks for the first two.
- Wise rows, linked with `split_match.py` by amount and note order: Lunch Oyakodon (Payee Azuma, from the line
  "あづま", 33.68, A), Bedsheet (Nitori 55.93, A, Home and Hardware), Coffee (Cafe Veloce 8.83, A), Alcoholic Drinks
  (Lawson 4.19 / JPY 479, Alcohol), Dinner Tonkatsu (Narita Airport 62.47), Cosmetics for mom (Narita Airport 58.85,
  Gifts), Snacks flight (Lawson 5.61 / JPY 641). Empty share flag = Mine.
- JPY Cash tally (owner, 2026-11-23): the 10,000 is part of the 40,000; the 2,200 in the notes is what was left after
  the 10,000 that morning and the 30 Aug cash spends. The 23 Aug cash spends (JPY 1,500) came from cash left over from
  an earlier trip: "Leftover JPY from Previous Japan Trip", Income from JPY Cash, 22 Aug (first day), JPY 1,500 =
  13.56, Other Income (guessed), Mine. The other 30,000 is "Cash Trip Expenses", 22 Aug, JPY 30,000 = 271.20, A,
  Travel. Both cash lines generated and Reconciled. JPY Cash now ends at JPY 2,200 (AUD 19.89). The 30,000 Transfer
  was redated from 1 Sep to 22 Aug 11:50 Brisbane (owner), so the running balance never goes below 0; its Everyday
  line stays on 1 Sep, still matched.

### Notes of 28 and 29 Aug 2026 (entered 2026-11-23)
- 17 rows (Source Keep, project Japan Tokyo Trip, Paid From Wise, Original Amount JPY, 12:00 Brisbane then 10 minutes
  apart in the note's order per day), each linked to its line with `split_match.py`. 28 Aug: Beer (Lawson 25.64,
  line dated 27 Aug), Love Hotel Stay at Sara Grande (Payee Hotel Sara Grande, owner, 236.79, Accommodation), Lunch
  pasta (Yomenya Goemon), Accommodation Tax (Hotel Sunroute Plaza Shinjuku 1.75, Accommodation), Clubbing Ticket
  (Zouk Tokyo 43.64, Entertainment), Alcoholic Drinks (FamilyMart 2.20), Soft Drinks (7-Eleven 4.36 / JPY 500, owner),
  three Alcoholic Drink in the Club x2 (Zouk Tokyo 23.61, 17.50, 17.51; the note's single "Alcoholic Drink in the
  Club" was dropped, owner), Taxi from Club to Hotel (Uber 37.05 / JPY 4,233, Taxi, last of the day, owner).
  29 Aug: Haircut (Kuefu 56.00, Mine, Personal Care), Lunch Tempura (Tempura Hisago), Dinner sushi (Tachizushi
  Yokocho), Alcoholic Drinks and snacks (FamilyMart 26.01, Alcohol), Airport Shuttle Bus (Limousine Web 62.99 /
  JPY 7,200, Payee Airport Limousine, Travel, owner). All A except Haircut.
- Taxi from Ayano House to Train Station (28 Aug, Uber, Taxi, A): the note said 8.79 / JPY 1,008, but no line has
  that amount; linked to the Uber line 12.25 / JPY 1,400 at the owner's request (Amount 12.25, Notes say so).

### Notes of 26 and 27 Aug 2026 (entered 2026-11-23)
- 23 rows (Source Keep, project Japan Tokyo Trip, 12:00 Brisbane then 10 minutes apart in the note's order per day),
  each linked to its line with `split_match.py`. AMEX: Hotel Booking Sunroute Plaza Shinjuku (Agoda 331.94, A,
  Accommodation; line dated 26 Aug). The rest Paid From Wise with Original Amount JPY; three 27 Aug rows (Breakfast
  JR East, Coffee Starbucks, Breakfast FamilyMart) have Wise lines dated 26 Aug. Categories: meals, coffee, soft
  drinks as Food and Soft Drinks; beers and alcoholic drinks as Alcohol; train and bus tickets as Public Transport;
  Baseball Tickets as Entertainment; Locker as Travel; T-shirt (Mine) as Shopping; Socks and earrings as Clothing
  (guessed); Band-aid (AA) as Health. The bus ticket note had no merchant: Payee "Alpico Kotsu" from the Wise line
  "Alpicokotsuticket" (guessed). Empty share flag = Mine.

### Notes of 25 Aug 2026 (entered 2026-11-23)
- 13 rows (Source Keep, 11:40 Brisbane then 10 minutes apart in the note's order), each linked to its line with
  `split_match.py` and Reconciled. Utility Bill (Altogether 145.77, Utilities) and YouTube Premium (6.60, Payee a
  family member as in Sep and Oct, Subscriptions): Everyday, Mine, no project (owner: the lines between the
  separators). The 11 Wise rows: project Japan Tokyo Trip, A, Paid From Wise, Original Amount JPY: two Beer at
  Combini (Fua-Sutoshiyotsupuguran 8.01 and 8.02, lines dated 24 Aug; JPY 910 each as on the lines; the note's 510 was
  a typo, owner confirmed), Beer, three Alcoholic Drinks rows (Don Quijote, Jms Furinkazan, 7-Eleven "and snacks") as
  Alcohol; Coffee and breakfast, Bento Boxes, Dinner (Kuranomukou) as Food and Soft Drinks; Train Tickets from Tokyo
  to Matsumoto (JR Central 126.29) as Public Transport; Karaoke (Joyjoy Matsumoto Stn) as Entertainment.

### Notes of 24 Aug 2026 (entered 2026-11-23)
- 15 Wise rows (Source Keep, project Japan Tokyo Trip, 12:00 Brisbane then 10 minutes apart, Paid From Wise,
  Original Amount JPY), each linked to its line with `split_match.py`. Karaoke (Big Echo 40.04, Entertainment),
  Alcoholic Drinks (Lawson, Alcohol), three Disney Premier Access (Entertainment), Cold Drinks, Popsicle, Lunch,
  Snacks and Cold Drinks, Gyoza Dog and Beer, Popcorn, Dinner Monjayaki (Moheji) (Food and Soft Drinks), Hotel near
  Disneyland (Grandnikko Tokyobay Mai 183.89, Accommodation), all A; Keychain and Balloon Disney (AA, Gifts, owner).
- W Support (Joint Main 1,000, Flex, Support Payments) and Health Insurance (AHM 163.05, Everyday, Insurance): Mine,
  no project (owner), 11:40 and 11:50 Brisbane (before the trip rows, as in the note), linked and Reconciled.
- Wise 24 Aug lines Fua-Sutoshiyotsupuguran 8.01 and 8.02 are in the 25 Aug notes (Beer at Combini).

### Notes of 3 to 6 Aug 2026 (entered 2026-11-23)
- 13 transactions, all Reconciled. Virgin Australia BNE to Bali x2 (1,260.08, project Thailand EDC Trip) is linked to
  its three AMEX lines (623.43, 623.43, 13.22) with `split_match.py`. AirAsia Bali to Phuket (Wise, IDR 5,650,064) has
  the Wise line of 4 Aug. Commute 4 Aug linked by hand to the 4 Aug Translink line (the 2 and 5 Aug -1.00 lines stay
  open: no notes).
- 3 Aug ATM 290: no transaction; its Cash line already existed (BL- reference).
- 6 Aug Australia Post withdrawal 173.40: 40 kept as cash, 133.40 bought an NZD 160 money order for a friend's passport
  extension, repaid NZD 160 into ANZ NZ Go the same day. Owner: only the 133.40 is a Transfer. Recorded as a Transfer
  Paid From Cash to ANZ NZ Go (Original NZD 160), so the Cash account keeps the 40.
- Joy-con x3 and sleeping bags x2 (cash, Facebook Marketplace) added as Finance Assets with Purchase links.
- Guessed categories (owner to confirm): Pets for the dog hotel deposit, Shopping for the Joy-cons and sleeping bags.

### Notes of 7 to 13 Aug 2026 (entered 2026-11-23)
- Rows from the notes (Source Keep, 12:00 Brisbane then 10 minutes apart in the note's order per day), all linked
  with `split_match.py` (the Finnair flight to both AMEX "AMERICAN EXPRESS INT'L" lines of 804.30), difference 0.
  Project Thailand EDC Trip for the two flights.
- "Grocery Woolworths AMEX" (13 Aug, no amount): the AMEX line MACARTHUR BRISBANE 120.77 (the rest after the
  Special9873 0.05 and Special3054 0.75 parts; those card lines are dated 14 Aug). Share A guessed from the other parts.
- The AMEX Travel booking fee 1.42 has no AMEX line and is not a row of its own (owner, 2026-11-23): it is in the
  Notes of the Finnair flight. The 12 Aug "Platinum Annual Travel Credit" +450 is linked to the flight as its
  refund, so its Amount is 1,158.60 (1,608.60 - 450), Reconciled with difference 0. 20 rows in all.
- Payees: "Osso" for the EatClub line (venue rule), "Satay Boss" for PAYO PAYMENTS (note merchant PAYO in Notes),
  "ATO" for the GST BPAY as on the earlier GST row, "Joint Main" for W Support (ANZ Access Advantage line, 10 Aug),
  "CSIS Espresso Bowen Hills" (the note's "Expresso" in Notes).
- Camping Expenses (paid to a friend) = Food and Soft Drinks (owner; there is no activity category). Concert Ticket =
  Entertainment (guessed).
- AMEX MCDONALDS BEAUDESERT 18.95 (8 Aug, no note): "Lunch Fast Food", Payee McDonald's, A, Food and Soft Drinks,
  Source Manual (owner), 12:50 Brisbane after the day's notes, linked and Reconciled.

### Notes of 14 to 19 Aug 2026 (entered 2026-11-23)
- 32 rows (Source Keep, 12:00 Brisbane then 10 minutes apart in the note's order per day), each linked to its bank
  line (`split_match.py`, or another session's `reconcile.py` run that picked some up first). Paid From from the note,
  else from the line. No project except Hotel Ginza Daiei (Agoda 73.66, AMEX, A, Japan Tokyo Trip).
- Two items paid for friends and paid back into another of my accounts are Transfers (the "Paying for someone"
  rule), no Category, each matched to its charge line; the receiving line is Status Transfer with the charge line
  as Transfer Counterpart. The "Return" / "Transfer back" notes are not transactions of their own:
  - 19 Aug money transfer at Australia Post (Everyday 148.40) for a friend's sister's passport tax, paid back as
    NZD 179.00 into ANZ NZ Go the same day (1.206199 NZD per AUD, in the Notes): Transfer Everyday to ANZ NZ Go.
  - 17 Aug Kogan Mobile voucher (Kogan card 154.00) for a friend, paid back 154.00 into Everyday (PAYMENT FROM):
    Transfer Kogan to Everyday. The note's last field "Help" is not a project, so it is in the Notes.
- "Taxi from Juan House Party to Home" (16 Aug note, no amount): the DiDi AMEX line of 15 Aug, 18.50.
- Payees: "Just Vapes" for OZ SHOPS AUBURN as on 31 Aug (the note's merchant is in Notes); "Artie and Mai" for the
  EatClub line (venue rule); "Calida" for the note's "Califa" (the line). Both Vape Pod rows (17 Aug Kogan, 18 Aug
  AMEX) have Payee "Quit Hero" (owner, 2026-11-23); the notes said "Quitmed" and "Quit Rx", both lines read "Quick Rx Pty Ltd".
- Categories: Parking for the airport parking (AA), Pets for the dog hotel, Smoking for vapes, Gifts for the
  chocolate present, Food and Soft Drinks for the Chocolate Macadamia and the show food.

### Notes of 22 Aug 2026 (entered 2026-11-22)
- 3 rows (Source Keep, project Japan Tokyo Trip, 12:00 Brisbane then 10 minutes apart), each linked to its line with
  `split_match.py` and Reconciled: Taxi from Home to Airport (Uber 18.14, AMEX, Taxi), Medicine (Welcia, Wise JPY 1,188
  = AUD 10.46: the note's 10.44 is the AUD-funded part with its fee, plus JPY 2 from the JPY balance = 0.02; Health)
  and Shisha bar (Suutopia, Wise JPY 8,107 = AUD 71.34, A, Entertainment like club entry fees, owner's choice). Amount = the Wise line's AUD.

### Notes of 31 Aug 2026 (entered 2026-11-22)
- 4 rows (Source Keep), all linked by hand and Reconciled: W Support (Flex), Taxi from Airport to Home (Uber 32.94 on
  AMEX, no amount in the note; project Japan Tokyo Trip, as the NZ airport taxi), Vape x3 (108.85, line OZ SHOPS
  AUBURN; Payee "Just Vapes" as the 30 Sep vapes, the note's merchant is in Notes) and Halloween Tickets x2 (Everyday
  -160, fully refunded by the 4 Oct PAYMENT FROM +160: Amount 0, both lines linked, Entertainment, A).

### October bank lines without notes (entered 2026-11-22, owner's request)
- 8 rows (Source Manual), each linked to its line and Reconciled: W Support (5 Oct, Flex 1,000), Commute (13 Oct),
  Crunchyroll (21 Oct, ANZ NZ Go NZD 6.66 = AUD 5.43, Subscriptions, Mine, as the Recurring rows) and five interest
  credits as Income, Interest (ANZ: Flex 6.29, Growth Saver 7.87 and 408.08 on 30 Oct; ING Savings Booster 0.16 and
  0.20 on 31 Oct). Left in October: the 4 Oct Everyday credit +160 (no note yet) and the two items in "Notes of 12 Sep".

### Notes of 12 Sep to 1 Oct 2026 (entered 2026-11-22)
- 18 rows (Source Keep, 12:00 Brisbane then 10 minutes apart), all linked by hand with `split_match.py` and Reconciled.
- Late Lunch Banquet x5 (Longwang Chopstick 412.70, A) = 165.20 after two friends' PAYMENT FROM lines (165 and
  82.50), both linked to it. The "Transfer back" notes were not created (split bill rule).
- Yunnan Trip Tour x2 (Flex 2,092.05 to a person, currency exchange USD 1500): one Travel expense, project China
  Yunnan Trip, Original Amount USD 1500, like the USD 1400 one.
- 2026-11-23 (owner): the two "Yunnan Trip Tour x2" transactions (13 Sep USD 1,500 = AUD 2,092.05, 22 Oct
  USD 1,400 = AUD 2,032.14) were merged into one dated 22 Oct, "Yunnan Trip Tour for Mom and me", Amount 4,124.19,
  Original Amount USD 2,900, Notes listing both exchanges. Both bank lines are linked to it (difference 0); the
  13 Sep transaction was deleted. Then dated 31 Oct (owner: the cash was paid to Mom that night), last row of
  that day. The tour is USD 1,650 each less USD 450 for the owner (no flight and visa) = USD 2,850; the other
  USD 50 was a gift to the owner's brother (no small notes). AUD at the blended rate of both exchanges
  (4,124.19 / 2,900 = 1.422134): tour 4,053.08, gift 71.11 (Gifts, Mine, 31 Oct), the gift split off the 22 Oct
  line (its match there is -71.11, the tour's -1,961.03).
- First Finance Assets (owner's request): Washing Machine (Mykin MFLW800W, 479) and Compact Freezer (Devanti 31L,
  169.95), each with a Purchase link. Category Home and Hardware is a guess. The last note field "Major" is not a
  project, so it went to Notes.
- Payees (owner, 2026-11-22): "Appliances Online" (not "WinningComAu") and "Just Vapes" (line VITAL SQUAD
  CHATSWOOD, not "Iron Squad"). "Bunnings Online" kept.

### Notes of 13 to 17 Oct and the rest of 18 Oct 2026 (entered 2026-11-22)
- 24 rows (owner's notes without amounts, matched to the bank lines by Claude and agreed by the owner), all
  linked one to one by hand (Method Manual) and Reconciled. NZ Go rows at 1.2273 as above; Wise rows take the
  Wise AUD and original amount (Vio.com in EUR). "Lunch Indian" is dated 17 Oct, its NZ Go line 19 Oct.
- An NZD 100 transfer to a friend for personal use in NZ is an expense, Gifts, AA (owner's decision).
- "Hotel Deposit" (15 Oct) has no bank line (probably a released hold) and was not created.
- The 6 Nov expense claim +107.06 is split across the five TO CLAIM rows: 27.66, 18.36 and 20.71 in full, and
  the remaining 40.33 over the two NZD meals in proportion (Lunch Sushi 16.14 of 16.30, Dinner Chicken Burger
  24.19 of 24.44). The 0.41 left is the gap between the employer's NZD rate and 1.2273. The five are set to
  Reconciled by hand (every line linked).
- Guesses: Driver licence renew and Car rental = Transport, Hot Tub Spa = Entertainment, payee "AA New Zealand"
  for "EP AA Palmerston North", "Bicorre" for "ZLR*BICORRE BICORRE EAGLE FARM". "Major" in the concert ticket
  note went to Notes (no such project).

### Notes of 1 Sep and 6 to 8 Oct (2026-11-22)
- 12 transactions. Refunds are linked to their bill, not separate transactions (split bill rule): Household
  Items 89.48 less the 12.35 hose refund = 77.13 (AMEX lines -89.48 and +12.35, difference 0); the 1 Sep
  grocery 111.07 less the 14.99 container refund = 96.08 (Everyday refund line linked; the card charge has no
  bank line, so it stays Partly Reconciled with a difference of 111.07). The earlier separate refund
  transactions (for example "Refund for Taxi from Airport to Home") were left as they are.
- The note named a card "Special7850" that did not exist: Bank Account "Supermarket Slayer Card 7850" was added
  like the other three.
- JPY 40,000 cash for the Tokyo trip (22 to 30 Aug), paid back to a friend on 1 Sep: Travel expense like the
  USD cash for Yunnan, Original Amount JPY 40,000, no JPY cash account (the trip was over).
- Pokies Win 15.65 in cash: Income, Gambling; its cash line was generated and matched.
- Card 7850 lines from the owner's screenshot: Load 200.00 (3 Jul, paired with the AMEX SPECIAL.GIFT line),
  ALDI 84.80 (14 Jul), ALDI 111.07 (3 Sep, linked to the 1 Sep grocery, now Reconciled), Woolworths 4.13 (7 Sep).
  The 14 Jul and 7 Sep purchases have no transaction yet (no notes for them).

### Notes of 2 to 5 Oct (2026-11-22)
- New project "SEQ to Northern NSW Loop Road Trip", 2 to 5 Oct (dates from the notes). In it: all of 2 Oct
  except the 7-Eleven fuel, all of 3 Oct except the commute, all of 4 Oct except rent, and only the KFC lunch
  and the coffee on 5 Oct.
- 25 transactions. The TK Maxx line (82.96) is split over two transactions (Pants 39.99 Mine, Household items
  42.97 A) instead of one with Notes, so each part has its own category and share.
- "Hotel Warwick Vines Motel at Expedia" (payee "Travel Reservation") against EXPEDIA -110.93 on AMEX: not
  auto-confirmed (payee shares no word with the line), linked by hand at the owner's request.
- "Drinks Iced Chocolate" payee corrected to "Wisteria Heavenly" as on the Kogan line.

### Open lines from April to August closed by hand (2026-11-23)
- Owner's instructions, for lines with no note behind them. 29 rows (27 after 2026-11-24), Source Manual, linked
  with one `split_match.py --batch`, all Reconciled:
  - W Support 5 and 12 Jul (Flex 1,000, Payee Joint Main); Salary 7 Jul (Everyday 30,250, Delta Insights).
  - Two AMEX charges spent by W and paid back by PayID on 13 Jul (Air New Zealand 353.40, Malee Mad 206.86): first
    created as Amount 0 / Share AA transactions linked to both lines; on 2026-11-24 the owner preferred no
    transaction, so both were deleted with their matches and each charge is paired with its credit as Status
    Transfer (Transfer Counterpart both ways). It is not my money, so no cost or category is recorded.
  - Parking 27 Jul: "EASYPARK PRAHRAN" is the EasyPark app (Australian office in Melbourne), so the descriptor's
    suburb is not where the car was; the owner was in Canberra, project Canberra Ski Trip stays.
  - Crunchyroll 21 May, 22 Jun and 21 Jul (ANZ NZ Go NZD 6.66 = AUD 5.43), set Reconciled by hand (rollup difference 0).
  - Parking 27 Jul (EasyPark, AMEX 11.82, project Canberra Ski Trip).
  - All open Credit Interest and Bonus Credit Interest lines (30 Apr, 29 May, 30 Jun, 31 Jul; Flex and Growth Saver;
    Interest, Payee ANZ).
  - Taxi from Badminton to Burmese Restaurant 1 Aug (DiDi, AMEX 11.32, A); Commute 5 Aug (Translink, Everyday 1.00).
  - All open AHM lines as Health Insurance (7 Apr, 20 Apr, 4 May, 18 May, 1 Jun, 15 Jun, 10 Aug; Everyday 163.05).

### Open lines from 14 Aug closed by hand (2026-11-23)
- Owner's instructions, for lines with no note behind them. All Source Manual, linked with `split_match.py`
  (Method Manual), all Reconciled:
  - Crunchyroll 21 Aug and 21 Sep (ANZ NZ Go, NZD 6.66 = AUD 5.43 at 1.2273, Subscriptions, Payee Crunchyroll),
    as the 21 Oct one. Set Reconciled by hand (the rollup difference is 0).
  - Credit Interest and Bonus Credit Interest of 31 Aug and 30 Sep on Flex and Growth Saver (Interest, Payee ANZ).
  - Commute 14 Sep (Translink); Parking 26 Sep (Payee CellOPark, from the Bank Rule); two DiDi taxis 18 and
    26 Sep (Taxi, A); Grocery 29 Sep on card 4481 (ALDI, Groceries, A).
- "Leftover CNY from Previous China Trip" is now Other Income from CNY Cash, like the leftover JPY. That showed
  `cash_lines.py` did not update a line whose Type changed while amount, date and name stayed the same: it now
  also compares Transfer or not.
- Still open from 14 Aug: the 14 Aug Woolworths remnants on cards 9873 (-0.05) and 3054 (-0.75), the Flex
  transfers from Growth Saver in November (Growth Saver lines end on 30 Oct) and the transactions waiting for
  newer statements.
- Two `split_match.py` runs in a row stopped with `Busy` naming another split_match run less than a minute
  old, although nothing else was running here. They wrote nothing and worked on retry.

## 2026-11-26: notes for 24 to 26 Apr 2026 (Sydney Microsoft AI Tour 2026 Trip)

- 32 rows (Source Keep) with `create_transactions.py`, amounts and accounts from the bank lines where the note had none
  (AMEX unless the note said ANZ). Project Sydney Microsoft AI Tour 2026 Trip on every row except the Powerball bought for a friend
  (The Lott 6.30, Everyday, Gifts, as the note said Gift). "Cash Withdraw 140" (25 Apr) was already a Cash transfer pair: no transaction.
- Matched with `reconcile.py --apply`; the four pairs it left to the owner (The Lott / TATTS ONLINE, Eventbrite / "EB *SAT 25
  APRIL-ANZAC", the two identical Wahlburgers 26.71 lines one each to "Beer" and "Beer Jug") linked with `split_match.py --batch`.
- The 24 Apr Ivy Heinekens are on Ivy lines of 24 Apr (8.76 x2) and 25 Apr (9.87 x4, 19.73), posted after midnight.
- Owner's answers (2026-11-26): 24 Apr DiDi 11.68 = "Opera house to Club", 13.04 = "club to hotel" (descriptions and
  times swapped). "Mover Van Rental" (62.16, Everyday PAYMENT TO a friend, no project) in the new category Moving & Relocation.
  eBike Rental rows for ARIO 15.69, Lime 16.39 and Hello Bike 2.50 (A, Transport). Opal 25 Apr 4.62 and 26 Apr 27.57
  (Mine, Public Transport, Payee Transport for NSW). "Taxi from Airport to Home" (27 Apr 00:17, DiDi 34.75 line of 26 Apr, A,
  in the trip project). Line left open: 25 Apr PAYMENT TO a person 8.00.
- Still guessed: "Oyster" = Christies Seafood Glebe 34.41 (Everyday), "Salmon Sashimi" = Sushi Bar at the Fish 19.96 (AMEX);
  LIV Sydney club entry as Entertainment; Payees "Caffe Lev" (note said "Cafee Lev") and "Don & J Pty Ltd".

## 2026-11-25: notes for 5 to 16 Jun and 24 to 25 Nov 2026

- 60 rows (Source Keep, 12:00 Brisbane then 10 minutes apart in the note's order per day). 49 linked with one
  `split_match.py --batch` run and Reconciled; the four Cash rows (Vape Moggin 60, Pokies 90, Pokies Win 50.55 as
  Income, Office Chair 190) by their lines from `cash_lines.py`. The 24 and 25 Nov rows wait for their bank lines.
- Later the same day (owner): Pitbull Concert Ticket and Lunch Burger changed to A; added 25 Nov Groceries 33.75 (A)
  and Snacks Cake 2.95 (AA, Food and Soft Drinks). No account in the notes.
- Owner's answers: "Income Tax" 82,434.30 is an Expense (Tax) on AMEX as written; Salary 12,557.33 is Everyday;
  the cash vape has no Payee; "Ayanochan Goodbye and Salmon Party" (Everyday 80 to a friend) is Food and Soft Drinks.
- Parking fines are now **Parking Fines** (owner's comment). The 30 Jun and 3 Jul parking fines were already Parking
  Fines when checked, and so was "Car Tow Collect" (2 Jul). The owner then moved the tow rule to Parking Fines too.
- Payees written (owner, 2026-11-25): the suggested ones, the party row as the friend's name, and "Sabzi Mandi (24x7
  Fruit and Vege)" for the 247FRUITV line. Every Pokies Win row was already Gambling (Income).
- Not transactions: "Special Grocery Gift Card 3054" (already the AMEX SPECIAL.GIFT / card 3054 Load pair) and
  "Cash Withdraw for Office chair" (already a Cash transfer pair). Office Chair is a Finance Asset (Furniture,
  Purchase link 190, Total Cost 190).
- Amounts from the lines where the note had none: Homeware and Games Kmart 52.00, Table tennis 20.19, Dinner skewer
  49.37, Fruits and vegetables 16.17 (247FRUITV), Grocery Indian 22.47 (Gol Gappa), Breakfast Bread 9.94, x3 Beer
  39.27, Bowling 39.80, Yakiniku 86.58, Lunch Ramen 42.00. Accounts from the lines where the note had none.
- The 16 Jun Commute is the 15 Jun Everyday Translink line; the 6 Jun MET rows are on 7 Jun Everyday lines.
- Guessed (to confirm): Bowling as Sport and Fitness, Board game entry as Entertainment, Kmart homeware as Home and
  Hardware, Office Chair as Home and Hardware.
- Left open (no notes): 9 and 12 Jun Everyday Translink lines, 15 Jun AMEX Prime Video 2.99, 1 to 5 Jun lines
  (notes before 5 Jun not entered yet).

## 2026-11-24: notes for 17 to 26 Jun 2026

- 49 rows (Source Keep, 12:00 Brisbane then 10 minutes apart in the note's order per day), 48 linked with one
  `split_match.py --batch` run; the cash Vape (Punk Apes, 25 Jun, A) by its line from `cash_lines.py`.
- Account from the bank line where the note had none (AMEX for most, Everyday for "ANZ"). "Rent" had the account in
  the share field: Everyday, Mine.
- "Badminton and Lunch" (22 Jun note, one Everyday payment of 52.10 to a friend) is two rows on 21 Jun (owner):
  Badminton 19.10 (Sport and Fitness) and Lunch 33.00 (Food and Soft Drinks), both A, the line split between them.
- New category "Investment" (Expense, no parent), owner's choice: "Kiwi Saver" (ANZ NZ Go NZD 1,042.86 = AUD 849.72
  at 1.2273, Payee "Milford KiwiSaver Plan", no project), set Reconciled by hand (rollup difference 0).
- The ticket sale row (26 Jun, ANZ NZ Go NZD 482.21): the owner is a middle man. A ticket resale company paid the owner
  earlier for the friend's ticket and this passes it on. Amount 0 (Other Expense), the outgoing line linked; it stays
  Partly Reconciled until the earlier resale payment is found and linked.
- The 25 Jun Wise payment to my own name (NZD 1,568.45, AUD 1,288.95) and the ANZ NZ Go credit of the same NZD
  amount are paired as a transfer by hand (different currencies, so `reconcile.py` does not pair them).
- "A Return ..." notes (24 Jun) are Partner's repayments: the two Everyday PAYMENT FROM lines (+51.25, +63.90) stay
  open until the bills (before 17 Jun) are entered.
- Payees from the lines where the note's merchant was a processor or another name (note's merchant in Notes):
  "JJ & PK" (note Square), "Chattahoochee Joe's" (note Bank Vault Lounge), "Hair Studio Monochrome" as before.
  "Grove Social" for the EatClub line (venue rule). "1l4.50" (Ice for house party) is 4.50, the line.
- Categories confirmed by the owner (2026-11-24): Health for "Grocery medicine", Groceries for "Ice for house party",
  Entertainment for the Eat Street night market entry, Gifts for the GoFundMe donation, Food and Soft Drinks for the
  AA birthday lunch for Partner. The Payees taken from the lines stay. The cash vape's Payee is "Valley Tobacco" (owner).

## 2026-11-23: notes for 27 Jun to 3 Jul 2026

- 37 rows (Source Keep) plus one Manual, all linked with `split_match.py --batch` and Reconciled. Account taken from
  the bank line where the note had none (AMEX for most; Everyday for "ANZ").
- Split bills (repayment notes are not transactions): "Dinner Skewer with friends" (3 Jul, Soul Memory Restaurant,
  Everyday, A) Amount 70.22 = 184.22 less three friends' 45, 35 and 34 (Everyday 3 and 4 Jul, linked); the 2 Jul
  Death and Taxes drinks (AMEX, Mine) Amount 40.58 = 100.58 less a friend's 60 (Everyday 2 Jul, linked).
- "Special Grocery Gift Card 7850" (Karta 200, Transfer) was already the AMEX SPECIAL.GIFT / card 7850 Load pair:
  no transaction. The AMEX "KARTA PD STRIPE" +20.00 of 3 Jul is "Refund AMEX Special Grocery Gift Card" (Income,
  Refund, Payee Karta, Source Manual), as the 9 Sep one (owner).
- Parking fines (owner): the 137.50 one is the 30 Jun note, on the 1 Jul Flex BPAY line. The 3 Jul note is the
  Everyday BPAY of 333.00 (Amount and account changed from the note's 137.50 Flex). Payee "Brisbane City Council",
  the fine number in Notes. "Major" went to Notes on these, the lawyer and the tow.
- "Car Tow Collect" is Parking Fines, like the parking fines (Fines until 2026-11-25); "Hyokatsu for JC" is Alcohol like the other Hyokatsu rows (owner).
- Guessed (to confirm): Ekka tickets as Events; the Kmart / Target household rows as Home and Hardware; the Health
  Insurance note's share flag "W" as Mine (as before).

## 2026-11-23: notes for 4 to 10 Jul 2026

- 36 rows (Source Keep), all Reconciled: 34 linked with one `split_match.py --batch` run (36 matches); the two Cash
  rows (Pokies at Casino 50.00, Vape x2 85.00) by their lines from `cash_lines.py` in the following `reconcile.py --apply`.
- Combined at the owner's request: the 7 Jul dinner at The Lex (Amount 171.38) is linked to the AMEX W Brisbane line
  (-161.38) and the 6 Jul First Table reservation (-10.00).
- The 4 Jul lunch at Chu The Phat (EatClub, Payee the venue) and the badminton a friend paid are separate (owner, after
  first combining them): lunch Amount 51.76 = 77.63 less the friend's 25.87 share; "Badminton" 17.50 (Sport and Fitness,
  Everyday, A, Payee the friend). The friend's +8.37 (5 Jul) has two matches by hand, +25.87 on the lunch and -17.50
  on Badminton, as on 1 Aug. The note's "badminton 17" is 17.50 (owner).
- "Tokyo DisneySea x2" (Wise, 167.48): Original Amount JPY 18,800 (Wise split it 18,798 JPY + 0.02 AUD; the note says 0.03).
- The cash withdrawal note (ANZ Queen Street 90, 4 Jul) was already a Cash transfer pair (5 Jul lines): no transaction.
- "Rent" note had the account in the share field ("ANZ"): Everyday, Mine. "Returnt" saved as "Return"; "Major" went to Notes.
- Guessed (to confirm): "Intercom App Access" as Rent (Payee from the line, the note's PayPal merchant in Notes);
  the BNE to Canberra flight in Canberra Ski Trip although the comment said Japan Tokyo Trip; the Kogan Mobile voucher
  as Utilities.

## 2026-11-23: notes for 1 and 2 Aug 2026

- 15 rows (Source Keep), each linked by hand and Reconciled. 1 Aug: Commute (Kogan 0.50, line 31 Jul), six Poker
  settlements (Gambling, Everyday, Payee the friend; three wins as Income), Badminton 20.88 (Sport and Fitness, A),
  Lunch Burmese for x5 (Sorai, AMEX, A, 153.42 less two friends' 61.80 and 24.40 = 67.22), the Quit Hero vape
  starter kit (Smoking, Kogan; Payee "Quit Hero" from the description and the "Paypal *Quithero" line, the note's
  merchant in Notes). 2 Aug: Commute (Everyday 1.00), Rent (Everyday 560), W Support 12 (Flex 1,000, Payee "Joint
  Main" as the earlier rows, the note's "ANZ Joint" in Notes), Cake for potluck lunch (Kurtosh, AMEX, Food and Soft
  Drinks), Grocery Asian (Genki Mart, Kogan, AA).
- A friend's 2 Aug payment of 3.52 is their 24.40 lunch share less the 20.88 badminton they paid: matched +24.40 to
  the lunch and -20.88 to Badminton by hand. The other friend's 61.80 is linked to the lunch.
- One Poker note had 17.40 as paid, but its bank line is a 17.40 payment received: entered as a win (Income), to
  confirm with the owner.
- Left open: the 1 Aug Everyday Translink 2.00 line (no note).

## 2026-11-23: notes for 28 to 31 Jul 2026

- 16 rows (Source Keep), each linked to its line with `split_match.py` and Reconciled (difference 0).
- Account taken from the bank line where the note had none (AMEX for the beer, Kinn Imm, Criterion, Moshtix,
  Sunlit and PAYO lines). The 31 Jul Commute 2.00 is the 1 Aug Everyday Translink line left open before.
- Categories by the owner's comments: the club tickets (Flex, paid to a friend) as Events; the 28 Jul card 7195 Load
  of 70.00 is a gift from a friend, so Income (Other Income) matched to the Load line, not a Transfer.
- "Spotify Family Plan" (Notes "Payment to TLO with Amazon Gift Card", Wise, USD 23.80 = AUD 34.23, line 28 Jul): Subscriptions, not Gifts,
  because it equals the Spotify Premium series amount (to confirm with the owner).
- Payees: "David's Noodle" for the PAYO line (PAYO is the payment processor; note merchant in Notes);
  "The Criterion Tavern" from the line. "Major" (Oktoberfest note) is not a project, so it went to Notes.

## 2026-11-23: notes for 20 to 25 Jul 2026

- 25 rows (Source Keep), 24 linked to their lines with `split_match.py` and Reconciled. Project Canberra Ski Trip on
  all except the owner's marked rows: YouTube Premium (Everyday), the TMR seatbelt fine (Flex, Fines, AA), Utility
  Bill (Altogether, Everyday, A), Commute 23 Jul and 22 Jul (Everyday), Prescriptions and shoe insoles (Chemist
  Warehouse, AMEX, Health), and (owner, later) the 20 Jul Commute, 20 Jul Broadband and 21 Jul movie ticket.
- "ANZ" in a note is Everyday. Notes without an account took it from the line (AMEX; Flex for the fine).
- "Korean Dinner" (24 Jul, A) has Amount 0 and no line: a friend paid (Notes). Set Reconciled by hand.
- "Min Maw Kun Movie Ticket" (21 Jul, Everyday 50.00, comment "Donation"): Gifts (owner). "Major" on the Kookaburra Lodge note is not a project, so it went to Notes.
- Guessed categories (to confirm): Skitube add-ons as Public Transport (a train), "Ski gear upgrade" as Travel.
- The three Brumby beers are paid to "LS S AND D WILLIAMS NO" (the note's merchant): Payee "Brumby Bar & Grill"
  from the description, the note's merchant in Notes.
- The two 1 Day Skitube Add On rows (Mine and AA, Kogan 63.00) are on the 24 Jul lines (note 25 Jul).
- Left open: the AMEX DiDi credit +1.25 of 23 Jul (no note).

## 2026-11-23: notes for 26 and 27 Jul 2026

- 16 rows (Source Keep), each linked with `split_match.py` and Reconciled, except the cash Vape (its cash line comes
  from `cash_lines.py`). Project Canberra Ski Trip on all except the owner's marked rows: Vape (Cash), Health
  Insurance (AHM, Everyday), Grocery Beef Minced (IGA, AMEX), Rent (Everyday) and W Support 11 (Flex, Payee "Joint Main").
- "Coffee at Perisher Base" (26 Jul note) is the AMEX FARWILL line of 25 Jul. "Park Use Fee" is the Service NSW line
  of 27 Jul, set as Travel (to confirm). The note's "Tax from Airport to Home" was saved as "Taxi from Airport to Home".
- Payees from the lines: "Cafe Arboretum" (note "Arobretum"), "Kinn Thai" (note "Kinn Canberra"), "Metro Petroleum".
- The AMEX DiDi credit +7.27 of 27 Jul is a refund on "Taxi from Airport to Home" (owner): Amount 44.62 - 7.27 = 37.35, both lines linked, Reconciled.

## 2026-11-23: notes for 16 to 19 Jul 2026

- 23 rows (Source Keep); 21 linked with `split_match.py` and Reconciled. The two Cash rows (Vape 65.00, Pokies 21.90)
  wait for their lines from `cash_lines.py` at the final `reconcile.py --apply` (a parallel session was running). Project Canberra Ski Trip only on the two Perisher lift passes (Kogan, 16 Jul).
- Friend's repayments, as the owner decided: the 19 Jul +90 "dinner return" is split 18.42 (half of the drinks, renamed
  "Alcoholic Drinks for two with HKM", Amount 18.42) and 71.58 to "Seafood share plates" (Amount 52.91). The 17 Jul +80
  covers both Carindale drinks bills (57.99 and 21.25, both Amount 0); the extra 0.76 is an Income row "Drink for HKM
  Return" (Reimbursement).
- Ski Lift Pass: new category "Activities & Attractions" under Entertainment (Expense), created at the owner's request.
- Guessed categories (to confirm): "Drink for HKM" as Alcohol (repaid, so not Gifts);
  "Badminton and Mexican Lunch" as Sport and Fitness (as the 14 Sep "Badminton and Lunch").
- Payees: "The Criterion Tavern" (note "Criterion"), "BWS" (note "BWS Albion Hotel"), "IGA", "The Boundary Hotel".
- Left open: the 15 Jul Kogan Perisher lines (-228.00 x2) and other lines before 16 Jul have no notes yet.

## 2026-11-23: notes for 11 to 15 Jul 2026

- 27 rows (Source Keep), all Reconciled: each linked with `split_match.py`; the cash "Dinner and Drinks Korean"
  (14 Jul, Sul.Zip, A) has Amount 134.10 = 254.10 less two friends' repayments (+45 and +75, Everyday 15 Jul, linked)
  and its cash line (-254.10) from `cash_lines.py`. That `reconcile.py --apply` run also created the cash lines of the
  16 to 19 Jul Vape and Pokies rows. "Return for ..." and "... Return" / "Badminton Share" notes are repayments,
  not transactions. The ATM withdrawal note (300, Transfer) was already a Cash transfer pair: no transaction.
- "Badminton Court Hire" (11 Jul, AMEX, A): Amount 20.02 = 36.16 less two friends' repayments (+5.14 on 14 Jul and
  +11 on 12 Jul, Everyday), all three lines linked.
- The two 228.00 lift passes (Kogan, Mine and AA, project Canberra Ski Trip) are on the 15 Jul lines (note 14 Jul).
  The ALDI grocery on Supermarket Slayer card 7850 is on the 14 Jul card line (note 11 Jul).
- "Rent" note had the account in the share field ("ANZ"): saved as Everyday, Mine. The Health Insurance note's share
  flag "W": Mine (owner). "Heath Insurance" saved as "Health Insurance".
- Assets (Purchase links): Mask Wolf (Other), Jean Pants x2, Shoes White and Green, Shoes Navy Blue Tommy Hilfiger,
  Underwear three pack x2, Men's Snow Drift Gloves (37 Degrees South, bought from a friend), all Clothing.
- Ski Gear Hire (14 Jul) and Ski gear upgrade (25 Jul) set to Activities and Attractions (owner).
- Guessed categories (to confirm): Mask Wolf as Shopping, Card Game as Gambling (as Poker),
  Bag for A as Gifts, the flight as Flights.

## 2026-11-25: notes for 30 May to 4 Jun 2026

- 27 rows (Source Keep), nothing reconciled yet (owner: reconcile later). The 1 Jun Health Insurance already existed (skipped).
- "Return for Thai Dinner" notes are the friends' repayments, not transactions: "Thai Dinner for whole table" (4 Jun,
  Dodee Boran, A) has Amount 41.75 = 148.15 less 24.50, 40, 19.90 and 22 (Notes). Link the four PAYMENT FROM lines with `split_match.py`.
- Air Fryer (1 Jun, Everyday, 50.00, Home and Hardware): Finance Asset (Appliance, Brand Philips) and Purchase link; Payee "Marketplace" as noted.
- Not entered (no amount): 30 May "Uber to pickup A", "Uber by A (Returned by <friend> at a later date)", "Taxi from casino to home".
- Guessed (to confirm): Batting cage as Activities and Attractions; Milksha as Payee (note field said "We Partner");
  "Thi Ngoc Dung Tran" kept as Payee as written; Royal George written as "Royal George Hotel" (as before); Kmart Mount as "Kmart".


## 2026-11-25: notes for 21 May to 30 May 2026, the April flights and reconciliation to 4 Jun

- 28 rows (Source Keep) with `create_transactions.py`, accounts and amounts from the bank lines where the note had none.
- Flights (Flights, Sydney AI Tour Trip / Melbourne Estia Health Trip): 7 Apr "Flight Ticket from Sydney to Brisbane JW44UJ"
  78.00 (Everyday, Mine) and "... for both NJ9VFI" 262.00 (Flex, AA, one booking for both), 8 Apr "Flight Ticket from
  Brisbane to Sydney for Partner RVLQMR" 83.00 (Flex, AA), 29 Apr own return ticket 525.00, the 11.13 card surcharge and
  Partner's return ticket 525.00 (AMEX, AA). The 25 May Delta Insights claim +471.50 is split 78.00 (JW44UJ, in full,
  Reconciled), 131.00 (my half of NJ9VFI, Reconciled by hand) and 262.50 (own 29 Apr ticket: half claimed, the other half
  pending, Partly Reconciled). The surcharge (claim pending) is linked to its charge and Partly Reconciled. Partner's
  29 Apr ticket is not claimed (Reconciled). The 262.50 was first put on Partner's ticket and moved at the owner's request.
- The two identical 29 Apr Virgin 525.00 lines were assigned one each. The 23 May DiDi rides (owner): 10.59 "Charmy to Yoyo",
  16.75 "Yoyo to home". "Dinner with HKM Couple" is the Goukai 101.65 line (the note named no place).
- Small desk (27 May, Everyday 30.00, Payee Marketplace): Finance Asset (Furniture) and Purchase link.
- Casino Win 4.05 (Income, Gambling, Cash): its cash line came from `cash_lines.py`.
- Reconciled to 4 Jun: `reconcile.py --apply` confirmed the plain pairs; `split_match.py --batch` linked the claims, the
  Thai dinner (charge and four repayments), the desk, the Commutes, Air Fryer, Milksha, Hanaromart and the identical
  Ballpark and Royal George rows. The 30 May to 4 Jun rows are all Reconciled.
- `reconcile.py` crashed three times on a connection reset during a match POST; it now checks for the match before
  retrying (as `split_match.py`), and `recalc.py --days 1` recalculated the rollups the crashed runs skipped.
- Added after the owner's answers: 30 May "Uber to pickup A" 60.48 and "Taxi from casino to home" 14.00 (Uber, AA);
  "Uber by A" (AA) Amount 0: the 29 May 51.25 charge and Partner's 24 Jun +51.25 repayment are both linked. "Cookies for
  house party" (24 May, 54.02, Payee Kürtősh, the West End bakery behind "LS KÜRT_SH"). 19 May "Household items at Kmart"
  Amount 60.00 = 79.00 (18 May Kmart Stafford line) - 19.00 refund (21 May, laundry basket), both lines linked. All Reconciled.

## 2026-11-25: notes for 5 to 20 May 2026 and 26 Nov

- 52 rows (Source Keep) with `create_transactions.py`, amounts and accounts from the bank lines where the note had none.
  49 linked with `split_match.py --batch` and Reconciled; the two Cash rows (Vape Alibaba 60.00 A, Drying hanger 5.00)
  get their lines from `cash_lines.py`; Commute 0.50 (26 Nov, Everyday) waits for its Translink line.
- Two lines on one row: "Asian groceries" (6 May, A) = both Sunlit Asian Supermarket charges 120.32 + 26.99;
  "Trolley hire" (6 May) Amount 15.00 = Bunnings 115.00 charge less the 100.00 refund the same day, both linked.
- "Scam Vape" (20 May) is the Everyday PAYMENT TO 100.00 the same day, Other Expense (no scam or loss category).
- Guessed (to confirm): The Met 17 May lines 40.56 = "entry x2", 18.25 = "x2 Corona"; 6 May notes on the 4 and 5 May
  lines (Kmart 133.00 = household essentials, Bunnings 45.87 = household items, Chemist 25.00 = medicine, 35.97 = hair
  products, ALDI 148.19 and Woolworths Metro 8.20 = the two groceries); "Ketchup" on the Collins Restaurants 2.40 line,
  Payee KFC (Collins Foods runs KFC); "Beer and fried chicken" as Food and Soft Drinks; Whisper API (OpenAI) as
  Subscriptions; Pearson VUE exam as Education, not a claim; "Club Entry for two friends" as Gifts ("for <someone>").
- After the owner's answers (2026-11-26), 11 more rows, all linked and Reconciled except the cash washing machine:
  - DiDi lines of 16 May are both rides of the night of 17 May: 18.17 "Taxi from Funny Funny to The Met" (00:35),
    14.83 "Taxi from club to home" (03:01); the two rows were swapped and dated with those times.
  - "Bowling x2 and Escape Room Fun Bundle - group of 6" (10 May, A, Strike 296.14) Amount 96.14: 50 from each of four
    repayments (a friend's 50 in full, and 50 of the 67, 84 and 100). "Thai Dinner for 7" (A, Kinn Imm 126.88 with the
    8.12 credit) Amount 17.76: the rest of those repayments (17, 34 and 50). The 100 was first all on the bowling and
    split at the owner's request.
  - "Clubbing YoYo table" (9 May, A, Entertainment, Everyday) Amount 160, linked to the 160 PAYMENT TO the friend who
    booked it, Reconciled. 65 per person; the extra 30 is the owner's contribution to the table, not owed back.
  - 9 May Funny Funny from the Square receipts in Gmail: 20:55 40.25 (Cass 3+1, sweet potato fries, Milkis) =
    "Drinking at Funny Funny" (A); 22:11 24.15 (Cass 3+1) and 23:33 56.35 (Cass 7+3) = "Beer at Funny Funny". Items in
    Notes, times from the receipts.
  - 8 May "Club entry for 4 Yenda" is the Vegas Group (Fabric Nightclub) 60.99 line, split in halves: "Club Entry for two
    friends" 30.50 (Mine) and "Club Entry" 30.49 (A); "Beer x2" (A) is the 22.36 line. Payee Fabric Nightclub. Owner:
    no uneven shares needed.
  - 7 May Felons Barrel Hall: 79.83 "Drinks for x3 and snacks", 41.19 "Drinks" (both A), receipt items in Notes.
  - "Washing machine" (6 May, 150.00, Cash, Payee Marketplace, paid to the seller in cash): Finance Asset (Appliance)
    and Purchase link.
- Still open: Hotel Beach House 13.24 and Strike 1.02 (10 May),
  Thai Jing Jing 16.16 (17 May): no notes.

## 2026-11-25: past work claims from Xero

Created 12 Finance Transactions (Source Keep, Claim Type Employer, Claim Status Claimed, Claim Amount = Amount, no Paid
From or project): 2 Oct 2024 hotel 221.25, taxi 53.82, lunch 22.90 (Road to AI Sales conference); 6 Sep 2025 Air New
Zealand checked bag 40.00, hotel car parking for a colleague 35.72 (Parking); 7 Sep 2025 DiDi 63.22 and 34.78;
25-30 Nov 2025 DiDi 31.62, lunch 14.43, dinner 23.61, lunch 14.01, DiDi 48.59. Oct 2026 Claim Amounts corrected to
16.05, 20.63 and 24.36. Projects created and linked: Sydney Microsoft AI Tour 2024 Trip (3 rows), New Zealand
Palmerston North and Auckland for NZTA and DI Team Event 2026 Trip (4), New Zealand Palmerston North and Wellington
NZTA NZBAS Trip (5). 15 Oct 2026 dinner Payee changed from "Mexico" to "Brew'd Hawt Chicken" (as in Xero).

## 2026-11-25: notes for 28 Apr to 4 May 2026 (Melbourne Estia Health Trip)

- 29 rows (Source Keep) with `create_transactions.py`, amounts and accounts from the bank lines where the note had none.
  Project Melbourne Estia Health Trip on every 30 Apr to 4 May row and the 29 Apr hotel (Super.com 326.87, A, Everyday),
  except Cirque Du Rave. 27 linked with `split_match.py --batch`; the two Cash rows (Vacuum cleaner 175.00, Vape 60.00 A)
  got their lines from `cash_lines.py`. All 29 Reconciled.
- Vacuum cleaner (28 Apr, Marketplace 189.00 = 175.00 cash + 14.00 Everyday PAYMENT TO the seller): two transactions,
  one Finance Asset (Appliance) with two Purchase links, Total Cost 189.00.
- Guessed (to confirm): 1 May Beer x3 = the three Francis Hotel 14.08 lines and Retro club entry = Francis Hotel 20.12
  (posted 2 May, note said 20); Pinot Noir Carafe = Main Bar 59.00; 30 Apr Asahi Beer x2 = QT Melbourne 30.45; Udon
  Izakaya lines 107.65 dinner, 27.25 Sake (AA), 18.20 Udon; 2 May USB cable = Ampol Apollo Bay 25.00; 3 May Fuel before
  car return = 7-Eleven 11.10; Cirque Du Rave (Events, A) = Everyday FIXR.CO 88.00 (note said Stripe); Twelve Apostles
  Motel Payee Agoda (note said Booking.com, the line is Agoda).
- Added after the owner's answers (2026-11-26): 28 Apr Japanese Dinner 74.00 = the Everyday PAYMENT TO the friend who paid
  the bill (Mine). 29 Apr Bowling 35.90 + Malay Dinner (with two friends, Payee Ya Hoo Kitchen) 114.60 = 150.50; one friend
  paid 100.00 for two of the three portions, split in proportion: 23.85 to Bowling (Amount 12.05), 76.15 to the dinner
  (Amount 38.45), the +100.00 line split between them. 30 Apr "City Express Bus refunded" (Skybus, Public Transport):
  Amount 0, the BTI Pty Ltd Melbourne Airport -83.40 charge and the +33.60 Skybus refund both linked, so 49.80 is not
  refunded yet: Partly Reconciled, difference -49.80, in "Owed to me". 2 May Beer 6 pack (A) = Port Campbell Hotel 29.41;
  "Dinner Confectionary" was paid by someone else (not entered). 3 May 18:46 "Taxi from Museum of Desire to MEL Airport"
  DiDi 39.57 (A); 4 May "Taxi from BNE airport to home" = the 3 May DiDi 35.46 (A). The "Cirque Du Rave Fixr AMEX refund"
  has no bank line: ignored. 1 May 09:35 "Bernie Dieter's Club Kabarett - Melbourne 2026" (Events, A, Payee
  Bernie Dieter) = the AMEX 156.85 line, Reconciled (2026-11-26).

## 2026-11-26: notes for 17 to 23 Apr and 26 May 2026

- 45 rows (Source Keep) with `create_transactions.py`, amounts and accounts from the bank lines where the note had none
  (AMEX unless the note or the line said ANZ Plus Everyday). Project Sydney Microsoft AI Tour 2026 Trip on the 20 Apr hotel
  (Metro Aspire Hotel Sydney, Vio.com 658.66, Wise, A) and the 22 to 23 Apr rows (not the Translink commutes).
  43 linked with `split_match.py --batch`; the two Cash rows (Cannabis Gummies x2 bag 120.00, Entertainment as the owner
  said; Pokies win 35.00, Income, Gambling) get their lines from `cash_lines.py`.
- 18 Apr taxis from the DiDi and Uber receipts in Gmail: DiDi 23.66 (17:33) = "Airbnb to The Star casino", Uber 12.77
  (18:36) = "The Star casino to Brisbane Showgrounds". The DiDi 31.24 (22:47) has no note.
- "Yakiniku Birthday Dinner" (21 Apr, A, Shimo Yakiniku 1,181.16) Amount 341.16 = 1,181.16 - 120 x 3 - 480, the four
  22 Apr PAYMENT FROM lines linked to it.
- 21 Apr Charmy lines: 21.24 x2 = the two beer packs (Mine), 20.22 = "Two wines" (A); Livewire 20.16 = "Heineken x2" (A),
  the 22 Apr Livewire 10.00 = "Heineken" (Mine).
- Guessed (to confirm): Payee "Royal National Agricultural and Industrial Association" for the RNA Queensland beer lines,
  "Sunnybank Hotel" for ALH GROUP 8780 SUNNYBANK.
- Owner's answers (2026-11-26): Ear plugs x2 is Shopping, and one pair is a Finance Asset "Ear plugs" (Other, Purchase
  link 25.50, half the shared 51.00). Payees of the cash rows: "GOAT - Squid (Telegram)" (the gummies seller) and
  "The Star" (pokies win at The Star Casino, as the 29 May Casino Win).
- Lines left open without notes: 17 Apr Translink 1.00, 18 Apr DiDi 31.24, 19 Apr Charmy 21.24, 20 Apr Woolworths Newstead
  113.20 and Translink 1.00, 21 Apr DiDi 11.49 and GloBird Energy 34.43, 22 Apr Opal 20.95.

## 2026-11-26: notes for 11 to 16 Apr 2026

- 50 rows (Source Keep) with `create_transactions.py`, amounts and accounts from the bank lines where the note had none
  (AMEX unless the note or the line said otherwise). No project. All linked with `split_match.py --batch`, all Reconciled.
- "Wines for Partner at Liquor Legends Uptown CBD Hotel Beach House" (11 Apr, AA): Amount 9.30 = the 73.20 Hotel Beach
  House charge - the 24 Jun PAYMENT FROM Partner +63.90, both lines linked. Payee "Liquor Legends Uptown CBD" (owner), also
  on the 15 Aug "Beer tall pack x6 at Liquor Legends" (was "Hotel Beach House").
- 15 Apr Linkt from the Linkt receipts in Gmail: "Pay Outstanding Toll" = 106.36 (invoices 59.56 + 46.80), "Top-up for
  Transfer Error" = 98.50 (toll invoice transfer 98.15). The 20.07 Linkt line has no note.
- Airbnb (owner, Moving & Relocation): "Airbnb at Kelvin Grove" = the 14 Apr AMEX 199.86 (stay 15 to 17 Apr); "Airbnb near
  Sunny Bank" = the 15 Apr AMEX 213.00 (Coopers Plains, 17 to 19 Apr).
- 16 Apr 18:30 "Rent" 1,120.00 (Everyday PAYMENT TO Madison Heights Trust), Notes "Initial 2 weeks rent (2x $560.00)";
  "Flex to Agent for Bond" 2,240.00 (Flex) is Rent too.
- 14 Apr beers by the owner's rule (more than one beer A, else Mine): Charmy 24.27 and 21.24 A, Pineapple Hotel 12.23 and
  Alice Bar 10.18 Mine.
- Owner's corrections: "Breakfast at Selah" (Everyday Cafe East Brisbane 15.70) Payee "SELAH cafe", Mine; Weekday 18.20
  (line 12 Apr) dated 13 Apr, Payee "Weekday Brisbane", Mine; "Ice from Liquorland" Alcohol.
- Confirmed by the owner: the Ultra GC bar lines (12 Apr): 17.68 x2 = "Drink for Partner" (AA), 12.12 = the drink for a
  friend and "1 beer for me", 41.93 = "2 beer for Partner one for me and 1 drink for friend" (A), 24.25 x5 = four "2 beer
  for friend one for me" and one "2 beer for Partner one for me" (A); one "2 beer for friend" note has no line and was not
  created. Glad Kitchen 109.70 and 24.72 = Shinobi dinner and Beer x2 (Payee Shinobi). Bedroom Lounge Bar (13 Apr): 26.14 =
  "Corona and Vodka cider for friend", 13.33 x2 = "1 Corona". Hot chocolate = Everyday Woodroffe Hotel 6.00; Katsu curry =
  Sushi Time 22.00; Japanese lunch at Umami = Shen Gen Pty Ltd 60.96; drinks for Partner as Alcohol.
- Lines left open without notes: 11 Apr DiDi 22.04; 12 Apr DiDi 22.45 and 15.66; 13 Apr Bedroom Lounge Bar 26.14 and
  50.55, Agoda 173.66, PAYMENT FROM a friend +40.50; 15 Apr Linkt 20.07, Prime Video 2.99; the Translink lines.

## 2026-11-26: notes for 12 and 18 Mar and 7 to 11 Apr 2026

- 33 rows (Source Keep) with `create_transactions.py`, amounts and accounts from the bank lines where the note had none,
  dated by the note (several lines are one or two days earlier: the 11 Apr Half Time, Yuen's, Payo and 2Apply lines are
  9 Apr). All linked with `split_match.py --batch` and Reconciled; the Cash row gets its line from `cash_lines.py`.
- Card 9873: "Grocery" Coles 75.00 (12 Mar) and 32.40 (18 Mar) linked to the card lines. "Special Grocery Gift Card 9873"
  (11 Mar, Karta 200, Transfer) not created, as for card 7850: the card's Load line (+200.00, 11 Mar) is paired with the
  AMEX SPECIAL.GIFT charge once the owner uploads that AMEX statement (no -200 line near 11 Mar yet).
- 8 Apr "Airbnb near Sunnybank" 413.00 (AMEX Airbnb line of 7 Apr), Moving & Relocation, the room in Notes. 11 Apr
  "Background check" 29.95, Payee 2Apply (IRE* 2APPLY), Moving & Relocation.
- Owner's answers: "Duty free liquor" = Everyday Lotte Brisbane Airport 99.74, Gifts, no project. 7 Apr Surfers Paradise
  night, all A: "Hotel check in and parking" (Meriton 262.74), "Beer and Food" 66.80 and "Beer" 16.70 (Payee
  "Sandbar Surfers Paradise", was "The Pass - Sandbar"), "Dinner house of brew" 126.47, "Beer" = Bedroom Lounge Bar Pty
  20.22, "Club entrance" = Iris Envy Pty Ltd 69.02 (Entertainment, Payee "The Bedroom"), the three "Cocktail and beer" = Bedroom Lounge Bar
  35.88 x3, "Billiards" = Bedroom Lounge Bar Pty 3.25 (Entertainment, guessed). The 7 Apr rows reordered as the notes.
  "Taxi from airport to Fortitude Valley" (DiDi 34.64, project MVP Summit 2026 Trip). 11 Apr "Cap for Ultra EDM" 60.00,
  Cash, Entertainment, Payee a friend's friend (by name in Dataverse).
- Guessed (to confirm): "Taxi from Fortitude Valley to Home" = DiDi 15.31; "Cass 6 packs Charmy" = Charmy 21.24 (10 Apr).

## 2026-11-26: inbox run (mid-cycle to 25 Nov)

- Imported: AMEX 2026-11-14 to 2026-11-25 (12 new, placeholder updated), Everyday, Flex Saver and Growth Saver Transaction
  Lists 2026-10-31 to 2026-11-25 (4, 10, 9 new; Growth Saver had no placeholder, a new interim statement), Kogan screenshot
  20 to 25 Nov (2 lines: Yuens Market 18 Nov -113.56, Iceworld 20 Nov -65.00). All balance checks passed, no possible
  duplicates. AMEX 24 Nov ATO payment -82,434.30 matched to "Income Tax".
- `reconcile.py --apply`: 10 transfer pairs, 11 matches confirmed. By hand: two transfer pairs (AMEX direct debit 1,000;
  0.01 test transfer), and "Ice Skate" 65.00 (20 Nov) had Paid From AMEX but the charge is on Kogan: Paid From changed to
  Kogan and linked with `split_match.py`.
- Left for the owner (payee differs, not confirmed): Health Insurance / AHM 81.50, YouTube Premium / payment to a person
  6.60, W Support / ANZ Access Advantage 1,000, Rent / trust account 560, Utility / Altogether Group 122.22 (no Paid From
  on the transaction), Commute 0.50 (Translink, two candidates).
- Owner confirmed (2026-11-26) and linked with `split_match.py --batch`, all Reconciled: Health Insurance / AHM, YouTube
  Premium / the payment to a person, W Support / ANZ Access Advantage, Rent / the trust account, Utility / Altogether
  Group (Paid From set to Flex Saver first). Payees written for the 12 linked rows; the 21 Nov EatClub lines (Club Entry
  x2, Beer x2 x3) are Prohibition (owner, confirmed by the EatClub email that day).
- Open: Commute 0.50. The only open Translink line is 23 Nov; the Commute rows are 19 and 26 Nov (Translink posts about
  3 days after travel). Asked the owner which one.
- Translink (owner, 2026-11-26): the 23 Nov line linked to the 19 Nov fare. 22 open Translink lines (12 Apr to 17 Jun
  2026) had no note: one "Public Transport" transaction each (Source Import, Source Row ID `BL-<line id>`, dated as the
  line), linked with `split_match.py --batch`. All 83 "Commute" rows renamed "Public Transport". No open Translink line
  is left; the 26 Nov fare waits for its line (still pending at the bank, not in the interim statement).

## 2026-11-26: recurring payments review (March to June lines)

- Open lines that are recurring payments got a transaction each (`create_transactions.py`, then one `split_match.py --batch`,
  all Reconciled): Rent 560 x5 (4 to 31 May, Everyday, Madison Heights), Broadband 70.95 (20 May, Rush), Prime Video Ad
  Free 2.99 x3 (15 Mar, Apr, Jun, Amazon), Utility Bill 37.58 and 114.98 (Altogether) and 34.43 (21 Apr, GloBird Energy),
  YouTube Premium 8.00 (25 Apr) and 6.60 (25 May), Salary x3 (8 Apr, 14 May, 8 Jun, Delta Insights), Toll Road Top-up
  20.07 x5 (Linkt; two identical rows on 8 May), GST Activity statement 004 6,750 (28 Apr, ATO; the owner named it 004
  like the Aug one), W Support 1,000 x2 (26 May, 6 Jun, Flex to ANZ Access Advantage, Joint Main).
- Paired as transfers by hand: Flex to ANZ Access Advantage -7,112.41 (25 May) with the AMEX direct debit +7,112.41
  (23 May); ANZ NZ Go insurance +2,076.34 / -2,076.34 (27 May).
- Payees fixed on the six flow-created rows of 20 to 25 Nov; three Utilities rows that were A set to Mine.
- Left for the owner: the other Flex to ANZ Access Advantage lines (5,000, 3,000, 5,000) and the AMEX direct debit
  1,462.81 (23 Mar); the AMEX charges paid back by PayID (Megatix, Ardent Leisure, Singapore Air, GloBird 280.16), not
  paired yet at the owner's request; the PayID 602.42 (27 Mar) left alone.

## 2026-11-27: open AMEX, Everyday and Flex lines from the owner's sheet (Apr to Jun 2026)

- 30 transactions from the owner's sheet (`create_transactions.py`): DiDi taxis, groceries, drinks, parking, Opal fare
  (Sydney Microsoft AI Tour 2026 Trip), motel while finding a house (Moving and Relocation), DoorDash order (AA, Gifts),
  Gold Coast BBQ hotel, two vapes (one USD 25.12, MVP Summit 2026 Trip, Gifts, A as in the sheet), BCC parking,
  W Support 5,000 / 3,000 / 5,000 (Flex to ANZ Access Advantage, Joint Main, linked with `split_match.py`). All
  reconciled by `reconcile.py` except W Support (payee differs) and the Ultra Beach hotel. The Hotel for Ultra Beach Gold Coast
  (16 Dec 2025, AMEX, 121.50 less a friend's 40.50 = 81.00, A) waits for its AMEX statement; the 13 Apr repayment is linked.
- Chinese dinner (24 May, Happy Boy): three repayments of 28.75 linked, Amount 115.58 to 29.33.
- Drying hanger with clips x2 (5 May): Paid From Cash to Everyday, linked to the 4 May payment to a person (-5.00).
- Paired by hand (Status Transfer, each other's counterpart), no transaction: Singapore Air -914.68 / PayID +914.68 and
  GloBird -280.16 / PayID +280.16 (AMEX, Partner paid back); Flex -326.87 to Wise and its return +326.87 (13 May).
- Left open: Uber 35.58 (2 Apr, AMEX, no receipt found in email); PAYMENT FROM a friend 17.00 (31 May, "Thai Food bill
  split": no Thai bill around that date has a share of 17).

### 2026-11-27: November payslip

- `DeltaInsights_2026-11` imported (5 lines, paid 25 Nov, gross 18,333.33, PAYG 5,776.00, super 2,200.00, net 12,557.33).
- `payslip_link.py --apply`: the 25 Nov Salary FT moved from the Everyday salary line to the payslip (Amount 12,557.33 to
  gross 18,333.33), Income Tax withheld and Employer super created and matched, Net pay paired with the Everyday salary line.
  "Superannuation paid" left unpaired: its AustralianSuper contribution is not in the export yet.
- `reconcile.py --apply`: nothing new to pair or match.
- File stays in the Drive inbox as `PaySlip.pdf`: the connector cannot rename or move owner-uploaded files; the owner
  renames it `DeltaInsights_2026-11.pdf` and moves it to Processed.

### 2026-11-27: contract invoices Sep 2024 to Sep 2026

- From the Fiscal Planner "Salary" sheet, rows 2 to 24 and 27 to 30 (25 invoice months). `contract_lines.py`: 35 statements
  on Delta Insights (25 `DeltaInsights_Invoice_<yyyy-mm>`, 10 `DeltaInsights_ATO_<date>`), 113 lines; `statement_import.py`
  (rerun once after a connection reset; no duplicates).
- `contract_link.py --apply`: 25 new FTs (18 Salary Sep 2024 to Feb 2026; 6 GST payments before the bank history, Paid From
  Flex Saver; FY2025 Income Tax 77,415.45 on 12 Nov 2025), 11 existing ones reused (7 Salary
  8 Apr to 7 Oct 2026, GST 28 Apr, 7 Aug and 3 Nov 2026, Income Tax 24 Nov 2026), 72 matches, 11 transfer pairs (7 Everyday
  salary lines, 3 Flex GST BPAYs, the AMEX ATO payment). All 36 FTs Reconciled.
- Unmatched by the owner's choice: 18 "Paid to bank" and 6 "GST paid" lines and the FY2025 "Income tax paid" line (before
  the bank history). Owed: `GST - 2026-09` 1,750.00 and `Income Tax - 2026-06` to `2026-09` 33,575.00 (Delta Insights
  balance -35,325.00), with Planned Transactions on 28 Feb 2027 and 24 Nov 2027.
- GST payment dates before Apr 2026 are inferred from the sheet's "GST Account Transfer Out Total" column; the owner
  confirmed the rule (the Dec 2025 to Feb 2026 GST was paid 27 Apr 2026, as the column says: that FT moved from 28 to
  27 Apr). The FY2025 income tax was paid from Flex Saver (owner): Paid From set, Needs Details cleared.


### 2026-11-27: net-only Salary (one-off migration, not a script in the repo)

- 28 Salary FTs set to the net (25 invoice months Sep 2024 to Sep 2026, payslips Sep, Oct, Nov 2026), each matched to
  its gross, GST and tax lines; Reconciled, Actual Amount = Amount. Examples: Sep 2024 19,250.00 -> 11,528.56; Nov 2026
  payslip 18,333.33 -> 12,557.33; Jun to Sep 2026 net of Est. Tax (17,325.00, 18,400.00, 12,000.00, 11,200.00).
  GST rounding 0.50 on the Dec 2024 and May 2026 Salary FTs.
- Deleted (all matches on Delta Insights only): GST Payment FTs for 2024-09 1,750.00, 2024-10 to 12 7,812.00, 2025-01 to
  03 6,250.00, 2025-04 to 06 6,875.00, 2025-07 to 08 5,375.00, 2025-09 to 11 6,625.00, "2026 Jun-Aug" 7,500.00, two "GST
  Activity statement 004" 6,750.00 and 6,437.00; Income Tax FY2025 77,415.45 and FY2026 82,434.30; Income Tax withheld
  1,348.00, 4,602.00, 5,776.00; Employer super 800.00, 1,900.00, 2,200.00.
- 87 Delta Insights lines got a Bank Category; the three payslip super lines and 300 AustralianSuper lines (fees,
  insurance, contributions tax, tax benefits, returns, the 6 Feb 2026 $10 personal contribution) set Ignored.
- Paxus (40 pay advices, imported earlier the same day by another session with the gross rule): 40 Salary FTs set to
  the net pay (for example 3,909.12 -> 2,635.12 on 20 Nov 2023), 40 Income Tax withheld and 40 Employer super FTs
  deleted, the 40 super lines Ignored, 120 lines given a Bank Category.
- Planned Transactions: the two owed ones got Transfer To Delta Insights and lost Category Tax; the Salary series and its
  12 open instances -18,333.33 -> -12,557.33. Delta Insights balance unchanged at -35,325.00.

### Owner answers of 2026-11-28
- "Taxi from Home to Airport" (24 Oct, DiDi 29.35): not part of a trip. It was sending Partner home, so Share Type set
  to All for Partner (AA) and the project China Yunnan Trip removed.
- Correction (owner misread the question): "Taxi from Home to Airport" (24 Oct) put back on China Yunnan Trip, Share
  Type Mine.
- Supermarket Slayer 8979, created from the Bank Rules and matched: Groceries 30 Dec 2025 ALDI 6.72; Woolworths 9 Jan
  14.95, 20 Jan 75.70, 25 Jan 15.00, 13 Feb 6.70, 17 Feb 19.90. The Coles lines (3 Feb 40.53, 7 Feb 12.00, 15 Feb 8.50)
  have no rule and stay Unmatched.

### Inbox run of 2026-11-29
- Mid-cycle exports to 28 Nov (downloaded 29 Nov) updated the four Interim placeholders: AMEX 2026-11-14 to 2026-11-28
  (4 new lines), Everyday (1), Flex Saver (1), Growth Saver (0). Copies saved in `Processed/Mid-cycle` under the new
  names; the owner deletes the inbox originals ("activity.xlsx" is always the AMEX interim export).
- Owner: "Refund for Interlock Device Last Service" (142.50, Income, no matches) deleted. The Flex line "TRANSFER FROM
  AJEN MONITORING SSI REFUND20261126" +142.50 (27 Nov) is linked to the 16 Nov "Interlock Device Data Send" FT, whose
  Amount is now 135.50 (Notes "278.00 - 142.50 refund ..."); Reconciled, difference 0.
- `reconcile.py --apply`: 5 matches (Pitbull Concert Ticket / Ticketek, Groceries / Woolworths Nerang, Snacks Cake /
  Cheesecake Shop, Beer x2 / Criterion Tavern, Toll Road Top-up / Linkt).

### Entry of 2026-12-01
- "Airbnb Choeng Thale Phuket 17 to 22 Dec" (16 Feb 2026, Airbnb, 568.48, Mine, AMEX, Thailand EDC Trip,
  Accommodation), from the Airbnb receipt (HMSD24DXH8): total 1,136.98 less a friend's 568.50. Not linked yet: the
  16 Feb 568.51 line is not imported (owner imports the Feb AMEX statement later) and the 568.47 is charged 2 Dec.
  Link both and the friend's repayment with `split_match.py`; until repaid it shows -568.50 in "Owed to me".
- Thailand EDC Trip Budget Amount 7,541.36 to 8,109.84 (+568.48, the Airbnb FT, paid in Feb so already covered; owner).

### Inbox run of 2026-12-03 (cloud session)

- Imported the Nov statements: Everyday (2 new lines, 19 updated and redated from the Transaction List placeholder),
  Flex Saver (8 new, 12 updated), Growth Saver (5 new, 1 updated), ANZ NZ Go (1 new, Crunchyroll 6.66 NZD). The three
  ANZ placeholders became the final statements. All balance checks passed; a re-run finds nothing new.
- The Growth Saver was emptied into Flex Saver on 28 Nov (four transfers): 4 transfer pairs.
- Confirmed by `reconcile.py`: Public Transport 0.50 (26 Nov), Rent 560 (29 Nov), Health Insurance 81.50 (30 Nov).
  By hand (`split_match.py`): Crunchyroll (NZD line) and W Support 1,000 (30 Nov, "ANZ ACCESS ADVANTAGE", as the 9 weeks
  before). Left for the owner: Lottery 6.30 vs TATTS ONLINE.
- FTs with instruction Notes: Air baggage fee 52.39 and Fuel 63.62 (MVP Summit 2026 Trip); no bank line, left as they are.
- The four files were copied to Processed under their new names (the NZ one dated by its period end, 30 Nov); the owner
  deletes the inbox originals. Lottery 6.30 linked to TATTS ONLINE (owner, same day). No other open FT from 31 Oct to
  30 Nov on Everyday, Flex Saver, Growth Saver, NZ Go or with no Paid From; open lines left there: the two 30 Nov
  interest credits (Bank Rule, waiting for the owner).
- Interest credits of 30 Nov (Flex Saver 19.26, Growth Saver 7.12) created as "Credit Interest" (Income, Interest,
  Payee ANZ) and linked; from now on interest FTs are always created on import (owner).


### Inbox run of 2026-12-08 (Windows session)

- Imported the Flex Saver Transaction List of 1 to 7 Dec 2026: 11 lines, 8 new, 3 existing; it updated the placeholder
  "1 to 5 Dec" (now "ANZ Plus Flex Saver 2026-12-01 to 2026-12-07 - Flex Saver x5149 Transaction List"). Balance check
  passed (92,804.89 to 88,855.92). The file was moved on `G:` to `Processed\Mid-cycle` under that name (the Drive
  connector cannot move it: `canMoveItemWithinDrive` false).
- Duolingo gift card (22 Oct): the third friend's +28.54 (7 Dec, "PAYMENT FROM", Flex) linked with `split_match.py`;
  the FT is Reconciled, difference 0 (outstanding item 11 closed). Notes now say "received on Flex 7 Dec 2026".
- W Support 1,000 (7 Dec) linked by hand to "PAYMENT TO ANZ Access Advantage #556780", as every week since August
  (`reconcile.py` leaves it for the owner: payee differs).
- Confirmed by `reconcile.py`: Health Insurance 81.50 (7 Dec, AHM) and Rent 560 (6 Dec FT, 7 Dec line).
- Open on Flex: five "PAYMENT TO" own-name transfers (1 Dec -1,000; 7 Dec -250, -550, -100, -320), waiting for the
  other accounts' statements (Everyday, Wise). FTs with `CC:` Notes (Beer x2 at Red Rooster 5 Dec x2, NYE bar entry
  and BKK hotel 7 Dec on Wise) wait for their AMEX / Wise lines.

### November close-out of 2026-12-08 (Windows session)

- Entered "Public Transport" 1.00 (26 Nov, Translink, Kogan, Mine) for the open Kogan "Translink Ticketing Qld Au"
  line; it was matched by the reconcile at the end of the parallel inbox run.
- The 25 Nov Delta Insights "Superannuation paid" -2,200 line was paired as a Transfer with the AustralianSuper
  "Contribution - Employer" +2,200 of 2 Dec, after that run imported the super export to 2 Dec.
- November is closed: no open Finance Transactions and no Unmatched or Partly Matched bank lines dated November.

### Inbox run of 2026-12-08, second file (Windows session)

- AustralianSuper current-year export (to 2 Dec): 46 lines, 4 new (27 Nov fees -4.00 and -2.12, 30 Nov contributions
  tax +24.85, 2 Dec employer contribution +2,200.00); the placeholder is now "AustralianSuper 2026-07-01 to 2026-12-02",
  opening 21,686.63, closing 25,379.51 (= 23,160.78 + the new lines; not yet checked against the app). Parsed with
  `--opening 21686.63` (without it `super_lines.py` starts the current file at 0). The fees and tax set Ignored by hand.
- `payslip_link.py --apply`: the Nov payslip's "Superannuation paid" -2,200 paired with the 2 Dec contribution.
- `reconcile.py --apply` also confirmed Public Transport 1.00 (Kogan, 26 Nov, Translink).
- The CSV moved on `G:` to `Processed` under its download name.

### Bank Rule lines, 2026-12-08 (owner)

- No FTs from the Bank Rules for lines before April 2026 (owner); outstanding item 3 updated.
- 1 Apr Wise "Booking.com" -124.23 (USD 85.46): FT "Hotel Utah Green River", Payee Budget Inn (the hotel, not the
  platform; owner), Accommodation, Mine, MVP Summit 2026 Trip, linked and Reconciled.
- 2 Dec AMEX "AIRBNB * HMSD24DXH8" -568.47 linked to "Airbnb Choeng Thale Phuket 17 to 22 Dec" (Amount stays my half,
  568.48). Set back to Partly Reconciled by hand (difference 0.01 until the 16 Feb charge and the friend's 568.50 are
  linked); Notes say what is still to come. Outstanding item 19.
- 2 Apr AMEX Uber -35.58: no receipt in Gmail (every other ride has one); left open for the owner to ask Uber
  (outstanding item 20).

## 2026-12-09: AMEX statements Oct 2025 to Mar 2026

- Five AMEX `.xlsx` statements from the inbox (`activity*.xlsx`): AMEX 2025-11-13 (12 lines), 2025-12-13 (162),
  2026-01-13 (242), 2026-02-13 (224), 2026-03-13 (220). Balances chain from 0 to -3,011.54, the opening of AMEX 2026-04-13.
  860 new lines, no existing or possible duplicates. Copied to `Processed` under their new names (cloud session).
- Not reconciled (owner): no FTs exist for that period.

## 2026-12-09: Flex Saver Transaction List 1 to 9 Dec, Airbnb Phuket settled (cloud session)

- "ANZ Plus Flex Saver 2026-12-01 to 2026-12-09 - Flex Saver x5149 Transaction List" (from `2026-12-10 - Flex Saver
  x5149 Transaction List.pdf`): 15 lines, 4 new, 11 existing; it updated the 1 to 7 Dec placeholder. Moved on `G:` to
  `Processed\Mid-cycle` under that name.
- "Airbnb Choeng Thale Phuket 17 to 22 Dec" (owner): my share about 44%, the rest paid by two friends (8 Dec Flex Saver
  "PAYMENT FROM" 386.57 and 250.14). Amount 568.48 -> 500.27 (1,136.98 - 636.71), linked the 16 Feb AMEX 568.51 charge
  and both repayments with `split_match.py`; difference 0, Reconciled. Outstanding item 19 and decisions item 16 closed.
- Left open: the Flex "PAYMENT TO" own-name lines of 1, 7, 8 and 9 Dec (top-ups; their Wise or other side is not
  imported yet). `reconcile.py --apply` not run here: other sessions were importing at the same time and its dry run
  would also have written 335 transfer pairs from their old statements.


## 2026-12-10: queried Uber charge

- AMEX 2 Apr 2026 "UBER TRIP HELP.UBER.COM" -35.58: the owner does not recognise it and wants it in "Owed to me" until
  sorted out. Created "Uber trip (queried)" (2 Apr, Amount 0, Payee Uber, Taxi, Mine, AMEX) and linked it to the line with
  `split_match.py` (Manual, Confirmed): Partly Reconciled, difference -35.58, like the 26 Jun ticket sale row. Outstanding item 21.

## 2026-12-11: expected Agoda refund, Bali hotel

- Wise 8 Dec 2026 Agoda -683.94 (Rp 8,237,079, booking 2074739172 Swarga Suites Bali Berawa, 5 nights). Check-out moved
  from 17 to 16 Dec; Agoda to refund one night (about Rp 1,647,416). FT "Hotel Booking Bali" Amount 683.94 -> 547.15
  (4/5), Reconciliation Status Partly Reconciled, difference -136.79, so it shows in "Owed to me" (owner). The charge
  line stays matched in full. Notes record the booking. Outstanding item 23 (AUD Cash item renumbered 22: 21 was used twice).
- 12 Dec 2026 money changer in Canggu (receipt 2312): AUD 150 at 11,425 = IDR 1,713,750, IDR 1,714,000 received (IDR 250
  more). Transfer FT "Exchange AUD 150 to IDR Cash" (Cash -> IDR Cash, 150.00, Original IDR 1,714,000, project Thailand
  EDC Trip as the Bali hotel); cash_lines generated Cash -150.00 and IDR Cash +150.00 (statement "IDR Cash - Thailand EDC
  Trip"), both Status Transfer. IDR Cash Last Rate 11426.666667 from 12 Dec.
- 12 Dec 2026 Bali, Wise IDR spends at 12043.569611 (owner): "Taxi from Airport to Hotel" (Gojek) changed to IDR 157,500 =
  13.08 (was IDR 145,000 = 12.04); "Lunch Airport" (High Tide Bar, IDR 717,009 = 59.53) was already at that rate; new
  "Beer x3" (IDR 86,000 = 7.14, Alcohol) and "Vape" (IDR 280,000 = 23.25, Smoking), M Mart CG54, A, Wise, Thailand EDC Trip.
- 12 Dec 2026 (owner): those four Wise spends (Lunch Airport, Taxi from Airport to Hotel, Beer x3, Vape; IDR 1,240,509 in
  all) were paid from the Wise IDR balance holding the one-night Agoda refund, so they are Paid From the new Bank Account
  "Wise IDR" (`WiseIDR`, IDR added to `WISE_CCY`) and keep their AUD at 12043.569611. "Hotel Booking Bali" Notes say the
  refund line goes to Wise IDR.

## 2026-12-13: Wise app statements 1 to 13 Dec, Agoda refund

- First import from the Wise app's per-balance .xlsx statements (new `scripts/wise_app_lines.py`). 13 files (only AUD
  and IDR had rows) found in a trashed "Inbox" folder in Drive (the live Inbox was empty); copied to
  `Processed/Mid-cycle` as `Wise <CCY> 2026-12-01 to 2026-12-13.xlsx`.
- Wise 2026: 7 new lines (Bali card spends 12 and 13 Dec, money added +1,000 on 13 Dec); the 10 Dec screenshot lines
  (+500, Love Bali -25.58) posted and got their IDs, fee and IDR amount. Wise IDR 2026 created with 6 lines.
- "Hotel Booking Bali": Agoda refunded Rp 1,645,871 (not the expected 1,647,416) = 136.66 at 12043.569611; refund line
  linked, Amount 547.15 -> 547.28, Reconciled. Outstanding item 23 closed.
- Linked on Wise IDR: Lunch Airport (reconcile.py), Taxi from Airport to Hotel (Gopay line), Beer x3 and Vape (M Mart
  CG54 lines) with split_match.py; all Reconciled.
- Left open, no FT yet: Bacaro Pizza Rp 414,000 (IDR -405,362 + AUD -0.73), Mm-Cg82 Rp 21,000, Tikibus Rp 255,000,
  Atlas Superclub Rp 150,000, Atlas Beach Fest Rp 404,800 (12 Dec), Mm-Cg107 Rp 99,000 (13 Dec); the +500 (10 Dec) and
  +1,000 (13 Dec) money added wait for their ANZ lines.

## 2026-12-13: Bali FTs of 12 Dec, Wise full-history check

- Six FTs from the owner's notes, Thailand EDC Trip, all Reconciled: Dinner Pizza (Bacaro Pizza, Rp 414,000 = 34.39:
  IDR 405,362 from Wise IDR at 12043.569611 + AUD 0.73 from Wise, Paid From Wise IDR, both lines linked), Sports Drink
  1.76 and Water and Drinks 8.27 (Mini Mart), Alcoholic Drinks x2 21.31 (Tikibus), Club Entry 12.53 (Mine) and Beer x6
  Bucket 33.83 (Atlas Super Club). A, except Club Entry. Wise times are Sydney time: all were on 12 Dec in Bali.
- The app statements from 2021 were compared with every Dataverse Wise line ("Full-history check" in
  statement-import.md): no line missing or with another amount.
- Owner chose the app's dates: 315 Wise lines redated (311 by one day, 4 by two or three: money added on arrival, a
  USD card payment and refund on settlement), duplicate keys updated; no line changed year or statement.

## 2026-12-13: pending Flex and AMEX lines from the apps, Entrance Fees

- Owner asked for pending lines so the balances tally with the apps (imported with `statement_import.py`, kind
  Screenshot, interim, `"pending": true`; each became the interim placeholder of its account, closing = the app balance):
  - Flex "... 2026-12-01 to 2026-12-13 - Flex Saver x5149 Screenshot" (closing 85,802.63): PAYMENT TO own name -1,000.00
    on 13 Dec, paired by `reconcile.py` with the Wise "Money added" +1,000 (TRANSFER-2554430623).
  - AMEX "AMEX 2026-11-14 to 2026-12-13" (closing -86,097.95, the app's total balance): 6 lines of 10 to 12 Dec.
    Dinner Date 148.00 linked to AGNES -348.00 and credit +200.00 (split_match). Taxi from Home to Airport matched
    DIDIMOBILITY -28.68. Left for the owner: Beer x2 (Aloria) / DESTINATION BRISBANE -25.98 and Beer (Felons) / FISH &
    CHIPS CORINDA -17.20 (payee differs).
  - The owner then uploaded the AMEX current-cycle export (`AMEX 2026-11-14 to 2026-12-13.xlsx`, Processed/Mid-cycle):
    18 new lines, the 6 pending ones posted, total -86,097.95 tallies. The 157.37 gap was 7 FTs of 5 Dec entered without
    an account (EatClub-paid Last Man Standing and Fandango's, OBGA = Suncorp Stadium): set Paid From AMEX and linked.
    DIDIMOBILITY +0.03 credit linked to Taxi from Home to Airport (11 Dec), its Amount 28.68 -> 28.65 (owner).
    Beer x2 (Aloria) / DESTINATION BRISBANE and Beer (Felons) / FISH & CHIPS CORINDA linked by `reconcile.py` under the
    new exact-amount rule (owner). The Inbox original `activity (3).xlsx` is left for the owner to delete (PC offline).
- FT Entrance Fees x2 (Uluwatu Temple, IDR 120,000 from IDR Cash at 11426.666667 = 10.50, A, Thailand EDC Trip,
  Activities/Attractions). IDR Cash = IDR 1,595,000, as counted by the owner.
- More 13 Dec FTs (A, Thailand EDC Trip): Alcoholic Drinks x4 at Malini Uluwatu 47.78 (Wise), Lunch Balinese at Jendela
  Bali The Panoramic Resto 28.82 (Wise), Car Rental to Uluwatu at Widi Bali Hire Driver IDR 640,000 = 56.01 (IDR Cash,
  Transport). IDR Cash = IDR 955,000 as the owner expected.
- 13 Dec evening (A, Thailand EDC Trip unless noted): Beer x2 at Kutabex Bar & Resto 10.03, Clothes at Uniqlo 33.26
  (Mine, Clothing, "Pants for beach and JJK t-shirt"), Soft drinks at Mini Mart 2.67, Taxi from Kuta Beach to Hotel at
  Gojek 8.98 (Taxi), Soft drinks at Alfamart 2.19 (all Wise), Surfboard Hire at Kuta Beach IDR 140,000 = 12.25 (IDR
  Cash, "IDR140" read as 140k). Owner: no exchange rate details in Notes; removed from the 12 and 13 Dec FTs (Wise IDR
  spends, the AUD 150 exchange, Entrance Fees, Car Rental). Wise 1,276.22, IDR Cash IDR 815,000.
- "Paid from the Wise IDR balance (...)" removed from the notes of 4 FTs of 12 Dec (Lunch Airport, Taxi from Airport to
  Hotel, Beer x3, Vape). The 12 Dec cash exchange moved to Conversion lines (CONV-2026-12-12-Cash-IDRCash-150).
  Cash 1,121.30, IDR Cash IDR 815,000 after the change (unchanged).
- 13 and 14 Dec (A, Thailand EDC Trip, Wise): Dinner Nice Restaurant at Mia 67.89 (13 Dec), Drinks Hidden Bar at The
  Mailroom 41.51 (Alcohol), Beer Pack x6 at Mini Mart 22.23 (Alcohol), Hotel Chiang Mai at B2 Suthep Night Market
  Premier Resort 415.56 (Accommodation; the Agoda pay-later charge of 14 Dec, ~A$413 expected, taken off the Wise
  top-up list). No Wise lines for them yet, so nothing matched. Wise 729.04.
- 14 Dec (A, Thailand EDC Trip, Wise): Lunch Berawa's Kitchen Food Court at Santarasa 18.34, Massage Body x2 at
  Angelina Spa Canggu 31.00 (Activities/Attractions: owner's choice, now a category rule). Wise 679.70.
- AMEX statement 14 Nov to 13 Dec 2026 (`activity (4).xlsx`, the final statement: Statement Balance 86,097.95) updated
  the placeholder "AMEX 2026-11-14 to 2026-12-13" into "AMEX 2026-12-13" (opening -2,219.35, closing -86,097.95). All
  79 lines were already imported and reconciled from the interim (75 Matched, 4 Transfer); nothing new to link.
  AMEX -86,097.95; Flex 84,721.13, A$1,376.82 short of the 23 Dec direct debit.
- 14 Dec FINNS Beach Club (A, Thailand EDC Trip, Wise): Beer Bucket x5 36.53, Water 7.62, Beer x2 Happy Hour 9.66 and
  9.65, Beer x2 Happy Hour and Water 17.27 (Alcohol), Water 7.63. Wise 591.34.
- 14 Dec (A, Thailand EDC Trip): Dinner Pizza at Irma by Bacaro 43.37, Vape at Frestive Supermarket Canggu 16.86
  (Smoking), Beer Pack x6 at Mini Mart 20.52 (all Wise; Wise 510.59); Locker Hire at FINNS Beach Club IDR 100,000 = 8.75
  (IDR Cash, Entertainment: owner's choice, now a category rule).
- 15 Dec Bali (A, Thailand EDC Trip unless noted): James Bond Island by Big Boat x2 at Amazing Canoeing 257.07
  (Activities/Attractions), Taxi from Hotel to Kedungu Beach 10.30, Taxi from Kedungu Beach to Tanah Lot 2.95 and Taxi
  from Tanah Lot to Hotel 8.79 (Gojek, Taxi), Soft Drinks at Duta Mart 1.61 (all Wise; Wise 229.87). IDR Cash at
  11426.666667: Toilet at Kedungu Beach IDR 2,000 = 0.18 (AA, Travel; the note named no account, taken as cash), Surfboard
  Hire at Kedungu Surf Shack IDR 100,000 = 8.75 (Mine), Soft drinks and snacks at Cold Coconut IDR 100,000 = 8.75, Taxi
  Gate at Kedungu Beach IDR 10,000 = 0.88 (Parking, like a park use fee), Entry Fees x2 at Tanah Lot Temple IDR 150,000 =
  13.13 ("Every Fees"). "Domain at Tanah Lot 50K Cash" was a Donation (owner): Donation at Tanah Lot Temple IDR 50,000 = 4.38 (A,
  Activities/Attractions with the entry fees). Toilet on IDR Cash confirmed. IDR Cash IDR 303,000.
- 15 Dec dinner (Thailand EDC Trip, Wise, Payee GoFood, Food and Soft Drinks): Dinner Pork Ribs 20.58 (AA), Dinner Nasi
  Babi Guling Pisah 4.60 (Mine). Wise 204.69.
- 15 Dec Wise interest: the app showed December returns +0.19; the owner asked for 0.18 dated 15 Dec rather than raising
  the 1 Dec line. Line "Wise Interest December" 0.18 (Screenshot, Wise 2026, line 4) and Income FT linked with
  `split_match.py`. Wise 204.87.
- 16 Dec Bali (Thailand EDC Trip, Wise unless noted): Massage at Angelina Spa Canggu 21.83 (AA, Activities/Attractions),
  Taxi Bike to and from Batu Bolong Beach at Gojek 0.98 and 0.73 (Mine, Taxi), Surfboard Rental at Batu Bolong Beach
  IDR 100,000 = 8.75 (Mine, IDR Cash, Activities/Attractions), Cold drinks at Shiva Mart 2.17 (Mine), Taxi from Hotel to
  Airport at Gojek 11.57 (A, Taxi). Wise 167.59, IDR Cash IDR 203,000.
- 16 Dec Thailand (A, Thailand EDC Trip, Wise): Taxi from Airport to Hotel 9.62 (Taxi, no Payee in the note), Dinner and
  Drinks at Mala Cup 51.61 (Food and Soft Drinks), Convenience Store Stuff at 7-Eleven 10.28 (Smoking, Notes "Cigarette,
  Lighter, Soft Drinks, Breakfast"; mixed basket, category chosen by Claude, owner asked). No Wise lines yet. Wise 96.08.
- 17 Dec Wise interest: December returns 0.30 to date (0.19 entered); the owner asked for the missing 0.11 dated
  16 Dec. Line "Wise Interest December" 0.11 (Screenshot, Wise 2026, line 5) and Income FT linked with `split_match.py`.
  Wise 96.19, equal to the app balance.
- 17 Dec THB cash (owner): THB 3,000 from an SCB ATM in Phuket on the Wise card, Wise charge AUD 150.18 (receipt: ATM fee
  THB 250). New account THB Cash (`THBCash`, Last Rate 21.640338). Transfer "Cash Withdrawal THB 3,000 to THB Cash"
  138.63 and Expense "ATM Fee" 11.55 (Fees and Charges, Payee SCB), both Paid From Wise, to be linked to the Wise line.
  THB Cash spends, share A: Waterproof Phone Pouch x2 THB 100 = 4.62 (Shopping, no Payee), Luggage x2 Storage by the
  Van Driver THB 200 = 9.24 (Travel, Payee Van Driver). Project Thailand EDC Trip. THB Cash 2,700; Wise -53.99 by the
  records (96.19 before), so the owner was asked for the app balance and a top-up.
- 17 Dec Wise top-up (owner): A$1,000 from Flex to Wise before the ATM withdrawal. No FT; a pending Screenshot line
  "Money added" +1,000 on Wise 2026 (17 Dec), which the next Wise export posts. Wise 946.01, Flex 83,721.13 (Flex line
  not imported; the unmatched Wise line is taken off Flex), 2,376.82 short of the 86,097.95 AMEX debit on 23 Dec.
- 17 Dec tip (owner): Tip for Canoe Paddler, THB 200 cash = 9.24 (Travel, Payee Canoe Paddler, Shared A: first Mine as no flag was
  given, changed at the owner's ask), THB Cash, James Bond Island tour. THB Cash 2,500.
- 17 Dec batch (owner, Thailand EDC Trip): THB Cash, share A: Canoe Photo with Frame THB 200 = 9.24 (Activities/Attractions,
  Payee Canoe Photographer), Weed Gummies THB 360 = 16.64 (Entertainment, Payee Lagoon Weed, as the Apr cannabis gummies).
  Wise: Bra x2 9.48 AA (Gifts, Sexybra Shop; Wise shows "Sexy Bar-Thalang"), Earrings 13.34 AA (Gifts, Koohoo Shop),
  Sunglasses x2 42.59 A (Shopping, MM Sunglasses), Dinner Thai 55.62 A (Food and Soft Drinks, Charm Restaurant), THB
  originals from the connector. "Water and Snacks at 7-Eleven" was typed 10.28 (the 16 Dec
  "Convenience Store Stuff" charge); the owner said it was a second purchase of 9.23 (THB 201, 18 Dec Thailand time):
  entered 9.23 A, Food and Soft Drinks, linked to the pending 7-ELEVEN line. Wise sync:
  5 connector lines (one pending 7-Eleven 9.23), 5 Wise FTs matched, both cash FTs
  matched by cash lines. Wise 815.75 by the records vs 815.79 available (4 cents interest); THB Cash 1,940.
  Interest: the owner read December returns 0.34 in the app (0.30 entered), so a fourth "Wise Interest December" line
  and FT 0.04 dated 18 Dec, linked; Wise 815.79, equal to the available balance.
- 18 Dec batch (owner, Thailand EDC Trip, Wise, share A): Breakfast and Cigarette 10.42 (Food and Soft Drinks, the meal
  rule first; 7-Eleven, THB 228), Fruits 7.53 (Food and Soft Drinks, Villa Market, THB 165), Handheld Fan 22.36
  (Shopping, South Bay Beach Shop, THB 490). 3 pending connector lines, all linked (the 7-Eleven line needed
  `--include-possible`: it was taken for the pending 9.23 7-Eleven line). Wise 775.48, equal to the available balance.
- 18 and 19 Dec batch (owner, Thailand EDC Trip, A unless noted; 21 FTs): Wise: Beer 2.55 and 2.50 (Mine, Tops Daily;
  Wise shows "Cfm 5378-Porto De Phuket"), Massage Foot 18.77 (AA, Shana Massage and Spa), Taxi from Airbnb to EDC Day 1
  27.98 (Grab, one FT split-matched to the 27.25 and 0.73 lines), Supper and Cold Drinks 10.76 (7-Eleven), 19 Dec
  Breakfast and Cigarette 12.01 (7-Eleven). TAGTHAi: Lunch THB 200 (Pad Thai House), Dessert THB 100 (Banana Pancake and
  Croffle). THB Cash: Cold Drinks THB 209 (OV Cafe). New account EDC 2026 Wristband with two top-ups (140.63; the owner
  corrected the second to 140.60, as on Wise; first entered as Transfer FTs, then at the owner's request replaced by
  paired transfer lines, FTs deactivated) and eight spends (THB 3,804, Payee EDC Thailand). Altogether 23 Dec
  Planned Transaction was already 138.49 (no change). Wise sync: 9 connector lines.
- 19 Dec split bills (owner, split app group of three): Taxi from Airbnb to EDC Day 1 Amount 27.98 -> 13.99 (two friends
  25% each, 7.00 and 6.99; Notes "27.98 - ..."), Beer x5 Bucket (18 Dec, EDC, THB 800) Amount 37.50 -> 0, Mine (one
  friend pays it all); both Partly Reconciled, in "Owed to me". New: Soft Drinks 9.83 (19 Dec, Tops Daily, Wise, A,
  THB 216; connector line linked) and Lunch Thai THB 1,012 = 46.05 (Charm Restaurant, A, no Paid From: a friend paid the
  THB 2,024 bill, settled by Wise transfer at the end of the trip; Wise card rate 3,090 / 140.60). Wise 409.85 = available.
- 19 Dec evening (owner, Thailand EDC Trip): AUD 100 cash exchanged for THB 2,185 at Value Plus (`cash_exchange.py`, THB
  Cash Last Rate 21.85). FTs: Massage x2 37.52 (A, Wise, Shana Massage and Spa), Hair Colour Extension THB 1,000 = 45.77
  (AA, THB Cash, Personal Care), Cosmetics 9.05 (AA, Wise, Boots, Gifts by the "cosmetics bought for someone" rule),
  Beer 10.32 (A, Wise, 7-Eleven), Dinner Street Noodle THB 70 = 3.55 (Mine, TAGTHAi). 3 connector lines linked (the
  7-Eleven line needed `--include-possible`). Wise 352.96 = available.
- EDC wristband check (owner, 20 Dec): the wristband showed THB 1,440 on arrival on 19 Dec against 2,196 in the records.
  The owner confirmed: 18 Dec Dinner THB 64 -> 640 (AUD 3.00 -> 30.00) and a second Water x3 THB 180 (8.44) added.
  EDC 1,440, as on the wristband.
- 19 Dec EDC day 2 (owner, Thailand EDC Trip, A unless noted): wristband top-up THB 2,000 from THB Cash (line pair, AUD
  91.53, no FT); EDC spends Water x2 120, Beer x5 and Water x3 980, Dinner 860 (AA; worked out from the wristband
  balance of 1,480 after it), Water x3 180, EDC 1,300 after. Taxi from Airbnb to EDC Day 2 (Bolt, Wise line "2C2P"
  7.14): my share 3.57, two friends 1.79 and 1.78, Partly Reconciled. Beer x4 THB 640 = 29.12 (a friend paid, no Paid
  From, Wise card rate). Supper 9.37 (7-Eleven, Wise). Wise 336.45 = available.
- 20 Dec batch (owner, Thailand EDC Trip, A): Hotel Phi Phi Island 142.32 (Accommodation, Phi Phi Banyan Villa, AMEX,
  open until the AMEX statement), Lunch GrabFood 11.64 (Food and Soft Drinks, Payee the restaurant Yai Phra Nakhon Boat
  Noodle, Wise line "Grab", THB 256), Soft Drinks and Water 11.19 (7-Eleven, THB 246). 2 pending connector lines
  linked (the 7-Eleven line needed `--include-possible`). Wise 313.62 = available.
- 20 and 21 Dec batch (owner, Thailand EDC Trip, A unless noted; 10 FTs): Wise: Taxi from Airbnb to EDC Day 3 6.69
  (Bolt, line "2C2P"), Beer 3.78 (Mine, Payee Ktouris Zhongtai Seafood from the Wise line), Supper 26.85 (7-Eleven),
  21 Dec Lunch Thai 40.99 (Siam Sunset Restaurant, line "Sunset"), Cold Drinks 3.50 (Tops Daily), Cannabis Edibles Gummy
  Bears x2 pack Hybrid 200mg 34.08 (Entertainment as the 17 Dec gummies; line "Mormualchon-Choeng Thale"). Beer x4 and
  Water x3 THB 820 = 37.31 (a friend paid, to repay through the split app, no Paid From, Wise card rate 3,090 / 140.60).
  EDC: Dinner Spaghetti THB 300 (13.73), Beer THB 180 and 200 (Mine); top-ups from THB Cash THB 160 (7.32) and 200 (9.15)
  as line pairs. EDC ended at THB 0 and was deactivated. 6 connector lines, all linked by `reconcile.py`.
  Wise 197.73 against an available 197.90 (0.17 short: December interest not entered yet); THB Cash THB 556.
- 21 Dec follow-up (owner): December Wise interest is 0.51, so a fifth "Wise Interest December" line and FT 0.17 dated
  21 Dec, linked; Wise 197.90, equal to the available balance. The 21 Dec gummies' Payee is "Cannabis Shop in Boat
  Avenue". Owner tops up Wise on 24 Dec after salary; a reminder that afternoon suggests the amount (upcoming Wise
  charges plus trip spending only, the owner keeps little in Wise).
- 21 Dec evening (owner, Thailand EDC Trip): AUD 200 cash exchanged for THB 4,350 (`cash_exchange.py`, no FT; THB Cash
  Last Rate 21.75). Cash AUD 951.48, THB Cash THB 4,906.
- 21 and 22 Dec batch (owner, Thailand EDC Trip, A; 5 FTs): Wise: Massage 53.84 (Shana Massage and Spa, THB 1,184.50),
  Taxi from Airbnb to Beach Restaurant 16.30 (THB 359, line "2C2P", so Payee Bolt; the owner's note said Grab 17.21, but
  Wise shows that Grab payment, THB 379, as cancelled; the owner confirmed Bolt 16.30), 22 Dec Taxi from Airbnb to Rassada
  Pier 17.66 (Bolt, THB 389, line "2C2P"). THB Cash: Dinner Thai THB 2,000 = 91.95 (Emmy Restaurant & Thai BBQ), Ferry
  Rassada Pier to Phi Phi (Tonsai Pier) THB 1,300 = 59.77 (Public Transport, Payee Chao Koh Group). 3 pending connector lines
  linked (the 16.30 one needed `--include-possible`). Wise 110.10 against an available 110.39 (0.29 short: the
  owner read December interest 0.80 in the app, so a sixth "Wise Interest December" line and FT 0.29 dated 22 Dec,
  linked; Wise 110.39, equal to the available balance); THB Cash THB 1,606.
- 22 Dec second batch (owner, Thailand EDC Trip, A; 3 FTs): THB Cash: Ferry from Phi Phi to Krabi THB 1,100 = 50.57 (Chao
  Koh Travel Centre, Public Transport), Phi Phi Entry Fees x2 THB 40 in total = 1.84 (Payee Phi Phi Islands,
  Activities/Attractions). Wise: Cold Drinks and Cigarette 13.59 (7-Eleven, THB 299, Food and Soft Drinks), its pending
  connector line linked. Wise 96.80 = available; THB Cash THB 466.
- 22 Dec evening (owner, Thailand EDC Trip): AUD 200 cash exchanged for THB 4,310 (`cash_exchange.py`, no FT; THB Cash
  Last Rate 21.55). The three THB Cash spends entered earlier on 22 Dec (THB 1,300, 1,100 and 40) were before this
  exchange, so they keep the 21.75 rate although `fx.py --check` takes the day's last exchange and may list them.
  Cash AUD 751.48, THB Cash THB 4,776.
- 22 Dec third batch (owner, Thailand EDC Trip, A; 5 FTs): THB Cash at 21.55: Curry Puff Chicken THB 20 = 0.93 and Snacks
  Fried Chicken Skin THB 55 = 2.55 (Food and Soft Drinks), Taxi Boat from Pier to Long Beach and back THB 200 = 9.28 each
  (Taxi); no Payee on these four, none given. Wise: Beer 9.49 (7-Eleven, THB 209, Alcohol), its pending connector line
  linked (needed `--include-possible`). Wise 87.31 = available; THB Cash THB 4,301.
- 22 Dec, THB cash recalculated by first in, first out (owner; `fx.py --fifo --apply`): 10 FTs and the THB 2,000 wristband
  top-up on THB Cash, 9 FTs on EDC 2026 Wristband. THB amounts unchanged. AUD before -> after:
  17 Dec Tip for Canoe Paddler THB 200: 9.24 -> 9.25; 17 Dec Cannabis Edibles Gummy Zaza Asia Blueber THB 360: 16.64
  -> 16.63; 19 Dec Hair Colour Extension THB 1,000: 45.77 -> 46.21; 19 Dec Top-up to EDC 2026 Wristband THB 2,000:
  91.53 -> 91.86; 21 Dec Dinner Thai THB 2,000: 91.95 -> 91.84; 22 Dec Ferry from Phi Phi to Krabi THB 1,100: 50.57 ->
  50.58; 22 Dec Phi Phi Entry Fees x2 THB 40: 1.84 -> 1.83; 22 Dec Curry Puff Chicken THB 20: 0.93 -> 0.92; 22 Dec
  Snacks Fried Chicken Skin THB 55: 2.55 -> 2.53; 22 Dec Taxi Boat from Pier to Long Beach THB 200: 9.28 -> 9.20; 22
  Dec Taxi Boat from Long Beach to Pier THB 200: 9.28 -> 9.20; 18 Dec Water THB 60: 2.81 -> 2.82; 18 Dec Water x2 THB
  120: 5.63 -> 5.62; 18 Dec Water x3 THB 180: 8.44 -> 8.43; 19 Dec Water x2 THB 120: 5.49 -> 5.63; 19 Dec Beer x5 and
  Water x3 THB 980: 44.85 -> 45.93; 19 Dec Dinner THB 860: 39.36 -> 39.81; 19 Dec Water x3 THB 180: 8.24 -> 8.27; 19
  Dec Beer x5 and Water x3 (second round) THB 980: 44.85 -> 45.01; 20 Dec Dinner Spaghetti THB 300: 13.73 -> 13.78.
- 22 Dec fourth batch (owner, Thailand EDC Trip, A unless noted; 5 FTs): Wise: Cake Opera 8.00 (AA, Tonsai Seafood Restaurant, THB 176),
  Dinner Pizza 36.06 (Atom Resto Phi Phi, THB 794), Cold Drinks 10.00 (7-Eleven, THB 220), 3 pending connector lines
  linked. THB Cash: Thai Tea Large THB 55 = 2.55 (Mine), T-shirts Phi Phi Island x2 same pattern THB 540 in total = 25.06
  (Shopping); no Payee on these two, none given. Wise 33.25 = available; THB Cash THB 3,706 = AUD 171.97.
  The connector's `visibleOn` is not in payment order (a pending 7-Eleven charge showed a time hours ahead), so
  `--after` would have skipped two new payments: the file held only the new activities, without `--after`.
- 22 Dec, EDC split app group settled (owner): both friends waived what I owed (THB 819 and 467), no money moved. Lunch Thai
  46.05 -> 8.79 (THB 193), 19 Dec Beer x4 29.12 -> 20.28 (THB 435.29), 20 Dec Beer x4 and Water x3 37.31 -> 25.99
  (THB 557.71). The taxis of 18 and 19 Dec (13.99, 3.57) and the 18 Dec Beer x5 Bucket (0.00, see below) keep their amounts; the
  55.06 owed to me on them is the offset. All six set Reconciled by hand; total 72.62 = what I paid.
  Beer x10 Pack THB 1,600 (75.00) and Beer x5 Bucket THB 800 (37.50) on 18 Dec are two purchases (owner), so both stay.
  Then (owner) the friend's THB 800 moved from the bucket to the pack, which was the shared one: pack Amount 75.00 -> 37.50
  (Notes "75.00 - ...", Reconciled by hand), bucket 0.00 -> 37.50 and Share Type back to A. Totals unchanged.
  Nobody else owes or is owed on the trip.
- 22 and 23 Dec batch (owner, Thailand EDC Trip, A; 2 FTs, THB Cash): 22 Dec Lost Coin THB 1 = 0.04 (Other Expense, no Payee),
  23 Dec Tips for Porter at Phi Phi Banyan Villa THB 100 = 4.64 (Travel, Payee Porter). Both Reconciled by their cash
  lines. THB Cash THB 3,605 = AUD 167.29.
- 23 Dec batch (owner, Thailand EDC Trip, A; 4 FTs, Wise): Taxi from Klong Jilad Pier to Krabi Airport 13.58 (Grab, THB 299),
  Lunch Thai 30.17 (Imm Rice and Noodle, THB 664.65), Travel Pass 1.36 (Grab, THB 30, Subscriptions like DiDi Pass), Taxi
  from Chiang Mai Airport to Hotel 6.51 (Bolt, THB 143). Original amounts from the Wise connector; its 4 pending lines
  linked and the 100.00 top-up of 23 Dec typed (Flex line not imported yet). Wise 81.63 against 81.66 available: 0.03 is
  probably interest, not entered until the owner checks the app.
- 23 and 24 Dec batch (owner, Thailand EDC Trip, A; 14 FTs): THB Cash, first in, first out: 23 Dec at Memories of Chiang Mai: Pork
  Stick THB 100 = 4.64, Pork Sticky Rice 50 = 2.33, Nangyi Thote 75 = 3.48, Mont Lin Ma Yar 50 = 2.32, Water x3 45 = 2.08,
  Beer x3 250 = 11.60 (Alcohol), Water x2 30 = 1.40; 24 Dec Beer Jug 300 = 13.92 (Alcohol, Payee "Stall near The Camellia Cafe &
  Music Bar"), Breakfast Boat Noodle 45 = 2.09 (Ayutthaya Boat Noodles). Wise: 23 Dec Taxi from Memories of Chiang Mai to
  Hotel 2.04 (Grab, THB 45), 24 Dec Cold Drinks 9.18 (7-Eleven, THB 202), Taxi from Hotel to Bar 3.05 (THB 67, Payee Grab from the
  Wise line), Taxi from Bar to Hotel 3.41 (Bolt, THB 75), Breakfast and Cold Drinks and Cigarette 9.12 (7-Eleven, THB 201). Their
  5 pending connector lines linked, and the 1,000.00 top-up of 24 Dec typed (Flex line not imported yet). Wise 1,054.83 against
  1,054.88 available: the owner then read December interest 0.85 in the app, so a seventh "Wise Interest December" line and
  FT 0.05 dated 1 Dec (the 1st-of-month rule), linked; Wise 1,054.88, equal to the available balance. THB Cash THB 2,660 = AUD 123.43.
  The 2.04 Grab trip was repriced from THB 45 to 37 (the FT's `CC:` note), but Wise still held THB 45: when the line
  changes, update the FT's Amount and Original Amount and replace the note.
- 24 Dec: the "Wise Interest December" lines and FTs of 0.04 (18 Dec), 0.17 (21 Dec) and 0.29 (22 Dec) moved to 1 Dec (the
  1st-of-month rule); 0.18 (15 Dec) and 0.11 (16 Dec) keep the dates the owner chose. December 0.85, Wise 1,054.88 unchanged.
- 24 Dec THB cash count (owner): THB 2,160 held against 2,660 recorded. The missing THB 500 is the refundable hotel deposit
  in Chiang Mai: FT "Hotel Deposit Chiang Mai" (23 Dec, ordered before the Memories of Chiang Mai rows, B2 Suthep Night Market Premier
  Resort, Accommodation, A, THB Cash, 23.21). First in, first out then moved three 23 Dec rows by a cent: Pork Sticky Rice 2.32,
  Water x3 2.09, Water x2 1.39. THB Cash THB 2,160 = AUD 100.23. The owner will ask at checkout for the bank statement line
  that cancels the deposit: until then do not create it.
- 24 Dec second batch (owner, Thailand EDC Trip, A; 11 FTs): Wise: Lunch Chicken Rice 4.77 (The Baristro, THB 105; the note said
  4.78, Wise charged 4.77), Taxi from Hotel to Jing Jai Market 4.51 (Bolt, THB 99), Taxi from Jing Jai Market to Meat Man 3.23
  (Grab, THB 71), Dinner 119.14 (Meat Man, THB 2,620), Vape RELX Ace Watermelon 22.14 (Relax Studio Galaxy Diamond St, THB
  487.60, Smoking), Taxi from Meat Man to RAI Bistro 2.95 (Grab, THB 65), Alcoholic Drinks 12.87 (7-Eleven, THB 283), Taxi from
  RAI Bistro to Hotel 4.28 (Grab, THB 94); their 8 pending connector lines linked. THB Cash: Alcoholic Drinks THB 449 = 20.83 (RAI Bistro),
  Vape Delivery THB 60 = 2.79 (Smoking, no Payee given), Pickup Cash THB 3 = 0.14 (Income, Other Income, read as coins picked
  up, the opposite of "Lost Coin"). Wise 880.99 = available; THB Cash THB 1,654 = AUD 76.75. The 23 Dec Grab trip was still
  held at THB 45.
- 25 Dec: Wise settled the 23 Dec Grab trip at THB 37 = 1.68 (held at THB 45 = 2.04). The line, its match and the FT "Taxi from
  Memories of Chiang Mai to Hotel" were changed by hand and the `CC:` note replaced. Wise 881.35 = the owner's app balance and the
  connector's available balance; December interest still 0.85; the owner confirmed THB Cash THB 1,654.
- 25 Dec batch (owner, Thailand EDC Trip, A; 4 FTs). The note said 24 Dec, but Wise charged all three card payments on 25 Dec
  (13:00, 13:21 and 15:07 Bangkok time), so all four are dated 25 Dec. Wise: Lunch Chicken Rice 12.94 (Li Kai, THB 285, charged
  as The Baristro), Cold Drinks - Entry Fees 9.55 (The Baristro Asian Style, THB 210), Chiang Rai Tour x2 113.06
  (Click2GoThailand, THB 2,492, charged as 2C2P, Activities/Attractions); their 3 pending connector lines linked. THB Cash:
  Entry Fees THB 160 = 7.42 (The Baristro Asian Style, Entertainment). Wise 745.80 = available; THB Cash THB 1,494 = AUD 69.33.
- 25 Dec second batch (owner, Thailand EDC Trip, A; 4 FTs). Wise: Taxi from Hotel to One Nimman 6.76 (Grab, THB 149); its pending
  connector line linked. THB Cash at NGFM Night Ground Flea Market: BBQ Skewers x2 THB 200 = 9.28, Juice Orange THB 60 = 2.79,
  Beer Chang THB 100 = 4.64 (Alcohol). Wise 739.04 = available; THB Cash THB 1,134 = AUD 52.62.
- 25 Dec evening (owner, Chiang Mai): AUD 100 cash exchanged for THB 2,164 net (received THB 2,165, gave a THB 1 coin;
  `cash_exchange.py`, no FT; THB Cash Last Rate 21.64), a new first in, first out batch.
- 25 Dec third batch (owner, Thailand EDC Trip; 4 FTs, THB Cash): Gummies Sleep Aid THB 99 = 4.59 (100 Baht Shop, Nimman, AA,
  Health like supplements), Socks THB 78 = 3.62 (Moshi Moshi, A, Clothing), a gift THB 429 = 19.91 (Jom sewing studio, Mine,
  Gifts), Snacks Bakery THB 48 = 2.23 (Saint Etiole, A). THB Cash THB 2,644 = AUD 122.27.
- 25 Dec dinner batch (owner, Thailand EDC Trip, A; 2 FTs, THB Cash): Dinner Grilled Prawn THB 500 = 23.19 (Think Park Night
  Market), Beer Jar THB 280 = 12.94 (053 Craft Beer, Alcohol). THB Cash THB 1,864 = AUD 86.14.
- 25 Dec late evening batch (owner, Thailand EDC Trip, A; 5 FTs). THB Cash: Onigiri THB 59 = 2.73, Cold Drinks Honey Lemon
  THB 50 = 2.31 (AA, NGFM Night Ground Flea Market); the onigiri is from Think Park Night Market. Wise: Beer 9.12 and Alcoholic Drinks 9.44 (7-Eleven), Taxi from One Nimman
  to Hotel 5.86 (Bolt, line 2C2P). Wise lines from the connector (dated 26 Dec, Sydney), 3 matched. A pending Grab hold of 5.53
  (THB 122, 22:26 Bangkok, minutes before the Bolt) was imported with no FT: a cancelled ride (owner), release to be checked on 26 Dec. Wise 709.09
  matches the app, THB Cash THB 1,755 = AUD 81.10.
- 26 Dec batch (owner, Thailand EDC Trip, A; 5 FTs). Wise: Private Kanchanaburi Day Tour & Multi-Day Tour from Bangkok 176.12
  (Golden Dragon, charged as GetYourGuide), Taxi from Hotel to Wat Phra That Doi Suthep 12.67 (Bolt, THB 279, line 2C2P); their
  2 pending connector lines linked. THB Cash at Wat Phra That Doi Suthep: Smoothie Mango THB 50, Entry Fees x2 THB 60 (in total),
  Dress THB 350 (AA, Gifts as bought for Partner). THB Cash THB 1,295 = AUD 59.84. December interest 0.90 in the app (owner): the 0.05
  line of 24 Dec, its FT and match raised to 0.10. The cancelled Grab hold of 5.53 (25 Dec) was released by Wise, so its pending
  line was deleted. Tracker Wise 525.88 against 525.83 available: the 0.05 is the interest just added.
- 26 Dec corrections and second batch (owner): Dress moved from Gifts to Shopping, "Entry Fees x2" renamed "Entry x2". New
  (Thailand EDC Trip, A, THB Cash): Taxi from Wat Phra That Doi Suthep to Khao Soi Maesai THB 300 (no Payee given), Coffee
  THB 80 (House no 33). THB Cash THB 915 = AUD 42.28, as counted by the owner.
- 26 Dec: the app's December interest went back from 0.90 to 0.85 (owner), so the 0.10 line, FT and match are 0.05 again.
  Wise 525.83 = available.
- 26 Dec lunch (owner's order slip): Lunch Khao Soi THB 230 (Khao Soi Maesai, THB Cash, A, Thailand EDC Trip; account and share
  assumed, no Wise charge of that amount). THB Cash THB 685.
- 26 Dec: Taxi from Khao Soi Maesai to Super Money Exchange 4.50 (Bolt, Wise, THB 99, A, line 2C2P), linked. Wise 521.33 =
  available.
- 26 Dec: AUD 300 cash exchanged for THB 6,615 at Super Money Exchange (`cash_exchange.py`, no FT; THB Cash Last Rate 22.05), a
  new first in, first out batch after the THB 685 left. THB Cash THB 7,300 = AUD 331.65, AUD Cash 201.30.
- 26 Dec afternoon batch (owner, Thailand EDC Trip; 3 FTs). Wise: Earrings and Necklace 48.59 (Hakan, THB 1,070, AA, Shopping
  as the owner chose for the dress; the 17 Dec Earrings, AA, moved from Gifts to Shopping too), connector line linked. THB Cash (A): Soft Drinks and
  Cooling Pad THB 110 (7-Eleven, Food and Soft Drinks), Entry x2 THB 100 in total (Wat Chedi Luang). Wise 472.74 = available;
  THB Cash THB 7,090 = AUD 321.95.
- 26 Dec late afternoon batch (owner, Thailand EDC Trip; 3 FTs). Wise: Body Oil 5.86 (Herb Basics, THB 129, AA, Gifts like the
  earlier AA cosmetics), Taxi from Wat Phra Singh Woramahawihan to Hotel 4.32 (Grab, THB 95, A); connector lines linked. THB Cash:
  Entry x2 THB 100 (Wat Phra Singh Woramahawihan, A). Wise 462.56 = available; THB Cash THB 6,990 = AUD 317.33.
- 26 Dec: Chiang Mai Night Safari Ticket x2 56.91 (Chiang Mai Night Safari, AMEX, A, Thailand EDC Trip, Activities/Attractions), open
  until the next AMEX import. The owner confirmed THB Cash THB 6,990.
- 26 Dec evening batch (owner, Thailand EDC Trip, A; 6 FTs). Wise: Taxi from Hotel to Chiang Mai Night Safari 9.21 (Grab, THB 203),
  Taxi from Chiang Mai Night Safari to IKA Yakiniku 6.00 (Grab, THB 132), Dinner 64.63 (IKA Yakiniku, THB 1,423), Taxi from IKA Yakiniku
  to Hotel 5.36 (Grab, THB 118: two charges, 4.45 and 0.91, linked with `split_match.py`), Alcoholic Drinks 19.31 (7-Eleven, THB 425).
  THB Cash: Snacks THB 35 = 1.62 (Sweet Buns). Wise 358.05 = available; THB Cash THB 6,955 = AUD 315.71. The owner expects the 4.45
  to settle lower: then update the line, its match and the FT (its `CC:` note).
- 26 Dec review of the AA rows under Gifts (owner): Food Delivery Order (1 Apr, 22.89) moved to Food and Soft Drinks, like
  GrabFood; Bra x2 (17 Dec), Cosmetics (19 Dec) and Body Oil (26 Dec) moved to Shopping. The other 11 stay under Gifts.
- 27 Dec Chiang Rai batch (owner, Thailand EDC Trip; 4 FTs). Wise: Taxi from Hotel to Tour Pickup Point 6.32 (Bolt, THB 139, A),
  connector line 2C2P linked. THB Cash: Coffee x2 THB 100 (Fresh Coffee, A), Bracelet x2 THB 100 (Wat Rong Suea Ten, AA,
  Shopping), Cold Drinks x2 THB 218 (Lalitta Café, A). Wise 351.73 = available; THB Cash THB 6,537 = AUD 296.46. The 26 Dec Grab
  4.45 is still pending at 4.45.
- 27 Dec second batch (owner, Thailand EDC Trip, A; 8 FTs; the owner sent the whole day again, the first four were already in). Wise:
  Taxi from Tour Drop Off to Onsen 5.95 (Grab, THB 131), Onsen Private 116.31 (Chez Nij Ryokan Onsen Chiangmai, THB 2,500 Wise
  transfer from the AUD balance, its line added by hand to the connector lines, Activities/Attractions), Taxi from Onsen to Izakaya
  3.59 (Bolt, THB 79), Dinner 92.80 (Okada Izakaya, THB 2,043), Alcoholic Drinks 10.13 (7-Eleven, THB 223), Taxi from Izakaya to
  Hotel 3.32 (Grab, THB 73); all six linked. THB Cash: Grill Chicken x3 THB 30 (no Payee given), Swimwear x2 THB 550 (Shopping).
  The 28 Dec 500.00 top-up line is Unmatched until the Flex import. Wise 620.76 = available; THB Cash THB 5,957 = AUD 270.16.
- 28 Dec: Wise settled the 26 Dec Grab charge at THB 73 = 3.32 (held at THB 98 = 4.45). The line, its match and the FT "Taxi from IKA
  Yakiniku to Hotel" (now 4.23, THB 93) were changed and the `CC:` note replaced. The first dry run took a new 5.95 Grab trip as
  the posting of a pending 6.00 one, so `statement_compare.py` now never pairs rows with two different Wise IDs.
- 28 Dec: Toilet near White Temple THB 5 (THB Cash, AA, Travel, 27 Dec between Coffee and Bracelet, no Payee given) added. THB Cash
  THB 5,952, as counted by the owner.
- 28 Dec batch (owner, Thailand EDC Trip; 6 FTs). Wise: Taxi from Hotel to Aung Myint Mo Kyay Oh 4.05 (Bolt, THB 89, A, line
  2C2P), Ring 26.82 (Hakan, THB 590, AA, Shopping), Cosmetics 42.04 (Watsons, THB 925, AA, Shopping); their 3 pending connector lines
  linked. THB Cash: Lunch THB 400 = 18.14 (Aung Myint Mo Kyay Oh, A), Pants Thai THB 170 = 7.71 (Mine Match, AA, Shopping), Gummies
  THB 800 = 36.28 (A, Health like the 25 Dec gummies). Wise 547.85 = available; THB Cash THB 4,582 = AUD 207.80.
- 28 Dec evening batch (owner, Thailand EDC Trip, A; 4 FTs). Wise: Taxi from Maya Shopping Centre to Hotel 6.82 (Grab, THB 150), Vape
  RELX DIVA Orange Splash 22.18 (Relax Studio Galaxy Diamond St, THB 487.60, Smoking). Vape Delivery was paid from two accounts, so it
  is two FTs (no Payee given, Smoking): TAGTHAi THB 24.80 = 1.26 (the rest of the wallet) and Wise 1.19 (THB 26.14). Their 3 pending
  connector lines linked. Wise 517.66 = available; TAGTHAi THB 0; THB Cash THB 4,582 unchanged.
- 28 Dec night batch (owner, Thailand EDC Trip, A; 4 FTs). THB Cash at Kadmanee Market: Beer THB 75 = 3.40 (Alcohol), Water THB 20 =
  0.91, Beer and Water THB 85 = 3.85 (Alcohol; the note said "Beer water"). Wise: Alcoholic Drinks 12.36 (7-Eleven, THB 272), its
  pending connector line (dated 29 Dec, Sydney) linked. Wise 505.30 = available; THB Cash THB 4,402 = AUD 199.64.
- 29 Dec corrections to the 28 Dec night batch (owner): Beer and Beer and Water changed from A to Mine; new Alcoholic Drink THB 75 = 3.40
  (Kadmanee Market, THB Cash, AA, Alcohol), timed before the 7-Eleven row. THB Cash THB 4,327 = AUD 196.24, as counted by the owner.
- 29 Dec batch (owner, Thailand EDC Trip, A). Wise: the hotel was already in as "Hotel BKK" (7 Dec, estimated 217.59, Agoda pay
  later), so no second FT: Amount 220.04 (THB 4,839.06), Payee 115 By Rompo Mansion, date moved to the 29 Dec charge, linked to the
  pre-authorised Agoda line. New: Taxi from Hotel to Airport 6.04 (Bolt, THB 133, line 2C2P). The THB 500 deposit of 23 Dec came back:
  "Hotel Deposit Refund" line (+23.21, THB 500, 29 Dec) on THB Cash, linked to "Hotel Deposit Chiang Mai", now 0. Wise 279.22 =
  available; THB Cash THB 4,827 = AUD 219.45.
- 29 Dec second batch (owner, Thailand EDC Trip, A; 6 FTs and 1 Transfer, entered 30 Dec). Wise: Coffee 5.68 (Black Canyon, THB 125), Cold
  Drinks and Snacks 13.59 (7-Eleven, THB 299), Alcoholic Drinks 49.09 (CJ MORE, THB 1,080). The CJ MORE charge was THB 1,130 = 51.36: the
  other THB 50 = 2.27 was the driver's groceries, repaid in cash, so it is a Transfer Wise to THB Cash; the one line is split between
  them. THB Cash: Toilet THB 10 (no Payee given), Tips for Bellboy THB 50. AMEX: Lunch (Brasserie 9, THB 4,931.63) at an estimated 221.76
  (platform THB rate); its `CC:` note says to set the AUD charged and link and deduct the -200 dining credit when the AMEX lines arrive.
  11 pending Wise lines posted. The 30 Dec Grab line (81.17, THB 1,778, pending) got its FT in the next batch. Wise 127.42 against 128.10 available: 0.68
  was December interest (the owner read 1.53 for the month), line and FT added, Wise 128.10 = available. THB Cash THB 4,817 = AUD 218.99, as counted by the owner.
- River Kwai Resotel tab (owner, 30 Dec, Thailand EDC Trip, A), on the new account `RiverKwaiResotel`: 29 Dec Dinner THB 433; 30 Dec
  Mon Dance Ticket x2 THB 400 (Events), River Mat x2 THB 700 (Activities/Attractions), Alcoholic Drinks at Pool Bar THB 310.30. The x2
  amounts are totals for both (owner). Tab THB 1,843.30, AUD estimated until checkout. Wise: Taxi from Kanchanaburi to Bangkok
  Hotel 81.17 (Grab, THB 1,778), its pending line linked.
- River Kwai Resotel tab, 31 Dec (owner): 29 Dec Dinner corrected from THB 433 to 433.35; new 30 Dec Dinner THB 829.25 (A). Tab THB
  2,672.90, not paid yet.
- River Kwai Resotel checkout, 31 Dec (owner): new Ferry to and from Pier THB 300 = 13.71 (A, Public Transport, dated 31 Dec, no date
  given). Bill THB 2,972.90 paid by Wise card, AUD 135.87 (pre-authorised line paired with "Payment from Wise" on the hotel account). The 6 FTs
  revalued to 135.87 in total. Wise lines: top-up 200 from Flex (its Flex line is not imported yet), Grab and 7-Eleven posted.
- 31 Dec Wise gap check (owner): tracker 192.23 against 192.28 available. All 141 payments and top-ups since the 13 Dec app statement
  agree with the connector (Wise ID and AUD), none missing or extra; the holds (355.91) = Agoda 220.04 + hotel 135.87. Interest line raised
  by 0.01 (December 1.54 in the app). The other 0.04 appeared after 30 Dec 11:30 UTC, when both were 128.10, and is not in any
  transaction: left open, not entered. Recheck at the next sync and against the app's Total returns (tracker: 1.59).
- 31 Dec batch (owner, Thailand EDC Trip, A; 3 FTs), THB Cash at Wat Tham Suea: Toilet x2 THB 10 = 0.45 (Travel), Electric Tram x2 THB 80 =
  3.63 (Public Transport), Sarong Hire THB 20 = 0.90 (AA, Activities/Attractions). The Grab FT of 30 Dec was renamed "Taxi from Kanchanaburi to
  Bubble in the Forest Cafe" and got the driver's THB 200 cash tip: 90.24 = 81.17 (Wise) + 9.07 (THB Cash), both lines linked. Lunch at Bubble
  in the Forest Cafe (1302, noted as Wise) was not on Wise: the owner said THB Cash (below).
- 31 Dec second batch (owner, Thailand EDC Trip, A; 2 FTs). Wise: Taxi from Bubble in the Forest Cafe to Hotel 15.58 (Bolt, THB 343, line 2C2P,
  pending). THB Cash: Hotel Deposit Rompo Mansion THB 500 = 22.68 (115 By Rompo Mansion, Accommodation), refundable: when it comes back,
  follow "Refundable cash deposit" in `entering-notes.md`.
- 31 Dec Lunch (owner): Bubble in the Forest Cafe, THB 1,302 from THB Cash (A, Food and Soft Drinks), timed before the taxi to the hotel. THB Cash
  THB 2,705 = AUD 123.21, as counted by the owner.
- New Year's Eve batch (owner, Thailand EDC Trip, A; 2 FTs), Wise, both Alcohol: 31 Dec Alcoholic Drinks 11.38 (7-Eleven, THB 250) and 1 Jan
  Alcoholic Drinks and Pizza 117.00 (BYBLOS 24 - Restaurant & Bar, THB 2,566; Alcohol because the drinks were more than the pizza). Wise
  sync: both lines pending and linked, a 200 top-up added, the 31 Dec Bolt line posted. These three lines started the statement
  "Wise 2027". Tracker 248.28 against 248.32 available, the same open 0.04. The hotel charge of 135.87 is still pre-authorised.
- 1 Jan batch (owner, Thailand EDC Trip, A; 2 FTs), both Food and Soft Drinks: Cold Drinks 9.94 (Wise, 7-Eleven, THB 218), its pending
  connector line linked; Beer and Supper THB 225 = 10.20 (THB Cash, no Payee given). Tracker 238.34 against 238.38 available, the same open
  0.04; the hotel charge is still pre-authorised. THB Cash THB 2,480 = AUD 113.01.

## 2026-12-25: follow-up to the 27 Nov sheet batch

- AMEX 2 Apr Uber 35.58: an Uber voucher the owner sent to a friend for the ride home (owner's chat screenshot). The
  queried FT from 2026-12-10 became "Uber voucher for <friend> ... to Home" (35.58, AA, Taxi), Reconciled.
- Drying hanger with clips x2: Payee set to the person named on the bank line, owner confirmed.
- The 31 May +17.00 "Thai Food bill split": a friend's share of the 10 May Kinn Imm Thai dinner (126.88 less an 8.12 credit;
  owner confirmed). Linked with `split_match.py`; Amount 35.76 to 18.76, Notes extended, still Reconciled.
- 10 May split bills re-split (owner): the Strike bowling and escape room bundle was 6 people (296.14, about 49.36 each:
  Strike's weekend Fun Bundle is $49 per adult), so a friend's 100 is two bowling places, the 67 is 50 bowling + 17 dinner,
  and the 84 (same friend) was a dinner treat for the owner. Bowling 96.14 (was 78.14), renamed "group of 6"; Thai dinner
  at Kinn Imm 0.76 (was 18.76). Matches edited by hand under the lock; both Reconciled, every repayment fully linked.

## 2027-01-01: ANZ Plus statements of December 2026

- Everyday (1 new line), Flex Saver (25 new, 6 updated, 12 found) and Growth Saver (7 new) for 1 to 31 Dec imported as PDF; they
  replaced the Everyday and Flex Interim placeholders. Closing 0.00, 6,061.60 and 107.62; every running balance chains.
- Interest FTs (Payee ANZ): Flex 151.50, Growth Saver 0.01 and bonus 0.49. Linked by hand with the 273.63 Melbourne claim (262.50 +
  11.13) and the Dec Salary 11,231.33 (FT moved from Everyday to Savings, where it was paid).
- `reconcile.py`: 9 transfer pairs and 11 matches (Rent x3, W Support x3, Health Insurance x3, Electricity, YouTube Premium).
  Left open: item 23 in `outstanding.md`.

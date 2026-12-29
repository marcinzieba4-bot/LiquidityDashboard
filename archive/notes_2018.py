"""2018, every second week: dated facts, commentary, outside views and calendar for build_archive.py.

Every entry starts with the date it became public. A page only ever sees entries dated on or before it, and the
build fails if commentary cites a fact ([[id]]) that was published later. {names} are numbers the builder
computes from the data of that date.
"""

FED, NYF, TSY = "https://www.federalreserve.gov/", "https://www.newyorkfed.org/", "https://home.treasury.gov/news/press-releases/"
_st = lambda d: f"{FED}newsevents/pressreleases/monetary{d}a.htm"
_im = lambda d: f"{FED}newsevents/pressreleases/monetary{d}a1.htm"
_mi = lambda d: f"{FED}monetarypolicy/fomcminutes{d}.htm"
_pc = lambda d: f"{FED}mediacenter/files/FOMCpresconf{d}.pdf"
_pr = lambda d: f"{FED}monetarypolicy/fomcprojtabl{d}.htm"

# id: (published, label, link)
FACTS = {
    "add17": ("2017-06-14", "FOMC addendum on balance-sheet normalization", FED + "newsevents/pressreleases/monetary20170614c.htm"),
    "tsy_oct17": ("2017-10-30", "Treasury borrowing estimates", TSY + "sm0197"),
    "ref_nov17": ("2017-11-01", "Treasury refunding statement", TSY + "sm0200"),
    "powell_conf": ("2017-11-28", "Powell confirmation hearing", "https://www.govinfo.gov/content/pkg/CHRG-115shrg28661/html/CHRG-115shrg28661.htm"),
    "note_dec17": ("2017-12-13", "Fed implementation note", _im("20171213")),
    "press_dec17": ("2017-12-13", "Yellen press conference", _pc("20171213")),
    "dots_dec17": ("2017-12-13", "FOMC projections", _pr("20171213")),
    "min_dec17": ("2018-01-03", "FOMC minutes, December", _mi("20171213")),
    "crfb": ("2018-01-04", "CRFB on the debt ceiling, with the CBO estimate", "https://www.crfb.org/papers/qa-everything-you-should-know-about-debt-ceiling-jan-2018"),
    "tsy_jan": ("2018-01-29", "Treasury borrowing estimates", TSY + "sm0268"),
    "fomc_jan": ("2018-01-31", "FOMC statement", _st("20180131")),
    "ref_jan": ("2018-01-31", "Treasury refunding statement", TSY + "sm0275"),
    "cbo_jan": ("2018-02-01", "CBO debt-ceiling warning, CBS News", "https://www.cbsnews.com/news/debt-ceiling-deadline-likely-in-early-march-cbo-warns"),
    "bba": ("2018-02-09", "Bipartisan Budget Act of 2018", "https://www.congress.gov/bill/115th-congress/house-bill/1892"),
    "ta179": ("2018-02-20", "Bloomberg on the $179bn auction day", "https://www.thinkadvisor.com/2018/02/20/us-floods-market-with-179-billion-of-debt-in-just-one-day/"),
    "min_jan": ("2018-02-21", "FOMC minutes, January", _mi("20180131")),
    "powell_feb": ("2018-02-27", "Powell testimony", FED + "newsevents/testimony/powell20180226a.htm"),
    "sofr_plan": ("2018-02-28", "New York Fed on SOFR publication", NYF + "markets/opolicy/operating_policy_180228"),
    "invn": ("2018-03-13", "Bloomberg on money markets", "https://www.investmentnews.com/mutual-funds/money-markets-undergo-sea-change/73688"),
    "fomc_mar": ("2018-03-21", "FOMC statement", _st("20180321")),
    "note_mar": ("2018-03-21", "Fed implementation note", _im("20180321")),
    "press_mar": ("2018-03-21", "Powell press conference", _pc("20180321")),
    "dots_mar": ("2018-03-21", "FOMC projections", _pr("20180321")),
    "sofr": ("2018-04-03", "New York Fed starts SOFR", NYF + "markets/opolicy/operating_policy_180403"),
    "min_mar": ("2018-04-11", "FOMC minutes, March", _mi("20180321")),
    "dudley": ("2018-04-18", "Dudley speech", NYF + "newsevents/speeches/2018/dud180418a"),
    "tsy_apr": ("2018-04-30", "Treasury borrowing estimates", TSY + "sm0375"),
    "fomc_may": ("2018-05-02", "FOMC statement", _st("20180502")),
    "ref_may": ("2018-05-02", "Treasury refunding documents", TSY + "sm0378"),
    "logan": ("2018-05-04", "Logan speech", NYF + "newsevents/speeches/2018/log180504"),
    "quarles": ("2018-05-04", "Quarles speech", FED + "newsevents/speech/quarles20180504a.htm"),
    "min_may": ("2018-05-23", "FOMC minutes, May", _mi("20180502")),
    "fomc_jun": ("2018-06-13", "FOMC statement", _st("20180613")),
    "note_jun": ("2018-06-13", "Fed implementation note", _im("20180613")),
    "press_jun": ("2018-06-13", "Powell press conference", _pc("20180613")),
    "dots_jun": ("2018-06-13", "FOMC projections", _pr("20180613")),
    "ecb_jun": ("2018-06-14", "ECB decision", "https://www.ecb.europa.eu/press/pr/date/2018/html/ecb.mp180614.en.html"),
    "min_jun": ("2018-07-05", "FOMC minutes, June", _mi("20180613")),
    "powell_jul": ("2018-07-17", "Powell testimony", FED + "newsevents/testimony/powell20180717a.htm"),
    "tsy_jul": ("2018-07-30", "Treasury borrowing estimates", TSY + "sm445"),
    "fomc_aug": ("2018-08-01", "FOMC statement", _st("20180801")),
    "ref_aug": ("2018-08-01", "Treasury refunding statement", TSY + "sm449"),
    "potter_aug": ("2018-08-03", "Potter speech", NYF + "newsevents/speeches/2018/pot180803"),
    "min_aug": ("2018-08-22", "FOMC minutes, July–August", _mi("20180801")),
    "jh": ("2018-08-24", "Powell at Jackson Hole", FED + "newsevents/speech/powell20180824a.htm"),
    "fomc_sep": ("2018-09-26", "FOMC statement", _st("20180926")),
    "note_sep": ("2018-09-26", "Fed implementation note", _im("20180926")),
    "dots_sep": ("2018-09-26", "FOMC projections", _pr("20180926")),
    "min_sep": ("2018-10-17", "FOMC minutes, September", _mi("20180926")),
    "potter_oct": ("2018-10-26", "Potter speech", NYF + "newsevents/speeches/2018/pot181026"),
    "tsy_oct": ("2018-10-29", "Treasury borrowing estimates", TSY + "sm535"),
    "ref_oct": ("2018-10-31", "Treasury refunding statement", TSY + "sm538"),
    "fomc_nov": ("2018-11-08", "FOMC statement", _st("20181108")),
    "powell_nov": ("2018-11-28", "Powell speech, New York", FED + "newsevents/speech/powell20181128a.htm"),
    "min_nov": ("2018-11-29", "FOMC minutes, November", _mi("20181108")),
    "fomc_dec": ("2018-12-19", "FOMC statement", _st("20181219")),
    "note_dec": ("2018-12-19", "Fed implementation note", _im("20181219")),
    "press_dec": ("2018-12-19", "Powell press conference", _pc("20181219")),
    "dots_dec": ("2018-12-19", "FOMC projections", _pr("20181219")),
}

# (published, quarter-end, Treasury's assumed cash balance in $bn)
CASH_TARGETS = [
    ("2017-10-30", "2017-12-31", 205), ("2017-10-30", "2018-03-31", 300), ("2018-01-29", "2018-03-31", 210), ("2018-01-29", "2018-06-30", 360),
    ("2018-04-30", "2018-06-30", 360), ("2018-04-30", "2018-09-30", 350), ("2018-07-30", "2018-09-30", 350), ("2018-07-30", "2018-12-31", 390),
    ("2018-10-29", "2018-12-31", 410), ("2018-10-29", "2019-03-31", 320)]
# monthly runoff caps in $bn from each date; the whole path was published on 14 June 2017
CAPS = [("2017-06-14", "2017-10-01", 10), ("2017-06-14", "2018-01-01", 20), ("2017-06-14", "2018-04-01", 30), ("2017-06-14", "2018-07-01", 40), ("2017-06-14", "2018-10-01", 50)]
# first-published figures (ALFRED vintages): headline and core PCE inflation, % y/y, and the month they refer to
PCE = [("2017-12-22", ("1.8", "1.5", "November")), ("2018-01-29", ("1.7", "1.5", "December")), ("2018-03-01", ("1.7", "1.5", "January")),
       ("2018-03-29", ("1.8", "1.6", "February")), ("2018-04-30", ("2.0", "1.9", "March")), ("2018-05-31", ("2.0", "1.8", "April")),
       ("2018-06-29", ("2.3", "2.0", "May")), ("2018-07-31", ("2.2", "1.9", "June")), ("2018-08-30", ("2.3", "2.0", "July")),
       ("2018-09-28", ("2.2", "2.0", "August")), ("2018-10-29", ("2.0", "2.0", "September")), ("2018-11-29", ("2.0", "1.8", "October"))]
UNEMPLOYMENT = [("2017-12-08", "4.1"), ("2018-05-04", "3.9"), ("2018-06-01", "3.8"), ("2018-07-06", "4.0"), ("2018-08-03", "3.9"), ("2018-10-05", "3.7")]

# ---------------------------------------------------------------------------------------------------------------
# Commentary blocks: for each slot, the newest version already published on the edition's date is used.
# ---------------------------------------------------------------------------------------------------------------
BLOCKS = {}

BLOCKS["policy_asof"] = [
    ("2018-01-03", "Policy facts are as of this edition: after the 13 December 2017 FOMC and its minutes."),
    ("2018-01-31", "Policy facts are as of this edition: after the 31 January FOMC and Treasury's January refunding."),
    ("2018-02-09", "Policy facts are as of this edition: after the 31 January FOMC and the budget deal of 9 February."),
    ("2018-03-21", "Policy facts are as of this edition: after the 21 March FOMC, the first under Jerome Powell."),
    ("2018-05-02", "Policy facts are as of this edition: after the 2 May FOMC and Treasury's May refunding."),
    ("2018-06-13", "Policy facts are as of this edition: after the 13 June FOMC, which raised rates and trimmed the rate paid on reserves relative to the range."),
    ("2018-08-01", "Policy facts are as of this edition: after the 1 August FOMC and Treasury's August refunding."),
    ("2018-09-26", "Policy facts are as of this edition: after the 26 September FOMC and its rate rise."),
    ("2018-11-08", "Policy facts are as of this edition: after the 8 November FOMC and Treasury's November refunding."),
    ("2018-12-19", "Policy facts are as of this edition: after the 19 December FOMC and its rate rise."),
]

BLOCKS["fed"] = [
    ("2018-01-03", ["Shrinking since October: {assets_qt} lower than on 4 October 2017, with Treasuries down {treasuries_qt}. From January the monthly caps doubled to $12bn of Treasuries plus $8bn of mortgage bonds [[note_dec17]].",
                    "Next: $30bn a month from April, $40bn from July and the full $50bn from October, on a path published last June [[add17]]. Mortgage runoff reaches the balance sheet with a lag of a month or two.",
                    "Direction: a slow scheduled drain · at most $420bn in 2018 and $600bn a year after that"]),
    ("2018-03-21", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. In April the caps step up to $18bn of Treasuries plus $12bn of mortgage bonds a month [[note_mar]].",
                    "Next: $40bn a month from July, $50bn from October [[add17]]. Treasuries roll off in lumps at mid-month and month-end, so the weekly numbers move in steps.",
                    "Direction: the drain steps up by half in April · at most $420bn in 2018"]),
    ("2018-05-04", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. The caps are $18bn of Treasuries plus $12bn of mortgage bonds a month.",
                    "The Fed's own projections have securities falling by about $400bn this year and $460bn in 2019 [[quarles]], a little less than the caps allow, because in some months less matures than the cap.",
                    "Direction: a steady drain · steps up to $40bn a month in July"]),
    ("2018-06-13", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. From July the caps are $24bn of Treasuries plus $16bn of mortgage bonds a month [[note_jun]].",
                    "Next: the last step, to $50bn a month, in October [[add17]]. The New York desk expects mortgage paydowns to run below their cap from the autumn, so actual runoff will be somewhat under the headline [[min_may]].",
                    "Direction: a faster drain each quarter until October · no sign of an early stop"]),
    ("2018-09-26", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. From October the caps are at their final level, $30bn of Treasuries plus $20bn of mortgage bonds a month [[note_sep]].",
                    "Mortgage paydowns are projected below their cap from October [[min_aug]], so real runoff will be somewhat below the $50bn headline. There are no further steps: the pace now holds until the Fed says stop.",
                    "Direction: the full-speed drain, up to $600bn a year · the open question is where it ends"]),
    ("2018-12-19", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. The caps stay at $30bn plus $20bn a month.",
                    "Asked directly on 19 December whether that might change, Powell said the runoff is on automatic pilot and <q>I don't see us changing that</q> [[press_dec]].",
                    "Direction: the full-speed drain continues into 2019 · the end point is undecided"]),
]

BLOCKS["tga"] = [
    ("2018-01-04", ["The swing factor, and the debt limit has hold of it. The limit is binding again and Treasury has used extraordinary measures since 11 December 2017 [[min_dec17]]. Its last plan has $300bn of cash at end-March [[tsy_oct17]].",
                    "That plan needs Congress. If the limit still binds in February and March, cash runs down instead and liquidity rises, until the limit is lifted and the cash is rebuilt in a hurry.",
                    "Direction: drains on Treasury's plan · adds for as long as the debt limit binds"]),
    ("2018-01-29", ["Treasury has cut its end-March cash target from $300bn to $210bn and pencilled in $360bn for end-June [[tsy_jan]]. It expects to be funded only through the end of February under the debt limit [[ref_jan]].",
                    "So the balance should fall from here for two reasons at once: the lower target, and the limit. The Congressional Budget Office now sees the cash gone in the first half of March without action [[cbo_jan]].",
                    "Direction: adds liquidity into March · a sharp drain once the limit is raised"]),
    ("2018-02-09", ["The debt limit is suspended until 1 March 2019 [[bba]], so Treasury can sell the bills it had held back. Its January plan has $210bn at end-March and $360bn at end-June [[tsy_jan]].",
                    "Tax refunds pull the balance down from late February; the April tax date pushes it up. Between the two sits a wall of new bills, which takes cash out of the market first and returns it only when Treasury spends it.",
                    "Direction: roughly neutral to end-March · a drain of about $150bn by end-June"]),
    ("2018-03-20", ["Already far above the $210bn Treasury had planned for end-March [[tsy_jan]]: it sold bills faster than it spent the money. Individual taxes are due on 17 April, the biggest inflow of the year.",
                    "The January plan has $360bn at end-June. New targets come on 30 April.",
                    "Direction: drains hard into late April · gives some back in May"]),
    ("2018-04-19", ["The tax date did its work: the balance is {tga}, up {tga_2w_abs} in two weeks and above Treasury's $360bn assumption for end-June [[tsy_jan]]. Receipts of this kind pay for bill redemptions over the following weeks.",
                    "New borrowing estimates and cash targets are due on 30 April.",
                    "Direction: near its seasonal peak · adds liquidity in May"]),
    ("2018-05-02", ["Treasury's new plan has $360bn at end-June and $350bn at end-September [[tsy_apr]]; March ended at $290bn, not the $210bn first assumed. It keeps at least $150bn, or enough for five days of outflows [[ref_may]].",
                    "More than $100bn of bills were paid down in April and supply is due to ease modestly [[ref_may]]. The next inflow is the 15 June tax date.",
                    "Direction: a small drain into June · flat over the summer"]),
    ("2018-06-16", ["The June tax date is past. Treasury's plan has cash close to today's level for the rest of the summer: $360bn at end-June and $350bn at end-September [[tsy_apr]].",
                    "That removes the main source of two-way swings. New targets come on 30 July.",
                    "Direction: little net effect to end-September · the week-to-week noise stays large"]),
    ("2018-07-02", ["Treasury's plan has $350bn at end-September [[tsy_apr]], against {tga} now, and no tax date falls before 17 September.",
                    "That removes the main source of two-way swings. New targets come on 30 July.",
                    "Direction: little net effect to end-September · the week-to-week noise stays large"]),
    ("2018-08-01", ["June ended at $333bn. The new plan has $350bn at end-September and $390bn at end-December, with net borrowing of $329bn and $440bn in the two quarters [[tsy_jul]].",
                    "Bill supply is due to climb back toward its March level by September, and a new two-month bill starts in October [[ref_aug]]. The next tax inflow is 17 September.",
                    "Direction: a moderate drain into September and again by year-end"]),
    ("2018-09-18", ["The September tax date has passed. Treasury's plan has $350bn at end-September and $390bn at end-December, with $440bn of net borrowing in the fourth quarter [[tsy_jul]].",
                    "After a tax date the cash is usually spent over the following weeks, so expect some relief before the year-end climb. New targets come on 29 October.",
                    "Direction: a short add in October · a drain by December"]),
    ("2018-10-08", ["The balance is {tga}. Treasury's plan has $390bn at end-December, with $440bn of net borrowing this quarter [[tsy_jul]], so the account has to rise from here.",
                    "New targets come on 29 October. The last tax inflow of the year is on 17 December.",
                    "Direction: a drain by year-end"]),
    ("2018-10-29", ["September ended at $385bn. The new plan has $410bn at end-December and $320bn at end-March 2019, with net borrowing of $425bn and $356bn [[tsy_oct]].",
                    "Bill supply rises first and then eases modestly into year-end [[ref_oct]]. The last tax inflow of the year is on 17 December.",
                    "Direction: a drain into year-end · gives it back in the first quarter"]),
    ("2018-12-18", ["The December tax date lifted the balance to {tga}, close to Treasury's $410bn target for year-end. The plan then has it falling to $320bn by end-March [[tsy_oct]].",
                    "The debt limit comes back into force on 1 March 2019 [[bba]]. If it binds, cash would fall further than the plan and be rebuilt later.",
                    "Direction: near its peak · adds liquidity in the first quarter"]),
]

BLOCKS["rrp"] = [
    ("2018-01-03", ["Year-end balances. Money funds parked {rrp} over the turn; most of that leaves in the first days of January. The 13-week median is {rrp_med}.",
                    "The trend is down. The December minutes link the drop in take-up to heavier bill supply and higher bill yields [[min_dec17]].",
                    "Direction: adds liquidity in early January · a cushion that is getting thinner"]),
    ("2018-01-16", ["{rrp}, against {rrp_med} for the median of the last 13 weeks. Every dollar that leaves the facility goes back into bills, repo and bank reserves, so this has been offsetting part of the runoff.",
                    "More bill supply speeds it up: funds leave as soon as bills pay clearly more than the Fed does.",
                    "Direction: small adds until it is empty · then the offset is gone"]),
    ("2018-03-01", ["Close to empty. Funds have better places to put cash now that Treasury is flooding the market with bills.",
                    "This matters for the rest of the year: from here a rise in Treasury cash or a fall in Fed assets has no buffer in front of it and lands on bank reserves.",
                    "Direction: no upside left · brief drains at quarter-ends"]),
    ("2018-05-01", ["Empty. Take-up of about {rrp_med} is the 13-week median, down from well over $100bn a year ago.",
                    "It can only drain now, for a few days around quarter-ends, when banks shrink their repo books and funds leave cash at the Fed.",
                    "Direction: no upside left · small quarter-end drains that reverse within days"]),
    ("2018-11-20", ["Empty, apart from period-ends. The 13-week median is {rrp_med}.",
                    "Expect a spike over the year-end turn: last time the facility held $148bn on 27 December 2017 and $21bn three weeks later.",
                    "Direction: a short year-end drain, reversed in January"]),
]

BLOCKS["reserves"] = [
    ("2018-01-03", ["{res_pct} below the 2014 peak, with no sign yet that they are scarce. Fed funds trade {ei_abs} below the rate the Fed pays on reserves (IOER), little changed from {ei_old_abs} last autumn.",
                    "Runoff and a bigger Treasury balance both come out of this number. The spread between fed funds and IOER is where a shortage would show first.",
                    "The trigger to watch: fed funds closing the gap to IOER"]),
    ("2018-02-21", ["{res_pct} below the 2014 peak. Fed funds still trade {ei_abs} below IOER, so the squeeze is not in reserves. It is in bills: on 20 February Treasury sold $179bn of debt in one day [[ta179]].",
                    "January's debt-limit worry had already lifted yields on bills maturing in early March [[min_jan]].",
                    "The trigger to watch: whether bill yields drag fed funds up toward IOER"]),
    ("2018-03-13", ["{res_pct} below the 2014 peak. Fed funds are {ei_abs} below IOER, but term funding is tightening: the gap between Libor and expected fed funds has nearly doubled to about 47bp, with net Treasury issuance above $400bn this quarter, mostly bills [[invn]].",
                    "That is a price for term dollars, not yet a shortage of reserves.",
                    "The trigger to watch: the gap between fed funds and IOER, {ei_abs} now"]),
    ("2018-04-11", ["{res_pct} below the 2014 peak. The March minutes note that bill yields rose above expected fed funds for the first time in almost a decade, and that Libor widened with them [[min_mar]].",
                    "Fed funds are {ei_abs} below IOER, against {ei_old_abs} in the winter. SOFR, the new Treasury repo rate published since 3 April [[sofr]], averages {si} against IOER.",
                    "The trigger to watch: fed funds within 5bp of IOER"]),
    ("2018-05-04", ["{res_pct} below the 2014 peak. Fed funds are {ei_abs} below IOER against {ei_old_abs} in the winter, and SOFR averages {si} against IOER.",
                    "The New York Fed's own scenarios assume reserves can fall to $400bn, $600bn or $750bn before the balance sheet is normal again [[logan]], so on its numbers there is a long way to go.",
                    "The trigger to watch: fed funds within a few basis points of IOER"]),
    ("2018-05-23", ["{res_pct} below the 2014 peak. Fed funds have moved close enough to the top of the range that officials are ready to set IOER 5bp below it, <q>sooner rather than later</q> [[min_may]].",
                    "The gap to IOER is {ei_abs}, against {ei_old_abs} in the winter; SOFR averages {si} against IOER. The staff put most of it down to bill supply and repo rates, and expect falling reserves to add some pressure over time.",
                    "The trigger to watch: the gap keeps closing even after the adjustment"]),
    ("2018-06-13", ["{res_pct} below the 2014 peak. On 13 June the Fed raised its range by 25bp but IOER by only 20bp, to 1.95%, to push fed funds back inside the range [[note_jun]].",
                    "Fed funds are {ei_abs} below IOER and SOFR averages {si}. Powell's first suspect is heavy bill supply, but <q>we're just going to have to be watching and learning</q> [[press_jun]].",
                    "The trigger to watch: the gap to IOER shrinking again under the new setting"]),
    ("2018-08-03", ["{res_pct} below the 2014 peak. Fed funds are {ei_abs} below IOER, against {ei_old_abs} in the spring; SOFR averages {si}.",
                    "Simon Potter, who runs the New York desk, sees <q>no evidence that we are at, or close to, the “steep” portion of the demand curve</q> for reserves [[potter_aug]]. The market is less sure: see the outside views below.",
                    "The trigger to watch: fed funds at or above IOER"]),
    ("2018-09-26", ["{res_pct} below the 2014 peak. Fed funds are only {ei_abs} below IOER, against {ei_old_abs} in early summer; SOFR averages {si}. The slow drift up has resumed after the June adjustment.",
                    "IOER is 2.20%, 5bp under the top of the range [[note_sep]].",
                    "The trigger to watch: fed funds at or above IOER"]),
    ("2018-10-17", ["{res_pct} below the 2014 peak. Fed funds are {ei_abs} below IOER, against {ei_old_abs} in the summer. Reserves dropped sharply in mid-September when taxes came in, and rates hardly moved.",
                    "The September minutes find no sign that the drift is due to a scarcity of reserves [[min_sep]].",
                    "The trigger to watch: fed funds at or above IOER, which is now very close"]),
    ("2018-11-08", ["{res_pct} below the 2014 peak. <b>Fed funds have traded level with IOER since 23 October</b>, for the first time in our data, which go back to 2012. SOFR averages {si}.",
                    "Potter's reading in October: not at the steep part of the curve yet, though September's low in reserves was close to where some private estimates put scarcity [[potter_oct]].",
                    "The trigger to watch: it has been reached. Next: does the Fed answer with another IOER cut?"]),
    ("2018-11-29", ["{res_pct} below the 2014 peak. Fed funds trade level with IOER and SOFR averages {si}. Officials expect to lower IOER against the range again <q>fairly soon</q>, and before the December meeting if needed [[min_nov]].",
                    "The minutes still see no clear scarcity, but they also open the debate on how many reserves the system needs in the long run.",
                    "The trigger to watch: SOFR and fed funds staying above IOER after the adjustment"]),
    ("2018-12-19", ["{res_pct} below the 2014 peak and {reserves_13w_abs} lower in 13 weeks. The Fed raised its range by 25bp but IOER by only 20bp, to 2.40%, now 10bp under the top [[note_dec]].",
                    "SOFR has averaged {si} against IOER over the last ten days, the widest since it was first published. Powell blames very large bill supply [[press_dec]].",
                    "The trigger to watch: how far repo rates jump over year-end, and whether they come back"]),
]

BLOCKS["con_note"] = [("2018-01-03", "Fed securities added until QE ended in October 2014, were flat for three years, and have been shrinking since runoff began in October 2017.")]

BLOCKS["plumbing"] = [("2018-01-03", "In 2014–17 the ON RRP held idle money-fund cash and gave it back when bill supply rose. The closer it gets to zero, the more a rise in Treasury cash or a fall in Fed assets comes straight out of bank reserves.")]

BLOCKS["anytime"] = [
    ("2018-01-03", ["Congress raises or suspends the debt limit", "Treasury can borrow again and rebuilds its cash within weeks: the fastest drain on the calendar.", "▼"]),
    ("2018-02-09", ["Fed funds closing in on the rate paid on reserves", "Would say that bills and runoff are starting to bite in the interbank market.", "▼"]),
    ("2018-05-23", ["An IOER adjustment between meetings", "Technical, not easing: it moves fed funds inside the range and leaves the drain unchanged [[min_may]].", "↕"]),
    ("2018-06-13", ["Officials discuss an early end to runoff in public", "The one catalyst that would change the trend. Nothing official points to it yet.", "▲"]),
    ("2018-11-29", ["A second IOER adjustment, or a hint that runoff ends early", "The first is technical. The second would be the catalyst for a durable UP regime.", "▲"]),
    ("2018-12-19", ["The Fed changes its mind on the runoff", "Powell ruled it out this week [[press_dec]]. It remains the one catalyst for a durable UP regime.", "▲"]),
]

BLOCKS["stance_h"] = [
    ("2018-01-03", "Stance today: shrink on a fixed schedule, raise rates gradually"),
    ("2018-03-21", "Stance today: more hikes, and a runoff that is not up for discussion"),
    ("2018-05-23", "Stance today: runoff unchanged, plumbing under repair"),
    ("2018-09-26", "Stance today: full-speed runoff, and the word “accommodative” is gone"),
    ("2018-11-08", "Stance today: hold rates, keep shrinking, start the debate on the end point"),
    ("2018-12-19", "Stance today: fewer hikes ahead, runoff on automatic pilot"),
]
BLOCKS["stance1"] = [("2018-01-03", "Fed assets held near $4.4–4.5tn from the end of QE in October 2014 until runoff began in October 2017. They are {assets3} now, {assets_qt} below the level of 4 October 2017.")]
BLOCKS["stance2"] = [
    ("2018-01-03", "On 13 December 2017 the Fed raised its range to 1.25–1.50% and confirmed the January caps [[note_dec17]]. Yellen said then: <q>we do not foresee a need to alter our balance sheet normalization program</q> [[press_dec17]]. The plan's own rules make the funds rate the main tool; reinvestment would resume only if the outlook worsened enough to call for a sizable rate cut [[add17]]."),
    ("2018-01-31", "The Fed held its range at 1.25–1.50% on 31 January, Yellen's last meeting, and expects inflation to move up this year [[fomc_jan]]. The runoff was not touched. The plan's own rules make the funds rate the main tool; reinvestment would resume only if the outlook worsened enough to call for a sizable rate cut [[add17]]."),
    ("2018-02-27", "In his first testimony as chairman, Powell said the runoff <q>has been proceeding smoothly</q> and that some of the headwinds facing the economy have turned into tailwinds, which argues for further gradual rate increases [[powell_feb]]. February's fall in shares did not change the message."),
    ("2018-03-21", "On 21 March the Fed raised its range to 1.50–1.75% [[fomc_mar]]. Asked about the runoff, Powell said: <q>Barring a very significant and unexpected weakening in the outlook, we do not intend to alter this program</q> [[press_mar]]. The median official still sees three hikes this year, but more in 2019 and 2020 than in December [[dots_mar]]."),
    ("2018-05-04", "The Fed held at 1.50–1.75% on 2 May [[fomc_may]]. Two days later Governor Quarles put the runoff at about $120bn after seven months, <q>a fairly modest amount</q>, with about $400bn due this year and $460bn next [[quarles]]."),
    ("2018-05-23", "The Fed held at 1.50–1.75% on 2 May [[fomc_may]]. The minutes show the first plumbing fix: with fed funds near the top of the range, officials want to set IOER slightly below it [[min_may]]. They treat it as a technical matter and the runoff as settled."),
    ("2018-06-13", "On 13 June the Fed raised its range to 1.75–2.00% [[fomc_jun]] and IOER by only 20bp, the first time the two have moved apart [[note_jun]]. The median official now sees four hikes this year instead of three [[dots_jun]]. The runoff schedule was not touched."),
    ("2018-07-17", "Powell told Congress on 17 July that the best way forward, <q>for now</q>, is to keep gradually raising the funds rate, and that the runoff <q>has been running smoothly</q> [[powell_jul]]. The range is 1.75–2.00% after June's rise; the median official sees four hikes this year [[dots_jun]]."),
    ("2018-08-01", "The Fed held at 1.75–2.00% on 1 August and called the economy strong [[fomc_aug]]. The runoff moved to $40bn a month in July without comment."),
    ("2018-08-24", "At Jackson Hole Powell defended the gradual path and saw no elevated risk of overheating [[jh]]. The range has been 1.75–2.00% since June. On the balance sheet, he told colleagues that a discussion of the long-run framework should resume in the fall [[min_aug]]."),
    ("2018-09-26", "On 26 September the Fed raised its range to 2.00–2.25% and dropped the word “accommodative” from its statement [[fomc_sep]]. The median official sees one more hike this year and three in 2019 [[dots_sep]]. The caps reach their final $50bn a month in October [[note_sep]]."),
    ("2018-11-08", "The Fed held its range at 2.00–2.25% on 8 November and still expects further gradual increases [[fomc_nov]]. The sell-off of October is not mentioned. Runoff continues at full pace."),
    ("2018-11-28", "Powell said on 28 November that rates are <q>just below</q> the broad range of estimates of neutral [[powell_nov]], which the market read as a shorter road. The range is 2.00–2.25%. Nothing in the speech touched the pace of runoff."),
    ("2018-12-19", "On 19 December the Fed raised its range to 2.25–2.50% [[fomc_dec]] and cut its 2019 outlook from three hikes to two [[dots_dec]]. On the balance sheet it gave nothing: the runoff is on automatic pilot, it <q>has been smooth and has served its purpose. And I don't see us changing that</q> [[press_dec]]."),
]
BLOCKS["stance3"] = [
    ("2018-01-03", "Where it ends is open. The plan says only that reserves will settle appreciably below recent levels but above those before the crisis [[add17]]. Jerome Powell, nominated to succeed Yellen, guessed at his hearing a balance sheet of $2.5–3tn, reached in three or four years [[powell_conf]]. <b>The bias is to shrink for years, and to use rates, not the balance sheet, to respond to news.</b>"),
    ("2018-01-31", "Where it ends is open. Jerome Powell, who takes over from Yellen this month, guessed at his hearing a balance sheet of $2.5–3tn, reached in three or four years [[powell_conf]]. <b>The bias is to shrink for years, and to use rates, not the balance sheet, to respond to news.</b>"),
    ("2018-02-09", "Where it ends is open. Powell guessed at his confirmation hearing a balance sheet of $2.5–3tn, reached in three or four years [[powell_conf]]. <b>The bias is to shrink for years, and to use rates, not the balance sheet, to respond to news.</b>"),
    ("2018-04-18", "The debate on the end point has started. Bill Dudley, in charge of the New York Fed, calls the case for keeping today's system, with plentiful reserves and a floor under rates, <q>very compelling</q> [[dudley]]. That would mean a larger balance sheet, and an earlier end, than going back to scarce reserves. <b>The bias is still to shrink on schedule.</b>"),
    ("2018-05-04", "On the end point, the New York Fed's Lorie Logan showed scenarios with securities settling at $2.5–3.3tn and sees <q>virtually no chance</q> of a return to the $800bn of before the crisis [[logan]]. Bill Dudley wants to keep plentiful reserves [[dudley]]. <b>The bias is to shrink on schedule until 2020 or later.</b>"),
    ("2018-07-05", "On the end point there is only a hint: a few officials want to discuss, before too long, how policy should work once reserves are well below today's level [[min_jun]]. Logan's scenarios of May had securities settling at $2.5–3.3tn [[logan]]. <b>The bias is to shrink on schedule; the end date is a 2019 debate at the earliest.</b>"),
    ("2018-08-22", "On the end point, the framework debate is due in the fall [[min_aug]]. Its result decides how far reserves can fall: Logan's scenarios of May ranged from $400bn to $750bn [[logan]] against {reserves} now. <b>The bias is to shrink on schedule.</b>"),
    ("2018-10-26", "On the end point, Simon Potter reports that the median respondent to the desk's surveys sees a $3.6tn balance sheet and $750bn of reserves in 2025, and finds no evidence of scarcity so far [[potter_oct]]. <b>The bias is to shrink on schedule until something in the money market says stop.</b>"),
    ("2018-11-29", "The November minutes carry the first full debate on the end point: a system with abundant reserves, which needs a larger balance sheet, against a return to limited ones. Most of the advantages listed are on the side of abundance [[min_nov]]. <b>That tilts toward an earlier end than the market assumed in the summer, but no date and no decision.</b>"),
    ("2018-12-19", "Behind that, the November minutes opened the debate on how many reserves the system needs, with most of the listed advantages on the side of plenty [[min_nov]]. <b>So the official line is no change, while the staff work points to an earlier end than 2020–21. Until the line moves, the drain is the base case.</b>"),
]

BLOCKS["rate_note"] = [
    ("2018-01-03", "The Fed raised its range to 1.25–1.50% on 13 December 2017; the median official sees 2.1% at the end of 2018, three more hikes [[dots_dec17]]. PCE inflation was {pce} in {pce_m} ({core} core) and unemployment {urate}. On {mkt} the 10-year yield was {y10} and the 2-year {y2}, a gap of {curve}."),
    ("2018-01-31", "The range has been 1.25–1.50% since 14 December 2017; the median official sees 2.1% at the end of 2018, three more hikes [[dots_dec17]]. PCE inflation was {pce} in {pce_m} ({core} core) and unemployment {urate}. On {mkt} the 10-year yield was {y10} ({y10_13w} in 13 weeks) and the 2-year {y2}, a gap of {curve}."),
    ("2018-03-21", "The range has been 1.50–1.75% since 22 March; the median official sees 2.1% at the end of 2018 and 2.9% a year later [[dots_mar]]. PCE inflation was {pce} in {pce_m} ({core} core) and unemployment {urate}. On {mkt} the 10-year yield was {y10} ({y10_13w} in 13 weeks) and the 2-year {y2}, a gap of {curve}."),
    ("2018-06-13", "The range has been 1.75–2.00% since 14 June; the median official sees 2.4% at the end of 2018 and 3.1% a year later [[dots_jun]]. PCE inflation was {pce} in {pce_m} ({core} core) and unemployment {urate}. On {mkt} the 10-year yield was {y10} ({y10_13w} in 13 weeks) and the 2-year {y2}, a gap of {curve}."),
    ("2018-09-26", "The Fed raised its range to 2.00–2.25% on 26 September; the median official sees 2.4% at the end of 2018, 3.1% in 2019 and 3.4% in 2020 [[dots_sep]]. PCE inflation was {pce} in {pce_m} ({core} core) and unemployment {urate}. On {mkt} the 10-year yield was {y10} ({y10_13w} in 13 weeks) and the 2-year {y2}, a gap of {curve}. The chart shows the range in force on that day."),
    ("2018-12-19", "The Fed raised its range to 2.25–2.50% on 19 December; the median official sees 2.9% at the end of 2019, two more hikes, down from three [[dots_dec]]. PCE inflation was {pce} in {pce_m} ({core} core) and unemployment {urate}. On {mkt} the 10-year yield was {y10} ({y10_13w} in 13 weeks) and the 2-year {y2}, a gap of only {curve}. The chart shows the range in force on that day."),
]

# how rates reach liquidity: six points, each with its own versions
BLOCKS["ch1"] = [
    ("2018-01-03", "<b>Rates and runoff are on separate tracks.</b> The Fed answers news with the funds rate and lets the balance sheet run in the background [[add17]]. A pause in hikes would not slow the drain, and a faster hiking cycle would not speed it up."),
    ("2018-03-21", "<b>Rates and runoff are on separate tracks.</b> The Fed hiked in March and left the schedule alone; Powell would touch it only for a very significant and unexpected weakening [[press_mar]]. A pause in hikes would not slow the drain."),
    ("2018-12-19", "<b>Rates and runoff are on separate tracks, and that is now the problem.</b> The Fed took a hike out of 2019 [[dots_dec]] and left the $50bn a month alone [[press_dec]]. A softer rate path does not stop the drain."),
]
BLOCKS["ch2"] = [
    ("2018-01-03", "<b>Runoff hands the bond market more to absorb.</b> Every Treasury the Fed does not replace has to be sold to someone else. Treasury plans $512bn of net borrowing this quarter [[tsy_oct17]] and larger auctions from February [[ref_nov17]], which pulls cash from other assets and pushes yields up."),
    ("2018-01-29", "<b>Runoff hands the bond market more to absorb.</b> Every Treasury the Fed does not replace has to be sold to someone else. Treasury plans $441bn of net borrowing this quarter and $176bn next [[tsy_jan]]. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2018-04-01", "<b>Runoff hands the bond market more to absorb.</b> Every Treasury the Fed does not replace has to be sold to someone else. Treasury's January plan had $441bn of net borrowing in the first quarter and $176bn in this one [[tsy_jan]]. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2018-04-30", "<b>Runoff hands the bond market more to absorb.</b> Treasury borrowed $488bn in the first quarter, needs only $75bn this quarter, then $273bn in the third [[tsy_apr]]. Supply pressure eases now and returns after June. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2018-07-01", "<b>Runoff hands the bond market more to absorb.</b> Treasury planned only $75bn of net borrowing in the second quarter and plans $273bn in this one [[tsy_apr]], so supply pressure is coming back while the Fed takes less. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2018-07-30", "<b>Runoff hands the bond market more to absorb.</b> Treasury plans $329bn of net borrowing this quarter and $440bn next [[tsy_jul]], with the Fed taking less each month. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2018-10-01", "<b>Runoff hands the bond market more to absorb.</b> Treasury's July plan has $440bn of net borrowing this quarter after $329bn in the last one [[tsy_jul]], and the Fed now lets up to $50bn a month go. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2018-10-29", "<b>Runoff hands the bond market more to absorb.</b> Treasury plans $425bn of net borrowing this quarter and $356bn in the first quarter of 2019 [[tsy_oct]], with the Fed letting up to $50bn a month go. The 10-year yield has moved {y10_13w} in 13 weeks."),
]
BLOCKS["ch3"] = [
    ("2018-01-03", "<b>Higher mortgage rates slow prepayments,</b> so mortgage bonds roll off more slowly and may not reach their cap. Rising yields therefore shave a little off the drain."),
    ("2018-05-23", "<b>Higher mortgage rates slow prepayments.</b> The desk expects mortgage paydowns to fall below the cap later this year [[min_may]]: from then on the runoff is somewhat less than the headline number, and rising yields shave a little more off it."),
    ("2018-08-22", "<b>Higher mortgage rates slow prepayments.</b> The Fed staff see mortgage paydowns below the $20bn cap from October [[min_aug]], so the full pace is somewhat less than $50bn a month. The cap stops mattering; the housing market sets the number."),
]
BLOCKS["ch4"] = [
    ("2018-01-03", "<b>Higher bill yields empty the ON RRP.</b> Money funds leave the Fed's facility as soon as bills pay clearly more [[min_dec17]]. That has been adding liquidity and hiding part of the runoff. It works only until the facility is empty."),
    ("2018-03-01", "<b>Higher bill yields have emptied the ON RRP.</b> That added liquidity through the winter and hid part of the runoff. With {rrp_left} left the effect is spent: new bills are now paid for out of bank deposits and reserves."),
    ("2018-06-13", "<b>Higher bill yields have emptied the ON RRP.</b> That added liquidity until March and hid part of the runoff. With {rrp_left} left the effect is spent: new bills are now paid for out of bank deposits and reserves."),
]
BLOCKS["ch5"] = [
    ("2018-01-03", "<b>Higher rates raise the Treasury's bill, and its cash needs.</b> Bigger auctions need a bigger cash balance to be safe. Treasury's plan went from $205bn at end-December to $300bn at end-March [[tsy_oct17]]. More cash at the Fed is less in the market, one for one."),
    ("2018-01-29", "<b>A bigger deficit means a bigger cash balance.</b> Treasury plans to go from $210bn at end-March to $360bn at end-June [[tsy_jan]]. More cash at the Fed is less in the market, one for one."),
    ("2018-04-30", "<b>A bigger deficit means a bigger cash balance.</b> Treasury now plans on about $350–360bn at quarter-ends [[tsy_apr]], against $170bn at the start of January. That step up is done."),
    ("2018-07-30", "<b>A bigger deficit means a bigger cash balance.</b> Treasury's plan goes from $333bn at end-June to $390bn at end-December [[tsy_jul]]. More cash at the Fed is less in the market, one for one."),
    ("2018-10-29", "<b>A bigger deficit means a bigger cash balance.</b> The plan is $410bn at end-December, then $320bn at end-March 2019 [[tsy_oct]]. The first is a drain on top of the runoff, the second gives part of it back."),
]
BLOCKS["ch6"] = [
    ("2018-01-03", "<b>Funding rates are the tripwire.</b> As long as fed funds trade well below what the Fed pays on reserves ({ei} now), banks have more than they need. If that gap closes, reserves are getting tight and the end of runoff comes into view."),
    ("2018-04-11", "<b>Funding rates are the tripwire.</b> The gap between fed funds and the rate on reserves is {ei} now against {ei_old} in the winter. Bills explain most of it so far. If it keeps closing without new bill supply, reserves are getting tight and the end of runoff comes into view."),
    ("2018-06-13", "<b>Funding rates are the tripwire.</b> The gap between fed funds and the rate on reserves is {ei} now, and the Fed has already had to adjust once [[note_jun]]. If it closes again without new bill supply, the end of runoff comes into view."),
    ("2018-11-08", "<b>Funding rates are the tripwire, and it has been touched.</b> Fed funds trade level with the rate on reserves ({ei}) after {ei_old} in the summer. The Fed blames bills. If the spread turns positive and stays there, the end of runoff comes into view."),
    ("2018-12-19", "<b>Funding rates are the tripwire, and it has been touched.</b> Fed funds are within 1bp of the rate on reserves and SOFR is above it ({si}). The Fed blames bills [[press_dec]]. If the pressure outlasts the year-end, the end of runoff comes into view."),
]

BLOCKS["views_sub"] = [("2018-01-03", 'Only pieces dated on or before {pub}. Each item carries a tag for how solid it is: <span class="tag2 o">Official</span> is a named Fed or Treasury source, <span class="tag2">Original note</span> was read at source, <span class="tag2">Reported</span> reached us through press reports, <span class="tag2 r">Unconfirmed</span> is speculation or rumour. The arrow is the direction for liquidity if the view is right.')]

BLOCKS["agree"] = [
    ("2018-01-03", ["<b>Agree:</b> the runoff will go as planned, slowly, whoever chairs the Fed. No forecast we have read has reserves running short this year.",
                    "<b>Differ:</b> on whether the bond market will notice. The Fed points to gradual and predictable; the memory of 2013 says prices can move on the announcement alone.",
                    "<b>Our scheduled-flow view (lower by end-March) has one upside route:</b> the debt limit. While it binds, Treasury cannot build cash to its target and runs it down instead.",
                    "<b>The price of that route is a sharp drain afterwards,</b> when the limit is lifted and the cash comes back within weeks."]),
    ("2018-02-01", ["<b>Agree:</b> the debt limit now bites within weeks, and once it is raised the market gets a wall of bills.",
                    "<b>Differ:</b> on China. Reports that officials there want to buy fewer Treasuries were denied within a day; independent analysts think it unlikely in size.",
                    "<b>Our scheduled-flow view (slightly higher into March) rests on Treasury cash falling.</b> It is borrowed liquidity: the plan has the balance back at $360bn by end-June.",
                    "<b>Dealers see the drain lasting years:</b> the median in the New York Fed's survey has reserves at $600bn in 2025, against $2.2tn."]),
    ("2018-02-09", ["<b>Agree:</b> with the debt limit out of the way, bill supply is the story of the quarter, and money market rates have to rise to clear it.",
                    "<b>Differ:</b> on whether runoff caused February's fall in shares. The Fed sees a smooth programme; critics see the first bill for years of easy money.",
                    "<b>What it does to our view:</b> the ON RRP is nearly empty, so new bills no longer draw on idle cash. The next rise in Treasury cash comes out of reserves.",
                    "<b>That puts the weight on April,</b> when the tax date and the step to $30bn a month of runoff arrive together."]),
    ("2018-03-26", ["<b>Agree:</b> term funding is dearer because of bills and tax reform, not because banks are in trouble.",
                    "<b>Differ:</b> on how much it matters. Pimco's Jerome Schneider calls it a new paradigm; Zoltan Pozsar says it looks scary but is not systemic, and could widen further.",
                    "<b>What it does to our view:</b> nothing for the trend. Dearer term dollars tighten conditions on top of the drain, and hit borrowers outside the US first.",
                    "<b>The relief to look for is seasonal:</b> bill paydowns and Treasury spending after the tax date. It should not be mistaken for a turn."]),
    ("2018-05-04", ["<b>Agree:</b> the Fed intends to keep going into 2020 or later, and the end point is far above the pre-crisis $800bn.",
                    "<b>Differ:</b> on the level of reserves at the end: $400bn to $750bn in the New York Fed's scenarios. The higher that is, the earlier runoff stops.",
                    "<b>What it does to our view:</b> nothing before 2019. All three averages point down and the official path adds a step in July.",
                    "<b>The upside risk is the plumbing:</b> if fed funds keep climbing inside the range, the talk of an early end will start."]),
    ("2018-06-14", ["<b>Agree:</b> bills are crowding the money market and the Fed's June adjustment is a patch, not a fix.",
                    "<b>Differ:</b> on what it means for the runoff. Bank of America sees it ending in late 2019 or early 2020 and possibly sooner; the Fed says nothing of the kind.",
                    "<b>What it does to our view:</b> an early end is the upside route, but it is talk. The caps rise to $40bn in July whatever the street thinks.",
                    "<b>Outside the US the strain is already visible.</b> India's central bank governor asked the Fed to slow down because the dollar drain is hitting emerging markets."]),
    ("2018-08-14", ["<b>Agree:</b> the end of runoff has moved from a 2020s question to a live one.",
                    "<b>Differ:</b> widely. Zoltan Pozsar thinks the Fed may stop this year or need a repo facility; Goldman assumed April 2020; the desk sees no evidence of scarcity at all.",
                    "<b>What it does to our view:</b> we do not trade the call for an early end. Until officials move, the schedule adds another step in October.",
                    "<b>What would confirm Pozsar:</b> fed funds at or above the rate on reserves while bill supply is flat."]),
    ("2018-10-12", ["<b>Agree:</b> less central-bank money is part of October's sell-off. Even those who doubt it caused the fall accept that it removes a support.",
                    "<b>Differ:</b> on whether the Fed will care. The White House wants it to stop; the desk's surveys and its own staff see years of runoff left.",
                    "<b>What it does to our view:</b> nothing. Political pressure makes a quick change harder, not easier, for a central bank that wants to look independent.",
                    "<b>The honest upside route is the money market,</b> not the stock market: fed funds are almost at the rate on reserves."]),
    ("2018-11-30", ["<b>Agree:</b> reserves matter again. Dealers expect another IOER cut in December and rate reserves as very important for funding from spring 2019.",
                    "<b>Differ:</b> on timing. Some strategists see scarcity forcing an early halt; Potter and Vice Chairman Clarida push back.",
                    "<b>What it does to our view:</b> the case for an earlier end is stronger than in summer, but it needs a decision. The flows to year-end are down either way.",
                    "<b>The trade-off for the reader:</b> the turn, when it comes, will be announced, and it is cheaper to be a little late than to front-run it through a year-end drain."]),
    ("2018-12-19", ["<b>Agree:</b> the market wants a pause, in rates and in runoff. A former governor, a hedge-fund legend and the president asked for it in one week.",
                    "<b>Differ:</b> with the Fed, which hiked and left the runoff on automatic pilot.",
                    "<b>What it does to our view:</b> the base case is still down. Treasury cash should fall in the first quarter and soften the drain, not end it.",
                    "<b>The gap between market and Fed is the opportunity to prepare for:</b> if the Fed gives way on the balance sheet, that is the event that turns this page UP. It has not happened."]),
]

BLOCKS["mind"] = [
    ("2018-01-03", "<b>Mind the round trip on the debt limit.</b> A drawdown of Treasury cash is borrowed liquidity. If markets rally on it in February and March, plan to reduce into the deal rather than after it."),
    ("2018-02-09", "<b>Mind April.</b> The tax date (17 April) and the step to $30bn a month of runoff come within three weeks of each other, with the ON RRP cushion spent. That is the weakest stretch of the calendar; do not enter it with more risk than you want to hold through a fall."),
    ("2018-04-19", "<b>Mind the bounce.</b> Tax cash is spent in the weeks after it arrives, so liquidity can rise in May without the trend having changed. Use strength to get to the size the rule asks for, not to add."),
    ("2018-06-13", "<b>Mind what is no longer there.</b> The ON RRP is empty and Treasury plans a flat balance, so nothing offsets the runoff: it comes out of reserves one for one, faster from July."),
    ("2018-08-01", "<b>Mind the gap between shares and liquidity.</b> The S&P 500 is at {spx}, {spx_13w} in 13 weeks, while net liquidity has moved {nl_13w}. Earnings can carry shares for a long time without liquidity. That is a reason to stay invested in what earns, and to keep the most liquidity-hungry positions small."),
    ("2018-09-26", "<b>Mind the full pace.</b> From October the caps are at $50bn a month and Treasury wants more cash by December. The fourth quarter has the heaviest scheduled drain of the year, and the year-end turn sits at the end of it."),
    ("2018-12-19", "<b>Mind the first of March.</b> The debt limit returns [[bba]]. As in early 2018, a binding limit makes Treasury run down its cash: borrowed liquidity, paid back when the limit is lifted."),
]
BLOCKS["change"] = [
    ("2018-01-03", "<b>Two things would change the picture.</b> Up: a debt-limit standoff that lasts into March and pulls Treasury cash below $100bn. Down: a quick deal, followed by heavy bill sales and a cash balance at $300bn. Either would show first in the contributions chart, then in the average."),
    ("2018-02-09", "<b>Two things would change the picture.</b> Up: Treasury spending its refunds faster than it borrows, which would hold cash near $200bn. Down: cash above $300bn before the April tax date. Either would show first in the contributions chart, then in the average."),
    ("2018-03-21", "<b>Two things would change the picture.</b> Up: a sharp worsening of the outlook, the only condition Powell gives for touching the runoff [[press_mar]]. Down: Treasury cash that stays above $350bn after the April receipts are spent."),
    ("2018-06-13", "<b>Two things would change the picture.</b> Up: fed funds back at the rate on reserves and officials talking openly about an early end to runoff. Down: Treasury building cash above its $350–360bn plan while the caps rise."),
    ("2018-08-14", "<b>Two things would change the picture.</b> Up: the Fed announcing an end date for runoff, or a repo facility that adds reserves. Down: a stronger dollar and stress abroad, which shrinks liquidity outside the US on top of the Fed's drain."),
    ("2018-11-08", "<b>Two things would change the picture.</b> Up: funding pressure that forces the Fed to bring the end of runoff forward. Down: Treasury cash at $410bn or more over year-end, together with a repo squeeze."),
    ("2018-12-19", "<b>Two things would change the picture.</b> Up: the Fed dropping the automatic pilot, or Treasury cash falling well below $320bn as the debt limit returns. Down: repo rates that stay high after year-end while runoff continues."),
]
BLOCKS["separate"] = [
    ("2018-01-03", "<b>Do not read a pause in hikes as liquidity.</b> The runoff follows its own schedule and stops only if the outlook worsens a lot [[add17]]. Track the two separately."),
    ("2018-05-23", "<b>Do not read an IOER adjustment as easing.</b> It moves fed funds a few basis points inside the range and adds no reserves [[min_may]]. Track rates and liquidity separately."),
    ("2018-11-28", "<b>Do not read a softer rate path as liquidity.</b> Powell's “just below” neutral [[powell_nov]] says something about hikes in 2019 and nothing about the runoff. Track the two separately."),
    ("2018-12-19", "<b>Do not read fewer hikes as liquidity.</b> Two hikes instead of three in 2019 [[dots_dec]] still come with up to $50bn a month of runoff. Track the two separately."),
]

# ---------------------------------------------------------------------------------------------------------------
# Calendar. "known" is when the date was public; a later entry with the same key replaces the earlier one.
# ---------------------------------------------------------------------------------------------------------------
def _e(key, known, on, title, text, dir, label=None):
    return dict(key=key, known=known, on=on, title=title, text=text, dir=dir, label=label)


EVENTS = [
    _e("tax_jan", "2017-12-01", "2018-01-16", "Quarterly income-tax payments", "Treasury cash jumps for a few days.", "▼"),
    _e("ref_1", "2017-11-01", "2018-01-31", "Treasury refunding; FOMC decision", "New cash targets on 29 January and auction sizes on the 31st. Janet Yellen's last meeting; no press conference is scheduled.", "↕", "29–31 Jan"),
    _e("refunds", "2017-12-01", "2018-02-26", "Tax-refund season", "Treasury pays out refunds from late February and its cash falls: the usual spring lift for liquidity before the April tax date.", "▲", "Late Feb – Mar"),
    _e("debt", "2018-01-04", "2018-03-30", "Extraordinary measures run out, by CBO's estimate", "Until then Treasury runs its cash down, which adds liquidity. A deal brings the cash back within weeks [[crfb]].", "▲", "Late Mar – early Apr"),
    _e("debt", "2018-02-01", "2018-03-10", "Treasury's cash runs out, by CBO's new estimate", "Earlier than the late March or early April it expected before. Cash falls into the date, then is rebuilt fast once Congress acts [[cbo_jan]].", "▲", "First half of March"),
    _e("debt", "2018-02-09", "2019-03-01", "The debt limit comes back into force", "If it binds, Treasury runs its cash down: adds liquidity until the limit is lifted, then a sharp drain [[bba]].", "▲"),
    _e("fomc_mar", "2017-06-20", "2018-03-21", "FOMC with projections and a press conference", "The first under Jerome Powell. The runoff caps for April are already set; watch what he says about the end point.", "↕"),
    _e("cap_apr", "2017-06-14", "2018-04-01", "Runoff caps rise from $20bn to $30bn a month", "The third step of the schedule, two weeks before the tax date [[add17]].", "▼"),
    _e("sofr", "2018-02-28", "2018-04-03", "The New York Fed starts publishing SOFR", "A Treasury repo rate for everyone to see: it will show funding strain that the unsecured market hides [[sofr_plan]].", "↕"),
    _e("tax_apr", "2017-12-01", "2018-04-17", "Annual tax date", "The biggest inflow of the year into Treasury's account, and usually the seasonal low for liquidity.", "▼"),
    _e("ref_2", "2018-01-31", "2018-05-02", "Treasury refunding; FOMC decision", "New cash targets on 30 April, auction sizes and the FOMC decision on 2 May.", "↕", "30 Apr – 2 May"),
    _e("fomc_jun", "2017-06-20", "2018-06-13", "FOMC with projections and a press conference", "The next meeting with new rate projections. July's step in the runoff should be confirmed.", "↕"),
    _e("fomc_jun", "2018-05-23", "2018-06-13", "FOMC with projections and a press conference", "Officials are ready to set the rate on reserves 5bp under the top of the range [[min_may]]: a plumbing fix, not easing.", "↕"),
    _e("ecb", "2018-05-24", "2018-06-14", "ECB meeting", "Its purchases of €30bn a month run only to September, so a decision on what follows is due.", "↕"),
    _e("tax_jun", "2017-12-01", "2018-06-15", "Quarterly tax payments", "Treasury cash jumps, as it does each quarter, just before quarter-end.", "▼"),
    _e("cap_jul", "2017-06-14", "2018-07-01", "Runoff caps rise from $30bn to $40bn a month", "Up to $24bn of Treasuries and $16bn of mortgage bonds [[add17]].", "▼"),
    _e("ref_3", "2018-05-02", "2018-08-01", "Treasury refunding; FOMC decision", "New cash targets on 30 July, auction sizes and the FOMC decision on 1 August.", "↕", "30 Jul – 1 Aug"),
    _e("jh", "2018-08-14", "2018-08-24", "Jackson Hole symposium", "The place where Fed chairs explain their framework: watch for where rates, and perhaps the balance sheet, settle.", "↕", "23–25 Aug"),
    _e("tax_sep", "2017-12-01", "2018-09-17", "Quarterly tax payments", "Treasury cash jumps two weeks before quarter-end.", "▼"),
    _e("fomc_sep", "2017-06-20", "2018-09-26", "FOMC with projections and a press conference", "The October caps, the last step, should be confirmed.", "↕"),
    _e("cap_oct", "2017-06-14", "2018-10-01", "Runoff caps reach their final level, $50bn a month", "Up to $600bn a year from here, until the Fed decides it is enough [[add17]].", "▼"),
    _e("ecb_oct", "2018-06-14", "2018-10-02", "The ECB halves its purchases to €15bn a month", "Less money creation outside the US as well, with an end planned for December [[ecb_jun]].", "▼", "October"),
    _e("bill8", "2018-08-01", "2018-10-16", "Treasury starts a two-month bill", "More short-term supply competing with bank reserves for the same cash [[ref_aug]].", "▼", "October"),
    _e("ref_4", "2018-08-01", "2018-10-31", "Treasury refunding", "New cash targets on 29 October, auction sizes two days later.", "↕", "29–31 Oct"),
    _e("fomc_nov", "2017-06-20", "2018-11-08", "FOMC decision", "No projections and no press conference. The framework debate is due to resume this fall.", "↕"),
    _e("min_nov", "2018-11-08", "2018-11-29", "Minutes of the November FOMC", "Likely to show the debate on the long-run balance sheet, and with it how many reserves the Fed thinks it needs.", "↕"),
    _e("tax_dec", "2017-12-01", "2018-12-17", "Quarterly tax payments", "Treasury cash jumps just before the year-end turn.", "▼"),
    _e("fomc_dec", "2017-06-20", "2018-12-19", "FOMC with projections and a press conference", "A fourth hike this year and the rate outlook for 2019.", "↕"),
    _e("fomc_dec", "2018-11-29", "2018-12-19", "FOMC with projections and a press conference", "A second cut of IOER relative to the range is likely by then [[min_nov]]. The rate outlook for 2019 matters less for this page than any word on the runoff.", "↕"),
    _e("ecb_dec", "2018-06-14", "2018-12-30", "ECB net purchases end", "The last large buyer of bonds in Europe stops adding [[ecb_jun]].", "▼", "End-December"),
    _e("yearend", "2018-09-13", "2018-12-31", "Year-end turn", "Banks shrink repo books, funds park cash at the Fed and repo rates jump. Last year the ON RRP went from $76bn in early December to $148bn on the 27th.", "▼"),
    _e("tax_jan19", "2017-12-01", "2019-01-15", "Quarterly income-tax payments", "Treasury cash jumps for a few days.", "▼"),
    _e("ref_5", "2018-10-31", "2019-01-30", "Treasury refunding; FOMC decision", "New cash targets for the spring. The first January meeting with a press conference: from 2019 there is one after every meeting [[press_jun]].", "↕", "28–30 Jan 2019"),
    _e("fomc_mar19", "2018-06-20", "2019-03-20", "FOMC with projections and a press conference", "Three months of full-pace runoff later, the first real test of the automatic pilot.", "↕"),
]
# dates that may be mentioned ahead of time: (known from, date)
SCHEDULED = [(e["known"], e["on"]) for e in EVENTS] + [
    ("2017-11-01", "2018-01-29"), ("2018-01-31", "2018-04-30"), ("2018-05-02", "2018-07-30"), ("2018-08-01", "2018-10-29"), ("2018-08-01", "2018-08-25"), ("2018-02-09", "2019-03-01"), ("2018-10-31", "2019-01-28")]
QUARTER_END_NOTE = "{gap} {above} today's balance. The turn also brings a brief jump in the ON RRP that reverses within days."

# ---------------------------------------------------------------------------------------------------------------
# Outside views: shown from the date they were public ("known") until they go stale ("until"), newest first.
# ---------------------------------------------------------------------------------------------------------------
def _v(box, tag, known, until, who, text, url, dir=(), when=None):
    return dict(box=box, tag=tag, known=known, until=until, who=who, text=text, url=url, dir=list(dir), when=when)


_S, _I, _R = "street", "independent", "rumour"
_SPD = NYF + "medialibrary/media/markets/survey/"
_BQ, _WS = "https://www.bloombergquint.com/", "https://wolfstreet.com/2018/"
VIEWS = [
    # Fed and street
    _v(_S, "Official", "2017-11-16", "2018-02-20", "Simon Potter, New York Fed", "The plan will shrink the portfolio in a <q>gradual and predictable, “no surprises” manner</q>. He adds the warning from 2013: markets can react to changes in balance-sheet policy even before they happen.", NYF + "newsevents/speeches/2017/pot171116", ["▼"]),
    _v(_S, "Original note", "2018-01-06", "2018-03-10", "New York Fed survey of primary dealers", "The median dealer sees total Fed assets of $3,525bn and reserves of $600bn on average in 2025, against $2,252bn of reserves at the time of the survey, and the funds rate at 2.13% at the end of 2018 and 2.69% a year later.", _SPD + "2017/dec-2017-spd-results.pdf", ["▼"], "December 2017 survey"),
    _v(_S, "Reported", "2018-01-29", "2018-02-12", "Treasury borrowing estimates", "Net borrowing of $441bn this quarter, less than the $512bn planned in October, because Treasury now wants only $210bn of cash at end-March; $176bn next quarter with $360bn at end-June.", TSY + "sm0268", ["▲ Q1", "▼ Q2"]),
    _v(_S, "Reported", "2018-02-15", "2018-04-05", "Bank of America, Mark Cabana", "Treasury wants to issue about $300bn of bills once the debt limit is out of the way: a lot of net supply for the market to absorb. Buyers will ask for higher yields.", "https://treasuryandrisk.com/2018/02/15/be-prepared-for-t-bills-flood", ["▼"]),
    _v(_S, "Original note", "2018-02-22", "2018-04-12", "New York Fed survey of primary dealers", "For the Fed's securities at the end of 2020, dealers put 50% on $3.0–3.5tn, 24% on less and 18% on $3.5–4.0tn. Holdings were $4,246bn on 10 January, so the central case is a further fall of about $1tn in three years.", _SPD + "2018/jan-2018-spd-results.pdf", ["▼"], "January survey"),
    _v(_S, "Reported", "2018-03-13", "2018-04-30", "Pimco, Jerome Schneider", "<q>We are in a new paradigm</q> for money markets: heavy bill sales, tax reform and a shrinking Fed push up short-term rates together. A four-week bill auction has gone from $15bn to $65bn.", "https://www.investmentnews.com/mutual-funds/money-markets-undergo-sea-change/73688", ["▼"]),
    _v(_S, "Reported", "2018-03-27", "2018-05-15", "Credit Suisse, Zoltan Pozsar", "<q>While Libor-OIS spreads look scary, they are not systemic.</q> He puts the widening down to tax reform and bills, and thinks the spread could widen more from here.", "https://www.macrobusiness.com.au/2018/03/whats-driving-global-interbank-spike", ["▼"]),
    _v(_S, "Original note", "2018-04-14", "2018-06-30", "New York Fed annual report on open market operations", "Its projections have the balance sheet back to normal size between 2020 and 2022, with reserves of $412bn, $600bn or $750bn; on the middle path in the first quarter of 2021.", NYF + "medialibrary/media/markets/omo/omo2017-pdf.pdf", ["▼"], "April"),
    _v(_S, "Original note", "2018-04-13", "2018-06-05", "New York Fed survey of primary dealers", "Little change after the March hike: 51% on Fed securities of $3.0–3.5tn at the end of 2020, 24% on less. The central case is still years of runoff.", _SPD + "2018/mar-2018-spd-results.pdf", ["▼"], "March survey"),
    _v(_S, "Official", "2018-04-18", "2018-06-20", "Bill Dudley, New York Fed", "The case for keeping a floor system with plentiful reserves is <q>very compelling</q>. It would mean a larger balance sheet for good, and runoff that ends earlier.", NYF + "newsevents/speeches/2018/dud180418a", ["▲ later"]),
    _v(_S, "Official", "2018-05-04", "2018-07-12", "Lorie Logan, New York Fed", "Securities could settle at $2.5–3.3tn, on assumptions of $400bn, $600bn or $750bn of reserves, against $2tn now. <q>I see virtually no chance</q> of going back to the $800bn balance sheet of before the crisis.", NYF + "newsevents/speeches/2018/log180504", ["▼"]),
    _v(_S, "Official", "2018-05-04", "2018-06-14", "Randal Quarles, Fed Board", "Securities should fall by about $400bn this year and $460bn next. The portfolio reaches its normal size sometime between 2020 and 2022.", FED + "newsevents/speech/quarles20180504a.htm", ["▼"]),
    _v(_S, "Reported", "2018-06-05", "2018-07-04", "Credit Suisse, Zoltan Pozsar", "“The Safe Asset Gulf”: $400bn of new bills gave the money market <q>chronic indigestion</q>. They emptied the ON RRP, while tax reform took about $350bn of corporate demand away.", "https://cranedata.com/archives/all-articles/7202/", ["▼"]),
    _v(_S, "Original note", "2018-06-05", "2018-07-12", "New York Fed survey of primary dealers", "The gap between the rate on reserves and fed funds is seen at 5bp at year-end, 4bp in June 2019 and 2bp in December 2019. Dealers see it still at 4bp with reserves of $1.5tn and at 2bp with $1.0tn.", _SPD + "2018/may-2018-spd-results.pdf", [], "May survey"),
    _v(_S, "Reported", "2018-06-08", "2018-08-10", "Bank of America, Mark Cabana", "The runoff ends in late 2019 or early 2020, with about $1tn of reserves left, and there is a risk that it ends this year. Cabana worked on the New York Fed's markets desk until 2015.", "https://www.cnbc.com/2018/06/08/fed-has-surprise-that-could-mean-early-end-to-interest-rate-hikes.html", ["▲ 2019"]),
    _v(_S, "Reported", "2018-06-27", "2018-08-22", "Bank of America strategists", "Quantitative tightening has been the main driver of how asset classes performed this year.", "https://www.bloomberg.com/news/articles/2018-06-27/on-the-qt-markets-are-being-roiled-by-quantitative-tightening", ["▼"]),
    _v(_S, "Original note", "2018-07-08", "2018-08-29", "New York Fed survey of primary dealers", "The median dealer now puts total Fed assets in 2025 at $3.6tn with $660bn of reserves, both a little higher than in December. Many assume the Fed keeps a floor system.", _SPD + "2018/jun-2018-spd-results.pdf", ["▼"], "June survey"),
    _v(_S, "Reported", "2018-07-18", "2018-09-10", "Macquarie, Viktor Shvets", "Markets are telling the Fed that tightening has to stop. The balance sheet is the main problem: letting bonds mature is “destroying money”. He expects the Fed to be forced to stop the runoff within three to six months.", _BQ + "global-economics/2018/07/18/markets-tell-fed-tightening-must-stop-macquarie-s-shvets-says", ["▲ if right"]),
    _v(_S, "Official", "2018-08-03", "2018-10-05", "Simon Potter, New York Fed", "The June adjustment of the rate on reserves <q>worked exactly as we expected</q>. He sees no evidence that reserves are near the point where rates jump when they fall.", NYF + "newsevents/speeches/2018/pot180803", ["▼"]),
    _v(_S, "Reported", "2018-08-14", "2018-10-05", "Goldman Sachs strategists", "Assumed in May that the runoff ends around April 2020: earlier than the Fed's own scenarios, later than Pozsar's.", "https://www.bloomberg.com/news/articles/2018-08-14/fed-may-end-taper-this-year-amid-regime-rethink-pozsar-says", ["▲ 2020"]),
    _v(_S, "Original note", "2018-08-24", "2018-10-18", "New York Fed survey of primary dealers", "For 2019, 11 of 22 dealers call the level of reserves very important for the gap between fed funds and the rate on reserves; for the rest of 2018 only 5 do. They see fed funds level with that rate at about $1.25tn of reserves.", _SPD + "2018/jul-aug-2018-spd-results.pdf", ["▼"], "July–August survey"),
    _v(_S, "Official", "2018-09-28", "2018-11-10", "John Williams, New York Fed", "The runoff <q>has proceeded smoothly without market disruption or volatility—and that's the way we like it</q>.", NYF + "newsevents/speeches/2018/wil180928", ["▼"]),
    _v(_S, "Reported", "2018-10-11", "2018-11-15", "Citi Private Bank", "After the S&P 500 lost 3.3% on 10 October: the Fed is ever tighter, which argues for a gradual shift to a more defensive asset allocation.", "https://www.investmentnews.com/equities/market-forecasters-dissect-the-sell-off/76475", ["▼"]),
    _v(_S, "Original note", "2018-10-19", "2018-12-01", "New York Fed survey of primary dealers", "Several dealers now expect the runoff to end earlier and the final balance sheet to be larger. For the Fed's securities at the end of 2021 the odds are 21% on less than $3.0tn, 34% on $3.0–3.5tn, 31% on $3.5–4.0tn and 14% on more.", _SPD + "2018/sep-2018-spd-results.pdf", ["▼"], "September survey"),
    _v(_S, "Official", "2018-10-26", "2018-12-31", "Simon Potter, New York Fed", "The desk's surveys point to a $3.6tn balance sheet with $750bn of reserves in 2025, and to 17bp on the 10-year yield from two more years of runoff. A one-day fall in reserves of nearly $75bn in mid-September left rates little changed.", NYF + "newsevents/speeches/2018/pot181026", ["▼"]),
    _v(_S, "Reported", "2018-11-08", "2018-12-10", "TD Securities, Priya Misra", "<q>The Fed is in denial.</q> If runoff continues, reserves will begin to become scarce.", _BQ + "global-economics/-fed-is-in-denial-how-a-4-trillion-dilemma-could-get-ugly", ["▼"], "quoted by 8 November 2018"),
    _v(_S, "Original note", "2018-11-30", "2018-12-31", "New York Fed survey of primary dealers", "Dealers expect another cut of the rate on reserves against the range in December, and fed funds above that rate by 1–2bp in the first quarter, 4.5bp in June and 5.5bp at the end of 2019.", _SPD + "2018/nov-2018-spd-results.pdf", ["▼"], "November survey"),
    _v(_S, "Reported", "2018-12-17", "2018-12-31", "Bond Buyer preview of the December FOMC", "A hike this week is taken for granted; forecasters are less certain about 2019 and expect a softer set of projections. The balance sheet is not mentioned.", "https://www.bondbuyer.com/news/fed-preview-december-a-go-but-when-will-pause-come", []),

    # Independent
    _v(_I, "Original note", "2018-01-04", "2018-02-08", "Committee for a Responsible Federal Budget", "Special measures should last to late March or early April on the CBO's numbers. After that Treasury could not pay all its bills. Secretary Mnuchin has asked Congress to act soon.", "https://www.crfb.org/papers/qa-everything-you-should-know-about-debt-ceiling-jan-2018", ["▲ until a deal"]),
    _v(_I, "Original note", "2018-01-12", "2018-03-08", "Michael Pettis, Carnegie", "It is very unlikely that China can buy fewer US government bonds <q>in any meaningful way</q>, because that would be costly for Beijing. If it did, the US would not suffer.", "https://carnegieendowment.org/china-financial-markets/2018/01/why-china-likely-wont-buy-fewer-us-treasury-bonds", []),
    _v(_I, "Original note", "2018-01-30", "2018-02-20", "Wolf Richter, Wolf Street", "Treasury will add $617bn of net new debt by the end of June, just as the Fed accelerates its runoff. He expects yields to feel it.", _WS + "01/30/us-national-debt-will-jump-by-617-billion-in-5-months/", ["▼"]),
    _v(_I, "Original note", "2018-02-01", "2018-02-28", "Wolf Richter, Wolf Street", "The runoff is now visible in both Treasuries and mortgage bonds: total assets down $41bn since October. From low to low, mortgage bonds are $9.5bn lower.", _WS + "02/01/feds-qe-unwind-accelerates-sharply/", ["▼"]),
    _v(_I, "Original note", "2018-03-01", "2018-04-04", "Wolf Richter, Wolf Street", "The runoff <q>never missed a beat</q> during the February sell-off. He does not expect this Fed to react until credit freezes, and sees no sign of that.", _WS + "03/01/feds-qe-unwind-marches-forward-relentlessly/", ["▼"]),
    _v(_I, "Original note", "2018-04-05", "2018-05-02", "Wolf Richter, Wolf Street", "The Fed has put the runoff on automatic pilot and is not swayed by sell-offs in the stock market. It goes on until the Fed is satisfied, or until something big falls apart.", _WS + "04/05/update-feds-qe-unwind-balance-sheet-normalization/", ["▼"]),
    _v(_I, "Original note", "2018-05-03", "2018-06-07", "Wolf Richter, Wolf Street", "Total assets are down $104bn since October, $30bn of it in April. Credit conditions are still very loose, so he sees no reason for the Fed to slow down.", _WS + "05/03/feds-qe-unwind-accelerates-sharply-2/", ["▼"]),
    _v(_I, "Original note", "2018-05-31", "2018-07-12", "Edward Harrison, Credit Writedowns", "Answers Pozsar: <q>the Fed has control. It dictates overnight rates. Full stop.</q> Bills and reserves are near-perfect substitutes, so heavy bill supply does not mean the Fed is losing its grip.", "https://creditwritedowns.com/2018/05/fed-control-overnight-rates-zoltan-pozsar.html", []),
    _v(_I, "Reported", "2018-06-04", "2018-08-05", "Urjit Patel, governor of the Reserve Bank of India", "In the Financial Times: the Fed should slow the runoff to make room for the extra US debt, or a crisis in the dollar bond markets of emerging economies becomes inevitable. The strain comes from the balance sheet, not from rates.", "https://zeebiz.com/agencies/fed-should-go-slow-on-unwinding-balance-sheet-rbi-guv-49726", ["▼"]),
    _v(_I, "Original note", "2018-06-20", "2018-08-20", "Greenlaw, Hamilton, Harris and West, NBER", "The effect of the Fed's balance sheet on long yields has been overstated; the short rate is the more reliable tool. If they are right, the runoff matters less for bonds than most people think.", "https://www.nber.org/papers/w24687", [], "June"),
    _v(_I, "Original note", "2018-07-06", "2018-08-02", "Wolf Richter, Wolf Street", "The runoff has reached $171bn and assets are at $4,289bn, the lowest since April 2014. It reverses the money creation of QE, slowly.", _WS + "07/06/update-on-the-feds-qe-unwind/", ["▼"]),
    _v(_I, "Reported", "2018-07-13", "2018-09-26", "George Selgin, Cato Institute", "The floor system, which pays banks to hold reserves, is what forces the Fed to keep such a large balance sheet. The end point of the runoff is a choice of system, not a fact of nature.", "https://www.alt-m.org/2018/07/13/the-feds-recent-defense-of-interest-on-reserves", ["▼"]),
    _v(_I, "Original note", "2018-08-03", "2018-09-05", "Wolf Richter, Wolf Street", "$205bn gone, assets at $4,256bn. July was the first month at the $40bn pace.", _WS + "08/03/fed-accelerates-qe-unwind-balance-sheet-normalization/", ["▼"]),
    _v(_I, "Original note", "2018-09-06", "2018-10-03", "Wolf Richter, Wolf Street", "$252bn gone. The runoff goes to $50bn a month in October and continues until the Fed calls it normal, or something big breaks.", _WS + "09/06/fed-qe-unwind-250-billion-when-will-balance-sheet-normalization-end/", ["▼"]),
    _v(_I, "Original note", "2018-10-04", "2018-10-31", "Wolf Richter, Wolf Street", "$285bn gone. For the first time the “up to” in the caps matters: fewer Treasuries matured in September than the cap allowed.", _WS + "10/04/feds-balance-sheet-normalization-reaches-285-billion/", ["▼"]),
    _v(_I, "Reported", "2018-10-24", "2018-11-20", "Oliver Pursche, Bruderman Asset Management", "With the S&P 500 down more than 7% in October: <q>It's pretty clear that the market is saying that it feels the Federal Reserve is being too hawkish.</q>", "https://archives.lincolndailynews.com/2018/Oct/24/NEWS/business_m.shtml", []),
    _v(_I, "Original note", "2018-11-01", "2018-12-10", "MoneyWeek", "“Markets slump as the central bank liquidity flood recedes”: new central-bank money falls to about zero by year-end and turns negative in 2019, for the first time in nearly a decade.", "https://moneyweek.com/497351/markets-slump-as-the-central-bank-liquidity-flood-recedes", ["▼ 2019"]),
    _v(_I, "Original note", "2018-11-08", "2018-12-05", "Wolf Richter, Wolf Street", "Dismisses the talk of scarce reserves as Wall Street pressure to stop. $321bn gone in 13 months; he thinks the Fed should carry on.", _WS + "11/08/hilarious-how-spoiled-wall-street-crybabies-whine-about-the-feds-qe-unwind-after-a-decade-of-wealth-effect/", ["▼"]),
    _v(_I, "Reported", "2018-11-20", "2018-12-16", "Jeffrey Gundlach, DoubleLine", "Now is the time for capital preservation. Bitcoin was the <q>lead horse</q> of risk assets, <q>the poster child for excess</q>, and its fall is spreading to shares and junk bonds. No panic low yet.", "https://archives.lincolndailynews.com/2018/Nov/21/NEWS/business_e.shtml", ["▼"]),
    _v(_I, "Original note", "2018-12-06", "2018-12-31", "Wolf Richter, Wolf Street", "$374bn gone, assets at $4,086bn. There is zero chance of a return to the $910bn of 2008; the open question is only where the Fed stops.", _WS + "12/06/feds-qe-unwind-reaches-374-billion-balance-sheet-normalization/", ["▼"]),
    _v(_I, "Original note", "2018-12-16", "2018-12-31", "Stanley Druckenmiller and Kevin Warsh, Wall Street Journal", "The Fed should pause its <q>double-barreled blitz of higher interest rates and tighter liquidity</q>. Global central-bank liquidity turned around 1 October, and stocks began to fall then: <q>That is no coincidence.</q>", "https://www.foxbusiness.com/markets/drunkenmiller-and-warsh-perspective-on-fed-tightening", ["▲ if heard"]),
    _v(_I, "Reported", "2018-12-17", "2018-12-31", "Jeffrey Gundlach, DoubleLine", "On CNBC: the Fed should not raise rates this week.", "https://www.thinkadvisor.com/2018/12/17/doublelines-gundlach-says-fed-shouldnt-raise-rates-this-week/", []),

    # Speculation and rumours
    _v(_R, "Unconfirmed", "2018-01-04", "2018-01-31", "A long debt-limit standoff", "Secretary Mnuchin wants a quick vote. The longer it takes, the lower Treasury cash falls and the bigger the rebuild afterwards.", "https://www.crfb.org/papers/qa-everything-you-should-know-about-debt-ceiling-jan-2018", ["▲ then", "▼"]),
    _v(_R, "Unconfirmed", "2018-01-10", "2018-03-08", "China buying fewer Treasuries", "Bloomberg reported on 10 January that officials in Beijing recommend slowing or halting purchases. China's currency regulator answered a day later that the report may rest on <q>wrong sources</q> or be false news. It bears on yields more than on net liquidity.", "https://www.safe.gov.cn/en/2018/0111/1394.html", []),
    _v(_R, "Unconfirmed", "2018-03-23", "2018-05-20", "China using its Treasuries in the trade dispute", "Asked on Bloomberg Television about buying fewer US bonds, ambassador Cui Tiankai said China is looking at all options. No sales are confirmed.", "https://www.bloomberg.com/news/articles/2018-03-23/china-s-ambassador-doesn-t-rule-out-reducing-treasury-purchases", []),
    _v(_R, "Unconfirmed", "2018-06-14", "2018-08-20", "An early end to the runoff", "Bloomberg: the balance-sheet unwind <q>could be coming to an early end</q>, because the June adjustment of the rate on reserves is read as a first sign that reserves are getting scarce. No official has said so.", "https://www.bnnbloomberg.ca/fed-s-big-balance-sheet-unwind-could-be-coming-to-an-early-end-1.1092699", ["▲"]),
    _v(_R, "Unconfirmed", "2018-07-17", "2018-09-05", "Who sold Russia's Treasuries, and why", "Reported Russian holdings fell from $96bn in March to $15bn in May. Whether they were sold or moved to custodians abroad is not known.", _WS + "07/17/russia-dumped-most-all-its-us-treasury-holdings-disappeared-from-list/", []),
    _v(_R, "Unconfirmed", "2018-07-19", "2018-10-05", "The White House leaning on the Fed", "President Trump told CNBC he is <q>not thrilled</q> about the rate rises. Traders wonder whether pressure could slow the Fed; nothing suggests it has.", "https://www.npr.org/2018/07/19/630527357/trump-slams-interest-rate-hikes-ignoring-hands-off-tradition-toward-fed", []),
    _v(_R, "Unconfirmed", "2018-08-14", "2018-11-05", "The runoff stops before year-end", "Zoltan Pozsar of Credit Suisse, as reported by Bloomberg: the Fed may have to choose between a standing overnight repo facility and ending the runoff this year.", "https://www.bloomberg.com/news/articles/2018-08-14/fed-may-end-taper-this-year-amid-regime-rethink-pozsar-says", ["▲"]),
    _v(_R, "Unconfirmed", "2018-09-13", "2018-11-28", "A Fed repo facility", "In a follow-up note Pozsar argues that reserves are now scarce, that collateral is becoming excess, and that an overnight repo facility <q>is inevitable</q>. The Fed has not discussed one in public.", "https://exunoplures.hu/public/pdf/a-decade-on-money-24.pdf", ["▲"]),
    _v(_R, "Unconfirmed", "2018-10-11", "2018-12-10", "The president against the Fed", "Donald Trump says the Fed <q>has gone crazy</q> after the fall of 10 October. The market is asking whether Powell can ignore it. So far he has.", "https://dallasnews.com/business/2018/10/11/president-trump-blames-loco-federal-reserve-for-october-s-big-stock-drop", []),
    _v(_R, "Unconfirmed", "2018-11-27", "2018-12-18", "Scarce reserves force an early halt", "Bloomberg lists the market signals to watch; some strategists think scarcity will stop the runoff earlier than planned. Potter and Vice Chairman Clarida disagree.", "https://www.bloomberg.com/news/articles/2018-11-27/watch-for-these-market-clues-as-the-fed-pushes-on-with-unwinding", ["▲"]),
    _v(_R, "Unconfirmed", "2018-12-06", "2018-12-31", "A “wait-and-see” Fed", "The Wall Street Journal: officials are weighing whether to signal a wait-and-see approach after the December hike. It is about rates; the balance sheet is not mentioned.", "https://www.cnbc.com/2018/12/06/fed-officials-may-signal-a-wait-and-see-approach-following-rate-increase-this-month-wsj.html", []),
    _v(_R, "Unconfirmed", "2018-12-18", "2018-12-31", "The president asks for an end to runoff", "On Twitter, the day before the decision: <q>Stop with the 50 B's.</q> Powell's answer a day later was the automatic pilot. Whether the pressure works is speculation.", "https://m.washingtontimes.com/news/2018/dec/18/donald-trump-calls-fed-stop-raising-interest-rates/", ["▲"]),
]

# ---------------------------------------------------------------------------------------------------------------
# The editions. "lead" follows the computed two-week moves in the summary; "now" follows the mechanical tilt.
# ---------------------------------------------------------------------------------------------------------------
EDITIONS = {
    "2018-01-04": dict(
        headline="Runoff doubles and the debt limit binds; the averages are still UP, but flat",
        lead="The year starts with the runoff doubling to $20bn a month [[note_dec17]] and with Treasury short of room to borrow: the CBO sees special measures lasting until late March or early April [[crfb]]. <b>Treasury cash is the swing factor.</b> The last plan has $300bn at end-March against {tga} now, but only if Congress lifts the limit first [[tsy_oct17]].",
        now="Be clear about how thin the signal is: the 100-day average is flat ({s100_chg} over 20 days) and both scheduled flows point down. A standoff over the debt limit is the one thing that would keep it UP into March. With the S&P 500 at a record and Bitcoin {btc_13w} in 13 weeks, hold the size the rule allows and do not add to it on a liquidity argument."),
    "2018-01-18": dict(
        headline="First DOWN turn of the 100-day average in a year, as Treasury refills its account",
        lead="<b>The 100-day average has turned DOWN for the first time since February 2017.</b> Treasury cash went from $65bn in mid-December to {tga}, while the high-liquidity weeks of last September, when the debt limit had left only $39bn in the account, are dropping out of the average. That was borrowed liquidity and it is being paid back. The ON RRP ran down by {rrp_2w_abs} in the same two weeks, which hid the drain.",
        now="It is a warning, not an exit: the slower averages have not followed. The S&P 500 is at a record {spx} and Bitcoin has already lost {btc_dd} from its December peak. Do not add to liquidity-sensitive positions here; the next debt-limit headline decides whether the turn holds."),
    "2018-02-01": dict(
        headline="Treasury cuts its cash target: a lift into March, to be paid back by June",
        lead="Most of the fall is month-end: the ON RRP filled up again to {rrp} and the first maturities of the doubled runoff left the balance sheet. The bigger news is Treasury. It cut its end-March cash target from $300bn to $210bn [[tsy_jan]], and the CBO now sees the money gone in the first half of March [[cbo_jan]]. <b>Both mean cash coming down from {tga}.</b>",
        now="The weeks into March are the best stretch of the spring for liquidity, because Treasury cash is due to fall either by plan or under the debt limit. That is a reason not to go below neutral, and no more: the plan takes the money back by June. Watch bonds: the 10-year yield has moved {y10_13w} in 13 weeks."),
    "2018-02-15": dict(
        headline="Shares drop 10% while liquidity rises; the debt limit is gone and bills are coming",
        lead="The S&P 500 fell 10% between 26 January and 8 February and has won back part of it. <b>Net liquidity was rising during the fall,</b> as Treasury ran its cash down to {tga}, so this was not a drain in the weekly numbers. What changed is supply: the debt limit is suspended until 1 March 2019 [[bba]] and the bills held back since December are on their way.",
        now="The sell-off is a volatility event on top of a flat liquidity picture. It is not a reason to go below neutral, and the bounce in net liquidity is not a reason to go above: it is Treasury cash, and it turns as soon as the bills are sold."),
    "2018-03-01": dict(
        headline="This time the Fed does the draining; Powell is unmoved by February's sell-off",
        lead="The Fed's own runoff was the largest piece this time: assets fell {assets_2w_abs} as Treasuries matured in the middle and at the end of February. Treasury sold $179bn of debt on 20 February alone [[ta179]] and the 10-year yield is at {y10}. In his first testimony Powell said the runoff is proceeding smoothly [[powell_feb]]: <b>the sell-off bought no relief.</b>",
        now="The 100-day average has stopped falling ({s100_chg} over 20 days) without turning up. Treasury cash is already near the $210bn planned for end-March, so there is little left in that account to lift liquidity before April."),
    "2018-03-15": dict(
        headline="The ON RRP is empty and bills are everywhere: the buffer is gone",
        lead="Treasury cash is already above the $210bn planned for end-March: it is selling bills faster than it spends the money, with more than $400bn of net issuance this quarter [[invn]]. The ON RRP paid for it and is down to {rrp}. <b>From here there is no buffer:</b> the next rise in Treasury cash comes out of bank reserves.",
        now="The 100-day average is close to turning back UP ({s100_chg} over 20 days against a hurdle of +0.25%). Do not buy that turn if it comes: it reflects February's dip in Treasury cash, and the step in the runoff and the tax date are both due within five weeks."),
    "2018-03-29": dict(
        headline="The 150-day average joins the downturn; the hike is done and the tax date is next",
        lead="Treasury cash is {tga}, some $90bn above the plan for end-March, and that is most of the fall. <b>The 150-day average turned DOWN on 27 March.</b> The Fed raised rates on 21 March and left the runoff alone [[press_mar]]; the caps go up by half on Sunday [[note_mar]].",
        now="Two of the three averages now point down and the S&P 500 is {spx_dd} below its January high. The rule still says neutral because the 200-day is UP. Use that to arrive at the April tax date no bigger than neutral, starting with the most liquidity-hungry positions."),
    "2018-04-12": dict(
        headline="A small rise before the tax date; the 200-day average is the last one UP",
        lead="Treasury spent a little and the ON RRP emptied after quarter-end. The big flow is next week: the tax date is 17 April, and last year Treasury cash rose by about $150bn between mid and late April. The 100-day average is falling at its fastest since February 2017. The March minutes confirm that bill yields rose above expected fed funds for the first time in almost a decade [[min_mar]].",
        now="The 200-day average is the last one UP, and only just ({s200_chg} over 20 days). On the scheduled flows it turns too. Treat neutral as a ceiling, not a target. Bitcoin, the most liquidity-hungry asset on this page, is {btc_dd} below its December peak."),
    "2018-04-26": dict(
        headline="The tax date drains $115bn and the 10-year yield closes above 3%",
        lead="<b>The tax date took {tga_2w_abs}.</b> Treasury cash is {tga}, the highest since November 2016, and net liquidity at {nl} is the lowest since January 2017. The 10-year yield closed at {y10} on Wednesday, the highest since the end of 2013. Bill Dudley wants to keep a system with plentiful reserves [[dudley]], which one day means an earlier end to the runoff.",
        now="Part of this comes back in May as the receipts are spent; the trend does not. The 200-day average is flat ({s200_chg} over 20 days) and about to decide. Get to the size you would want if it turns DOWN before it does."),
    "2018-05-10": dict(
        headline="All three averages are DOWN: the tilt goes below neutral for the first time this year",
        lead="<b>All three averages now point DOWN; the 200-day was the last to turn, on 8 May.</b> It happened while liquidity was bouncing, as Treasury spent {tga_2w_abs} of April's receipts. The new Treasury plan keeps about $350–360bn at both of the next quarter-ends [[tsy_apr]], and Fed officials put the end of the runoff in 2020 or later [[quarles]].",
        now="This is the first edition of the year that asks for less than neutral. The S&P 500 is {spx_dd} below its January high and rising with the May bounce in liquidity, so this is a good moment to trim into strength rather than after it. What would prove it wrong is listed below."),
    "2018-05-24": dict(
        headline="A flat fortnight; the Fed prepares its first plumbing repair",
        lead="Lower Treasury cash paid for {assets_2w_abs} of runoff. The news is in the plumbing: officials are ready to set the rate on reserves 5bp below the top of the range, because fed funds have crept up toward it [[min_may]]. Heavy bill supply explains most of it. <b>But the minutes add that falling reserves will keep pushing the same way.</b>",
        now="Bills or reserves, the direction is the same: short-term dollars get dearer. Positions that depend on cheap funding should be the smallest ones. Bitcoin is {btc_2w} in two weeks."),
    "2018-06-07": dict(
        headline="Shares climb without liquidity; the tilt costs a little",
        lead="Another {assets_2w_abs} of Fed assets is gone and Treasury gave back about as much ahead of the 15 June tax date. The outside voice of the week is India's central bank governor, who asks the Fed to slow the runoff because emerging markets are short of dollars. The Fed meets next week, with the technical change to the rate on reserves on the table [[min_may]].",
        now="The S&P 500 is at {spx}, up from 2,698 when the reading went below neutral four weeks ago. That is what a tilt costs when earnings carry the market, and the reason to keep it a tilt and not a short. The tax date and the July step in the runoff are both ahead."),
    "2018-06-21": dict(
        headline="Reserves fall below $2tn; first IOER adjustment; the ECB sets an end date",
        lead="The June tax date took {tga_2w_abs}, and <b>bank reserves are {reserves}, the lowest since the end of 2016.</b> The Fed raised rates on 13 June, moved the rate on reserves by less, and now projects four hikes this year [[dots_jun]]. The ECB plans to end its net purchases in December [[ecb_jun]]: a second large source of new money is on its way out.",
        now="Talk of an early end to the runoff has started. Do not trade it: the caps go to $40bn a month in ten days, and nothing official points the other way. A post-tax bounce like May's is likely in early July; use it to get to size."),
    "2018-07-05": dict(
        headline="Runoff steps up to $40bn a month behind a post-tax bounce",
        lead="Treasury spent {tga_2w_abs} after the tax date, more than the {assets_2w_abs} the Fed let go. From 1 July the caps are $40bn a month. In the June minutes a few officials ask for a discussion, before too long, of how policy works with far fewer reserves [[min_jun]]. <b>That is the first official trace of a debate about the end point.</b>",
        now="The bounce is the same as in May and has the same cause. The gap between 10-year and 2-year yields is down to {curve}, the smallest in our data, which go back to 2012: the bond market is pricing hikes, not growth. No reason to leave below-neutral size."),
    "2018-07-19": dict(
        headline="Shares near their high, liquidity near its low",
        lead="Little moved. Powell told Congress that the runoff is running smoothly and that rates will keep rising gradually for now [[powell_jul]]; President Trump said today that he is not thrilled about it. The S&P 500 is within {spx_dd} of its January high while net liquidity has moved {nl_13w} in 13 weeks.",
        now="The gap between shares and liquidity keeps widening, and so far shares are right. The rule asks for smaller size in what lives on liquidity, not for a bet against earnings. The next date that can change the flows is 30 July, when Treasury sets new cash targets."),
    "2018-08-02": dict(
        headline="Treasury hides the faster runoff, for now",
        lead="In the first month at the $40bn pace Fed assets fell {assets_2w_abs} in two weeks, and Treasury paid for most of it by running its cash down to {tga}. <b>That cannot be repeated on the new plan:</b> $350bn at end-September and $390bn at end-December [[tsy_jul]]. From here Treasury's cash adds to the drain instead of hiding it.",
        now="The calm in the net number is borrowed from Treasury's account. Stay below neutral into the September tax date. If the ON RRP or Treasury cash does not offset the runoff, reserves do."),
    "2018-08-16": dict(
        headline="A call for an early end to the runoff; the data do not confirm it yet",
        lead="Net liquidity is {nl}, the lowest since the first week of 2017, with Fed assets {assets_2w_abs} lower in two weeks. On 14 August Zoltan Pozsar made the end of the runoff a live question: he thinks the Fed may stop before year-end. The New York desk sees no evidence that reserves are close to scarce [[potter_aug]].",
        now="An early end would be the strongest UP catalyst there is, so know what would confirm it: fed funds level with the rate on reserves while bill supply is flat. The gap is {ei_abs} and bill supply is rising. Not confirmed. Bitcoin, {btc_2w} in two weeks, is behaving like an asset that is short of liquidity."),
    "2018-08-30": dict(
        headline="A record for the S&P 500 on the lowest liquidity since 2017 began",
        lead="<b>The S&P 500 closed at a record {spx} on Wednesday, and net liquidity at {nl} is the lowest since the start of 2017.</b> Reserves are a third below their 2014 peak. At Jackson Hole Powell defended gradual hikes [[jh]], and he expects the discussion of the long-run framework to resume in the fall [[min_aug]].",
        now="The S&P 500 is up 8% since the reading went below neutral on 10 May. That is the cost of the tilt so far and it is real. It has not been shared by what depends most on liquidity: Bitcoin was at $9,300 then and is at {btc} now. Keep the distinction: smaller in the second group, not absent from the first."),
    "2018-09-13": dict(
        headline="A lift from Treasury cash, two weeks before it reverses",
        lead="Treasury ran its cash down to {tga} ahead of the 17 September tax date, and that is the whole rise. Its plan has $350bn at month-end [[tsy_jul]]. Pozsar's new note, out today, says reserves are now scarce; the gap between fed funds and the rate on reserves is {ei_abs}, against {ei_old_abs} in early summer.",
        now="Expect a drain of about $50bn within two weeks, and then the last step in the runoff on 1 October. This is not the fortnight to add risk because of one better print."),
    "2018-09-27": dict(
        headline="Full-speed runoff starts on Monday, and rates are up again",
        lead="Treasury cash touched $400bn on 19 September after the tax date and is {tga} now. The Fed raised rates to 2.00–2.25% on Wednesday, dropped the word “accommodative” [[fomc_sep]] and confirmed <b>the final step: $50bn a month from October</b> [[note_sep]]. There is no softening in its tone on the balance sheet.",
        now="The fourth quarter has the largest scheduled drain of the year, and the S&P 500 is {spx_dd} below its record. The tilt has cost money since May; nothing in the flows says to drop it now. All three averages are falling by 0.7% or more every 20 days."),
    "2018-10-11": dict(
        headline="Shares lose 3.3% in a day; the relief from Treasury cash ends soon",
        lead="The S&P 500 lost 3.3% on Wednesday, its worst day since 8 February, and is {spx_dd} below its September record. Net liquidity rose in the same two weeks because Treasury spent its September receipts, so once more the weekly number does not explain the fall. <b>The trend underneath offers no support either:</b> the caps are at $50bn a month and the 10-year yield is at {y10}.",
        now="One bad day does not prove the tilt right. The flows are the argument: Treasury cash has to rise by about {f_tga} to its year-end target while the runoff goes at full speed. Do not buy this dip on a liquidity argument; there is none before January."),
    "2018-10-25": dict(
        headline="The S&P 500 gives back the year and fed funds reach the tripwire",
        lead="At {spx} the S&P 500 is below where it started the year and {spx_dd} under its record. Treasury took {tga_2w_abs}. <b>On 23 October fed funds traded level with the rate on reserves for the first time in our data</b>, which go back to 2012. The September minutes see no sign that reserves are scarce [[min_sep]].",
        now="This is the trigger we have watched since January, and it is not a buy signal by itself. In June the Fed answered a smaller move with a technical change and left the runoff alone. It becomes a buy signal when officials talk about ending the runoff. They do not yet."),
    "2018-11-08": dict(
        headline="A rebound meets the heaviest scheduled drain of the year",
        lead="The S&P 500 is {spx_2w} in two weeks, helped by {tga_2w_abs} of Treasury spending that covered the end-October maturities on the Fed's books. The new Treasury plan wants $410bn at year-end, $20bn more than in July [[tsy_oct]]. <b>That means taking about {f_tga} out of the market in seven weeks.</b> The Fed held rates today and does not mention October [[fomc_nov]].",
        now="The rebound runs into the heaviest stretch of scheduled drain this year. Use it to get back to below-neutral size if October left you larger than you wanted, not to chase. Fed funds are level with the rate on reserves and the Fed's own reading is that it is not scarcity."),
    "2018-11-23": dict(
        headline="Bitcoin breaks down and shares are 10% off their high",
        lead="This edition is a day late because of Thanksgiving. Fed assets fell {assets_2w_abs} in two weeks, to {assets3}. <b>Bitcoin lost 30% in the same two weeks</b> and is {btc_dd} below its peak: the asset that depends most on easy money went first. The S&P 500 is {spx_dd} below its September record.",
        now="Reserves are {reserves}, {res_pct} below their peak, and fed funds sit level with the rate on reserves. Nothing in the flows turns before January. The first real relief on the calendar is Treasury's plan to let its cash fall to $320bn by end-March [[tsy_oct]]; until then stay below neutral and let others test the lows."),
    "2018-12-06": dict(
        headline="“Just below” neutral lifts shares for four sessions; the drain goes on",
        lead="On 28 November Powell said rates are just below the range of neutral estimates [[powell_nov]]. The S&P 500 went from 2,682 to 2,790 in four sessions, then lost 3.2% on 4 December. It was a rates story: Fed assets fell another {assets_2w_abs}. The November minutes matter more here: <b>most of the arguments listed favour a system with plenty of reserves</b> [[min_nov]].",
        now="That is the first official evidence for an earlier end to the runoff. It is worth writing down now what you would buy if the Fed announced it, and not worth buying before it does: the scheduled drain to year-end is about {f_dnl_abs}. The gap between 10-year and 2-year yields is down to {curve}."),
    "2018-12-20": dict(
        headline="Automatic pilot: the Fed hikes, shares fall, the drain goes on",
        lead="The December tax date took {tga_2w_abs}. Net liquidity at {nl} is the lowest since the first week of 2014, and reserves at {reserves} are the lowest since early 2013. <b>The Fed raised rates on Wednesday and Powell said the runoff is on automatic pilot</b> [[press_dec]]. The S&P 500 closed at {spx}, {spx_dd} below its record and the lowest since September 2017.",
        now="The S&P 500 was at 2,698 and Bitcoin at $9,300 when the reading went below neutral on 10 May; they are at {spx} and {btc}. Two things argue against adding to the underweight at this point: Treasury cash is due to fall by about {f_tga} by end-March, and the louder the calls for a pause, the closer the Fed may be to one. Neither is a reason to go above the rule before it turns."),
}

# ---------------------------------------------------------------------------------------------------------------
# Index page. Everything here is written with hindsight and never appears in an edition.
# ---------------------------------------------------------------------------------------------------------------
INDEX_LEDE = "Twenty-six editions of the net liquidity dashboard, rebuilt for the evenings they would have been published: every second H.4.1 release from 4 January to 20 December 2018. Each page uses only the data, decisions and outside views that were public that evening."


def index_lessons(s, pct, bn):
    n, spx, btc, *_ = s["stats"]["below neutral"]
    return [
        f"<b>The drain was knowable in advance.</b> Adding up Treasury's published cash target, the runoff caps and the ON RRP missed the change in net liquidity by about {bn(s['med'], False)} (median), against {bn(s['med_trend'], False)} for assuming that the last 13 weeks repeat and {bn(s['med_none'], False)} for assuming no change. That arithmetic is the most useful thing on the page.",
        f"<b>The tilt helped, and it was slow.</b> Below neutral from 10 May: over those {n} editions Bitcoin returned {pct(btc)} and the S&amp;P 500 {pct(spx)}, after the index had first risen another 7% to its September record. "
        "It does not prove the rule: Bitcoin fell under every tilt in 2018, and its worst 13 weeks (−61%) began in January with the tilt above neutral.",
        "<b>It did not call February.</b> The 4 January edition was above neutral three weeks before a 10% fall in shares, and liquidity was rising during that fall. The regime is no protection against a volatility shock.",
        "<b>The turn came as a change of words, months before the change of plan.</b> Strategists had called the end of the runoff from June 2018, too early. On 19 December the Fed called it automatic; "
        '<a href="https://www.bloomberg.com/news/articles/2019-01-04/powell-says-fed-ready-to-adjust-policy-if-needed-can-be-patient">on 4 January 2019</a> Powell was open to changing it, '
        '<a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20190130c.htm">on 30 January</a> the FOMC said so in writing, and '
        '<a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20190320c.htm">on 20 March</a> it set the end for September. '
        f"The S&amp;P 500 returned {pct(s['last']['s13'])} in the 13 weeks after the last edition, most of it before the formal decision. The advice in these pages to wait for the announcement was wrong this time: the first official softening was the signal.",
        "<b>For today:</b> the ON RRP is empty again, so Treasury's cash target feeds through one for one, as it did from March 2018. And Kevin Warsh, who asked the Fed to pause its tightening in an article of 16 December 2018, now chairs it: when he softens or hardens a sentence on the balance sheet, treat that as the event.",
    ]


INDEX_FLOW = "Treasury's cash target, runoff at the caps, ON RRP at its median"
INDEX_NOTE = ("“Two weeks” for the last edition runs to 4 January 2019. Two things in this archive do come from later: the regime settings (average lengths, hurdle, 20-day window), which are those of the live dashboard, "
              "and the choice of which outside views to quote, which was made in 2026 from pieces dated at the time.")

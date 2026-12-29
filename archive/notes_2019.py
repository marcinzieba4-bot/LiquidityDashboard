"""2019, every second week: dated facts, commentary, outside views and calendar for build_archive.py.

Every entry starts with the date it became public. A page only ever sees entries dated on or before it, and the
build fails if commentary cites a fact ([[id]]) that was published later. {names} are numbers the builder
computes from the data of that date.
"""

FED, NYF, TSY = "https://www.federalreserve.gov/", "https://www.newyorkfed.org/", "https://home.treasury.gov/news/press-releases/"
_st = lambda d: f"{FED}newsevents/pressreleases/monetary{d}a.htm"
_im = lambda d: f"{FED}newsevents/pressreleases/monetary{d}a1.htm"
_no = lambda d: f"{FED}newsevents/pressreleases/monetary{d}c.htm"
_mi = lambda d: f"{FED}monetarypolicy/fomcminutes{d}.htm"
_pc = lambda d: f"{FED}mediacenter/files/FOMCpresconf{d}.pdf"
_pr = lambda d: f"{FED}monetarypolicy/fomcprojtabl{d}.htm"
_op = lambda d: f"{NYF}markets/opolicy/operating_policy_{d}"

# id: (published, label, link)
FACTS = {
    "bba18": ("2018-02-09", "Bipartisan Budget Act of 2018", "https://www.congress.gov/bill/115th-congress/house-bill/1892"),
    "tsy_oct18": ("2018-10-29", "Treasury borrowing estimates", TSY + "sm535"),
    "note_dec18": ("2018-12-19", "Fed implementation note", _im("20181219")),
    "dots_dec18": ("2018-12-19", "FOMC projections", _pr("20181219")),
    "press_dec18": ("2018-12-19", "Powell press conference", _pc("20181219")),
    "powell_jan4": ("2019-01-04", "Bloomberg on Powell at the American Economic Association", "https://www.bloomberg.com/news/articles/2019-01-04/powell-says-fed-ready-to-adjust-policy-if-needed-can-be-patient"),
    "min_dec18": ("2019-01-09", "FOMC minutes, December", _mi("20181219")),
    "powell_jan10": ("2019-01-10", "Powell at the Economic Club of Washington, transcript", "https://www.economicclub.org/sites/default/files/transcripts/Jerome_Powell_Edited_Transcript.pdf"),
    "tsy_jan": ("2019-01-28", "Treasury borrowing estimates", TSY + "sm593"),
    "fomc_jan": ("2019-01-30", "FOMC statement", _st("20190130")),
    "norm_jan": ("2019-01-30", "FOMC statement on implementation and balance-sheet normalization", _no("20190130")),
    "press_jan": ("2019-01-30", "Powell press conference", _pc("20190130")),
    "ref_jan": ("2019-01-30", "Treasury refunding statement", TSY + "sm597"),
    "min_jan": ("2019-02-20", "FOMC minutes, January", _mi("20190130")),
    "powell_feb": ("2019-02-26", "Powell testimony", FED + "newsevents/testimony/powell20190226a.htm"),
    "ecb_mar": ("2019-03-07", "ECB decision", "https://www.ecb.europa.eu/press/pr/date/2019/html/ecb.mp190307~7d8a9d2665.en.html"),
    "powell_mar": ("2019-03-08", "Powell at Stanford", FED + "newsevents/speech/powell20190308a.htm"),
    "fomc_mar": ("2019-03-20", "FOMC statement", _st("20190320")),
    "norm_mar": ("2019-03-20", "FOMC plan for ending the runoff", _no("20190320")),
    "press_mar": ("2019-03-20", "Powell press conference", _pc("20190320")),
    "dots_mar": ("2019-03-20", "FOMC projections", _pr("20190320")),
    "min_mar": ("2019-04-10", "FOMC minutes, March", _mi("20190320")),
    "logan_apr": ("2019-04-17", "Logan speech", NYF + "newsevents/speeches/2019/log190417"),
    "tsy_apr": ("2019-04-29", "Treasury borrowing estimates", TSY + "sm672"),
    "fomc_may": ("2019-05-01", "FOMC statement", _st("20190501")),
    "note_may": ("2019-05-01", "Fed implementation note", _im("20190501")),
    "press_may": ("2019-05-01", "Powell press conference", _pc("20190501")),
    "ref_may": ("2019-05-01", "Treasury refunding statement", TSY + "sm677"),
    "tariff_may": ("2019-05-09", "Federal Register, tariff increase on Chinese goods", "https://www.federalregister.gov/documents/2019/05/09/2019-09681/notice-of-modification-of-section-301-action-chinas-acts-policies-and-practices-related-to"),
    "min_may": ("2019-05-22", "FOMC minutes, May", _mi("20190501")),
    "powell_jun": ("2019-06-04", "Powell in Chicago", FED + "newsevents/speech/powell20190604a.htm"),
    "fomc_jun": ("2019-06-19", "FOMC statement", _st("20190619")),
    "press_jun": ("2019-06-19", "Powell press conference", _pc("20190619")),
    "dots_jun": ("2019-06-19", "FOMC projections", _pr("20190619")),
    "min_jun": ("2019-07-10", "FOMC minutes, June", _mi("20190619")),
    "powell_jul": ("2019-07-10", "Powell testimony", FED + "newsevents/testimony/powell20190710a.htm"),
    "mnuchin": ("2019-07-12", "Mnuchin letter to Congress", "https://home.treasury.gov/system/files/136/DL%20Letter%20to%20Congress%202019_07_12%20Pelosi.pdf"),
    "ecb_jul": ("2019-07-25", "ECB decision", "https://www.ecb.europa.eu/press/pr/date/2019/html/ecb.mp190725~52d3766c9e.en.html"),
    "tsy_jul": ("2019-07-29", "Treasury borrowing estimates", TSY + "sm743"),
    "fomc_jul": ("2019-07-31", "FOMC statement", _st("20190731")),
    "note_jul": ("2019-07-31", "Fed implementation note", _im("20190731")),
    "press_jul": ("2019-07-31", "Powell press conference", _pc("20190731")),
    "ref_jul": ("2019-07-31", "Treasury refunding statement", TSY + "sm745"),
    "bba19": ("2019-08-02", "White House, Bipartisan Budget Act of 2019 signed", "https://trumpwhitehouse.archives.gov/briefings-statements/bill-announcement-45"),
    "tariff_aug": ("2019-08-13", "US Trade Representative on the new tariffs", "https://ustr.gov/about-us/policy-offices/press-office/press-releases/2019/august/ustr-announces-next-steps-proposed"),
    "min_jul": ("2019-08-21", "FOMC minutes, July", _mi("20190731")),
    "jh": ("2019-08-23", "Powell at Jackson Hole", FED + "newsevents/speech/powell20190823a.htm"),
    "ecb_sep": ("2019-09-12", "ECB decision", "https://www.ecb.europa.eu/press/pr/date/2019/html/ecb.mp190912~08de50b4d2.en.html"),
    "repo_17": ("2019-09-17", "New York Fed, first overnight repo operation", _op("190917")),
    "fomc_sep": ("2019-09-18", "FOMC statement", _st("20190918")),
    "note_sep": ("2019-09-18", "Fed implementation note", _im("20190918")),
    "press_sep": ("2019-09-18", "Powell press conference", _pc("20190918")),
    "dots_sep": ("2019-09-18", "FOMC projections", _pr("20190918")),
    "repo_20": ("2019-09-20", "New York Fed, repo schedule to 10 October", _op("190920")),
    "repo_oct4": ("2019-10-04", "New York Fed, repo schedule extended", _op("191004")),
    "powell_oct": ("2019-10-08", "Powell in Denver", FED + "newsevents/speech/powell20191008a.htm"),
    "min_sep": ("2019-10-09", "FOMC minutes, September", _mi("20190918")),
    "bills": ("2019-10-11", "FOMC statement on bill purchases and repo", FED + "newsevents/pressreleases/monetary20191011a.htm"),
    "bills_ny": ("2019-10-11", "New York Fed, $60bn of bills a month", _op("191011")),
    "repo_oct23": ("2019-10-23", "New York Fed, larger repo operations", _op("191023")),
    "tsy_oct": ("2019-10-28", "Treasury borrowing estimates", TSY + "sm808"),
    "fomc_oct": ("2019-10-30", "FOMC statement", _st("20191030")),
    "note_oct": ("2019-10-30", "Fed implementation note", _im("20191030")),
    "press_oct": ("2019-10-30", "Powell press conference", _pc("20191030")),
    "ref_oct": ("2019-10-30", "Treasury refunding statement", TSY + "sm810"),
    "logan_nov": ("2019-11-04", "Logan speech", NYF + "newsevents/speeches/2019/log191104"),
    "powell_nov": ("2019-11-13", "Powell testimony", FED + "newsevents/testimony/powell20191113a.htm"),
    "repo_nov14": ("2019-11-14", "New York Fed, repo over year-end", _op("191114")),
    "min_oct": ("2019-11-20", "FOMC minutes, October", _mi("20191030")),
    "fomc_dec": ("2019-12-11", "FOMC statement", _st("20191211")),
    "press_dec": ("2019-12-11", "Powell press conference", _pc("20191211")),
    "dots_dec": ("2019-12-11", "FOMC projections", _pr("20191211")),
    "repo_dec12": ("2019-12-12", "New York Fed, repo schedule for the turn of the year", _op("191212")),
    "phase1": ("2019-12-13", "US Trade Representative, phase one agreement", "https://ustr.gov/about-us/policy-offices/press-office/press-releases/2019/december/united-states-and-china-reach"),
}

# Treasury's assumed end-of-quarter cash balance: (published, quarter-end, $bn)
CASH_TARGETS = [
    ("2018-10-29", "2018-12-31", 410), ("2018-10-29", "2019-03-31", 320), ("2019-01-28", "2019-03-31", 320), ("2019-01-28", "2019-06-30", 300),
    ("2019-04-29", "2019-06-30", 270), ("2019-04-29", "2019-09-30", 85), ("2019-07-29", "2019-09-30", 350), ("2019-07-29", "2019-12-31", 410),
    ("2019-10-28", "2019-12-31", 410), ("2019-10-28", "2020-03-31", 400)]
# (published, from, $bn a month): runoff caps; negative from October, when the Fed starts to buy bills
CAPS = [("2017-06-14", "2018-10-01", 50), ("2019-03-20", "2019-05-01", 35), ("2019-03-20", "2019-10-01", 0), ("2019-07-31", "2019-08-01", 0),
        ("2019-10-11", "2019-10-15", -60)]
# first-published figures (ALFRED vintages): headline and core PCE inflation, % y/y, and the month they refer to.
# The shutdown of January 2019 delayed the reports for December to February.
PCE = [("2018-12-21", ("1.8", "1.9", "November")), ("2019-03-01", ("1.7", "1.9", "December")), ("2019-03-29", ("1.4", "1.8", "January")),
       ("2019-04-29", ("1.5", "1.6", "March")), ("2019-05-31", ("1.5", "1.6", "April")), ("2019-06-28", ("1.5", "1.6", "May")),
       ("2019-07-30", ("1.4", "1.6", "June")), ("2019-08-30", ("1.4", "1.6", "July")), ("2019-09-27", ("1.4", "1.8", "August")),
       ("2019-10-31", ("1.3", "1.7", "September")), ("2019-11-27", ("1.3", "1.6", "October"))]
UNEMPLOYMENT = [("2018-12-07", "3.7"), ("2019-01-04", "3.9"), ("2019-02-01", "4.0"), ("2019-03-08", "3.8"), ("2019-05-03", "3.6"), ("2019-07-05", "3.7"),
                ("2019-10-04", "3.5"), ("2019-11-01", "3.6"), ("2019-12-06", "3.5")]

# ---------------------------------------------------------------------------------------------------------------
# Commentary blocks: for each slot, the newest version already published on the edition's date is used.
# ---------------------------------------------------------------------------------------------------------------
BLOCKS = {}

BLOCKS["policy_asof"] = [
    ("2018-12-19", "Policy facts are as of this edition: after the FOMC of 19 December 2018 and its rate rise."),
    ("2019-01-09", "Policy facts are as of this edition: after the FOMC of 19 December 2018, its minutes and Powell's remarks of 4 and 10 January."),
    ("2019-01-30", "Policy facts are as of this edition: after the 30 January FOMC, its statement on the balance sheet and Treasury's January refunding."),
    ("2019-02-20", "Policy facts are as of this edition: after the 30 January FOMC and its minutes."),
    ("2019-03-08", "Policy facts are as of this edition: after the 30 January FOMC, its minutes and Powell's speech of 8 March."),
    ("2019-03-20", "Policy facts are as of this edition: after the 20 March FOMC and its plan for ending the runoff."),
    ("2019-05-01", "Policy facts are as of this edition: after the 1 May FOMC and Treasury's May refunding."),
    ("2019-06-04", "Policy facts are as of this edition: after the 1 May FOMC, Treasury's May refunding and Powell's speech of 4 June."),
    ("2019-06-19", "Policy facts are as of this edition: after the 19 June FOMC."),
    ("2019-07-12", "Policy facts are as of this edition: after the 19 June FOMC, its minutes and Secretary Mnuchin's letter of 12 July."),
    ("2019-07-31", "Policy facts are as of this edition: after the 31 July FOMC, the first rate cut since 2008, and Treasury's July refunding."),
    ("2019-09-18", "Policy facts are as of this edition: after the 18 September FOMC and the start of repo operations."),
    ("2019-10-08", "Policy facts are as of this edition: after the 18 September FOMC, the start of repo operations and Powell's announcement of 8 October."),
    ("2019-10-11", "Policy facts are as of this edition: after the 11 October decision to buy Treasury bills."),
    ("2019-10-30", "Policy facts are as of this edition: after the 30 October FOMC and Treasury's October refunding."),
    ("2019-12-11", "Policy facts are as of this edition: after the 11 December FOMC and the repo schedule for the turn of the year."),
]

BLOCKS["fed"] = [
    ("2018-12-19", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. The caps stay at $30bn of Treasuries plus $20bn of mortgage bonds a month [[note_dec18]].",
                    "The last 13 weeks took {assets_13w_abs}. That is less than the caps allow, because mortgage paydowns stay below theirs.",
                    "Direction: a steady drain of about $40bn a month · the end point is undecided"]),
    ("2019-01-30", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. The last 13 weeks took {assets_13w_abs}.",
                    "The caps are unchanged, but the Fed is now <q>prepared to adjust any of the details</q> of the runoff [[norm_jan]], and Powell expects it to finish sooner, with a larger balance sheet, than earlier estimates said [[press_jan]].",
                    "Direction: still a drain of about $40bn a month · the end is being negotiated"]),
    ("2019-02-20", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. The last 13 weeks took {assets_13w_abs}.",
                    "Almost all officials want to announce before too long a plan to stop the runoff later this year [[min_jan]].",
                    "Direction: still a drain of about $40bn a month · an end date is likely to come this spring"]),
    ("2019-03-20", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. <b>The end now has a date.</b> The Treasury cap falls from $30bn to $15bn a month in May and the runoff stops at the end of September [[norm_mar]].",
                    "Powell expects a balance sheet a bit above $3.5tn at the end [[press_mar]]. From October mortgage paydowns go into Treasuries, up to $20bn a month.",
                    "Direction: a drain that slows in May and ends in September"]),
    ("2019-05-02", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. Since 2 May the Treasury cap is $15bn a month instead of $30bn [[norm_mar]].",
                    "Mortgage paydowns may leave up to the $20bn cap. Falling mortgage rates speed them up, so the caps are more likely to be filled than last year.",
                    "Direction: a slower drain of up to $35bn a month · it ends in September"]),
    ("2019-05-22", ["{assets_qt} lower than when runoff began on 4 October 2017: Treasuries down {treasuries_qt}, mortgage bonds down {mbs_qt}. Since 2 May the Treasury cap is $15bn a month instead of $30bn [[norm_mar]].",
                    "Falling mortgage rates speed up paydowns, which are projected to pass their $20bn cap this summer [[min_may]]; anything above it is reinvested.",
                    "Direction: a slower drain of up to $35bn a month · it ends in September"]),
    ("2019-07-31", ["<b>The runoff ended on 1 August, two months early</b> [[fomc_jul]]. It took {assets_qt} off the balance sheet from 4 October 2017 to now: {treasuries_qt} of Treasuries and {mbs_qt} of mortgage bonds.",
                    "Maturing Treasuries are now rolled over in full. Mortgage paydowns go into Treasuries, up to $20bn a month [[note_jul]]. Late settlements can still move the weekly number.",
                    "Direction: flat · the Fed neither drains nor adds"]),
    ("2019-09-18", ["{assets_2w} in two weeks, the first real rise since QE ended in 2014. <b>It is lending, not bond buying:</b> {repo} of repo loans to dealers are outstanding, after the New York Fed stepped into the repo market on 17 September [[repo_17]].",
                    "Overnight loans of at least $75bn a day and three two-week operations are scheduled to 10 October [[repo_20]]. Powell says the balance sheet may have to start growing again earlier than the Fed thought [[press_sep]].",
                    "Direction: adds liquidity while the loans are renewed · permanent growth is under discussion"]),
    ("2019-10-08", ["{assets_lo} above the low of 28 August, of which {repo} is repo loans to dealers. The schedule now runs into November [[repo_oct4]].",
                    "Powell said on 8 October that measures to add reserves for good will be announced soon: securities holdings will start to grow, and <q>that time is now upon us</q> [[powell_oct]].",
                    "Direction: adds liquidity now through loans, and soon through purchases"]),
    ("2019-10-11", ["{assets_lo} above the low of 28 August: {repo} of repo loans and {bills} of Treasury bills. <b>Since 15 October the Fed buys about $60bn of bills a month</b>, at least into the second quarter of 2020 [[bills_ny]].",
                    "Repo operations continue at least through January [[bills]]. The aim is reserves at or above the level of early September, about $1.45tn.",
                    "Direction: adds about $60bn a month · the loans on top come and go"]),
    ("2019-11-13", ["{assets_lo} above the low of 28 August: {repo} of repo loans and {bills} of Treasury bills. More than half of what the runoff took since October 2017 is still gone; the rest is back.",
                    "The Fed buys about $60bn of bills a month, at least into the second quarter of 2020, and lends in repo at least through January [[bills]]. More repo operations are set for the turn of the year [[repo_nov14]].",
                    "Direction: adds about $60bn a month, with extra loans over year-end"]),
    ("2019-12-12", ["{assets_lo} above the low of 28 August: {repo} of repo loans and {bills} of Treasury bills. That has undone more than half of the runoff.",
                    "For the turn of the year the New York Fed offers at least $150bn overnight on 31 December and 2 January, plus a $75bn operation agreed in advance and more term loans [[repo_dec12]]. Powell expects the loans to shrink gradually as bill purchases take over [[press_dec]].",
                    "Direction: a jump over year-end, part of it reversed in January · $60bn a month underneath"]),
]

BLOCKS["tga"] = [
    ("2018-12-27", ["Treasury's plan has cash at $320bn at end-March [[tsy_oct18]], against {tga} now, so it should be giving money back this quarter.",
                    "The debt limit is suspended through 1 March [[bba18]]. If it binds after that, cash falls further than the plan and is rebuilt later. New targets come on 28 January.",
                    "Direction: adds liquidity in the first quarter · a drain at the April tax date"]),
    ("2019-01-28", ["The new plan keeps $320bn for end-March and has $300bn for end-June [[tsy_jan]], against {tga} now.",
                    "The debt limit returns after 1 March. Treasury says it can keep a much higher balance than in earlier standoffs and need not cut bill sales as sharply [[ref_jan]]: the lift should be smaller than in early 2018.",
                    "Direction: adds liquidity into March · a drain at the April tax date"]),
    ("2019-02-28", ["Tax refunds have already taken the balance to {tga}, below the $320bn planned for end-March [[tsy_jan]]. The debt limit comes back into force this weekend; after that Treasury can keep paying only with extraordinary measures.",
                    "Individual taxes are due on 15 April, the biggest inflow of the year. The plan has $300bn at end-June.",
                    "Direction: near its low for the spring · drains into late April"]),
    ("2019-03-02", ["Tax refunds have taken the balance to {tga}, far below the $320bn planned for end-March [[tsy_jan]]. The debt limit has been back in force since 2 March, so Treasury relies on extraordinary measures.",
                    "Individual taxes are due on 15 April, the biggest inflow of the year. The plan has $300bn at end-June.",
                    "Direction: near its low for the spring · drains into late April"]),
    ("2019-03-20", ["New debt and taxes in mid-March lifted the balance to {tga}, close to where Treasury wants it: $320bn at end-March and $300bn at end-June [[tsy_jan]].",
                    "In between comes 15 April. Last year Treasury cash rose by $115bn in the two weeks around that date, and in 2017 by $152bn. New targets come on 29 April.",
                    "Direction: drains hard in the second half of April · gives most of it back by June"]),
    ("2019-04-01", ["The balance is {tga}, low again just ahead of the tax date. Treasury's plan has $300bn at end-June [[tsy_jan]].",
                    "Taxes are due on 15 April. Last year Treasury cash rose by $115bn in the two weeks around that date, and in 2017 by $152bn. New targets come on 29 April.",
                    "Direction: drains hard in the second half of April · gives most of it back by June"]),
    ("2019-04-18", ["The tax date did its work: {tga}, up {tga_2w_abs} in two weeks, the largest two-week rise since April 2015. Treasury's plan has $300bn at end-June [[tsy_jan]].",
                    "New borrowing estimates come on 29 April, and with them a view of how the debt limit shapes the summer.",
                    "Direction: at its seasonal peak · adds liquidity in May and June"]),
    ("2019-04-29", ["The new plan has $270bn at end-June and only $85bn at end-September [[tsy_apr]], because the debt limit is assumed to bind. Bill supply falls this quarter, and extraordinary measures run out some time in the second half of the year [[ref_may]].",
                    "That is borrowed liquidity. Treasury's own rule asks for at least $150bn, so a deal in Congress brings a fast rebuild.",
                    "Direction: adds liquidity into September · a sharp drain once the limit is raised"]),
    ("2019-06-18", ["The June tax date is past. As long as the debt limit binds, the plan has cash falling to $85bn by end-September [[tsy_apr]], against {tga} now.",
                    "Extraordinary measures run out some time in the second half of the year [[ref_may]]. New estimates come on 29 July.",
                    "Direction: adds liquidity all summer · a sharp drain once the limit is raised"]),
    ("2019-07-12", ["Secretary Mnuchin has told Congress that in one scenario Treasury runs out of cash in early September, and asks for a higher limit before the summer recess [[mnuchin]]. The balance is {tga}.",
                    "The plan of April has $85bn at end-September [[tsy_apr]]. It assumes no deal. New estimates come on 29 July.",
                    "Direction: adds liquidity until there is a deal · then a rebuild of $200bn or more"]),
    ("2019-07-29", ["<b>The target for end-September jumps from $85bn to $350bn</b>, with $410bn at end-December [[tsy_jul]]. It assumes that Congress suspends the debt limit; the House has already voted for it [[ref_jul]].",
                    "Treasury announces sizable increases in bill sales, on the scale of the summer of 2018 [[ref_jul]]. The balance is {tga}.",
                    "Direction: a heavy drain to end-September, and a further one by year-end"]),
    ("2019-08-02", ["The debt limit has been suspended since 2 August, through July 2021 [[bba19]]. Treasury can now rebuild its cash from {tga} to the $350bn it wants at end-September and $410bn at end-December [[tsy_jul]].",
                    "Bill sales rise sizably to pay for it [[ref_jul]]. Taxes on 16 September add to the inflow.",
                    "Direction: a heavy drain to end-September · little of it has happened yet"]),
    ("2019-09-17", ["The rebuild came in one go: taxes and new debt on 16 September took the balance to {tga}, {tga_2w_abs} more than two weeks ago. The plan has $350bn at end-September and $410bn at end-December [[tsy_jul]].",
                    "New targets come on 28 October.",
                    "Direction: a further drain into year-end, slower than in September"]),
    ("2019-10-01", ["The balance is {tga}. Treasury's plan has $410bn at end-December [[tsy_jul]], so it still has some way to rise.",
                    "New targets come on 28 October. The last tax date of the year is 16 December.",
                    "Direction: a moderate drain into year-end"]),
    ("2019-10-28", ["The new plan keeps $410bn for end-December and has $400bn for end-March 2020 [[tsy_oct]]. September ended at $382bn.",
                    "Bill supply rises through the end of November and then falls into year-end [[ref_oct]]. The last tax date of the year is 16 December.",
                    "Direction: a moderate drain into year-end · no large rebuild left"]),
    ("2019-12-17", ["The December tax date lifted the balance to {tga}. The plan has $410bn at end-December and $400bn at end-March [[tsy_oct]].",
                    "New targets come at the start of February.",
                    "Direction: roughly flat to end-March · the usual swings around tax dates"]),
]

BLOCKS["rrp"] = [
    ("2018-12-27", ["Year-end balances. Money funds parked {rrp} over the turn, far less than the $148bn of a year earlier; most of it leaves in the first days of January. The 13-week median is {rrp_med}.",
                    "Outside period-ends the facility is empty: bills and repo pay more.",
                    "Direction: a small add in early January · nothing left after that"]),
    ("2019-01-10", ["Empty again after year-end. The 13-week median is {rrp_med}.",
                    "It can only drain, for a few days around quarter-ends and tax dates. It no longer cushions anything: a rise in Treasury cash or a fall in Fed assets lands on bank reserves.",
                    "Direction: no upside left · brief drains that reverse within days"]),
    ("2019-04-18", ["Mostly empty, with short jumps around tax dates and period-ends: {rrp_left} now against a 13-week median of {rrp_med}.",
                    "Funds earn more in repo and bills. A jump here says that cash could not find a home for a day or two, not that liquidity has changed.",
                    "Direction: no upside left · brief drains that reverse within days"]),
    ("2019-09-18", ["{rrp} is parked here, against a 13-week median of {rrp_med}. The problem is the opposite one now: too little cash in the repo market, not too much. The Fed lends there itself, and those loans are counted in its assets.",
                    "The rate on the facility was lowered to 1.70% on 18 September, 5bp under the bottom of the range [[note_sep]], which makes it even less attractive.",
                    "Direction: nothing to give · small jumps at period-ends"]),
    ("2019-12-01", ["{rrp} is parked here, against a 13-week median of {rrp_med}. Expect a jump over the year-end turn: funds that cannot place cash with dealers leave it at the Fed for a few days.",
                    "Last year the facility held $19bn on 2 January and $3bn a week later.",
                    "Direction: a short year-end drain, reversed in January"]),
]

BLOCKS["reserves"] = [
    ("2019-01-03", ["{res_pct} below the 2014 peak. <b>The turn of the year was rough:</b> SOFR was 3.00% on 31 December 2018 and 3.15% on 2 January, against 2.40% paid on reserves (IOER). Nothing like it had been seen since the rate was first published in April 2018.",
                    "Fed funds did not follow. They trade level with IOER ({ei}), so the squeeze was in repo, where dealers finance Treasuries, not between banks.",
                    "The trigger to watch: SOFR back near IOER within days, or not"]),
    ("2019-01-09", ["{res_pct} below the 2014 peak. The year-end squeeze has passed: SOFR is back within a few basis points of IOER and fed funds trade level with it.",
                    "The December minutes report that the median dealer now expects a higher level of reserves in the long run than before [[min_dec18]]. That argues for an earlier end to the runoff.",
                    "The trigger to watch: fed funds above IOER when no year-end is to blame"]),
    ("2019-01-30", ["{res_pct} below the 2014 peak. Fed funds trade level with IOER and SOFR averages {si} against it: calm.",
                    "The Fed has chosen a system with an <q>ample supply</q> of reserves for good [[norm_jan]]. What counts as ample is not known; Powell says estimates of demand are much higher than a year ago [[press_jan]].",
                    "The trigger to watch: fed funds above IOER outside month-ends"]),
    ("2019-03-20", ["{res_pct} below the 2014 peak. On 20 March fed funds traded above IOER for the first time in our data, by 1bp. SOFR averages {si}, with a jump at each month-end.",
                    "The Fed expects the average level of reserves to be still somewhat above what it needs when the runoff stops [[norm_mar]].",
                    "The trigger to watch: how far the gap opens when April's taxes take reserves out"]),
    ("2019-04-10", ["{res_pct} below the 2014 peak. Fed funds trade {ei_abs} above IOER and SOFR averages {si}.",
                    "The New York desk expects tax flows to take reserves to a new low of about $1.4tn by early May [[min_mar]].",
                    "The trigger to watch: how far the gap opens when April's taxes take reserves out"]),
    ("2019-04-18", ["{res_pct} below the 2014 peak and {reserves_2w_abs} lower in two weeks: the lowest since October 2012. Fed funds are at {effr}, 4bp above IOER, and rising with each step down in reserves.",
                    "Lorie Logan of the New York Fed puts the lowest level banks say they are comfortable with at $800–900bn for the whole system [[logan_apr]]. The money market is reacting at {reserves}.",
                    "The trigger to watch: whether the gap closes again as Treasury spends"]),
    ("2019-05-01", ["{res_pct} below the 2014 peak. Fed funds had climbed to 2.45%, so the Fed cut IOER by 5bp to 2.35% on 1 May, 15bp below the top of its range [[note_may]]. The gap has averaged {ei} over the last ten days.",
                    "SOFR jumped to 2.76% on 30 April, 36bp above IOER. Month-ends are getting harder, not easier.",
                    "The trigger to watch: fed funds climbing again under the new setting"]),
    ("2019-06-06", ["{res_pct} below the 2014 peak. As Treasury spent its tax cash the pressure eased: fed funds average {ei} against IOER and SOFR {si}.",
                    "That shows how closely money rates now follow Treasury's account. What it gives in May it can take back in autumn.",
                    "The trigger to watch: the next rise in Treasury cash"]),
    ("2019-06-18", ["{res_pct} below the 2014 peak and {reserves_2w_abs} lower in two weeks. Money rates took the June tax date calmly: fed funds average {ei} against IOER and SOFR {si}.",
                    "In April a larger inflow of taxes pushed the gap up. Money rates now follow Treasury's account closely, in both directions.",
                    "The trigger to watch: quarter-end, and then the debt-limit deal"]),
    ("2019-06-28", ["{res_pct} below the 2014 peak. Fed funds average {ei} against IOER and SOFR {si}, the widest since May, although Treasury cash has been falling. That is new.",
                    "Quarter-end explains part of it: SOFR was 2.50% on 28 June. It was still 2.56% on 3 July, 21bp above IOER, and quarter-end was over by then.",
                    "The trigger to watch: SOFR on days without a calendar excuse"]),
    ("2019-07-10", ["{res_pct} below the 2014 peak. Fed funds average {ei} against IOER, the most in our data, and SOFR {si}, although Treasury cash has been falling. That is new.",
                    "The June minutes link higher repo rates at month-ends and auction settlements to the Treasuries dealers have to finance, and record a first discussion of a standing repo facility [[min_jun]].",
                    "The trigger to watch: SOFR on days without a calendar excuse"]),
    ("2019-07-31", ["{res_pct} below the 2014 peak. The Fed cut IOER with its range, to 2.10% from 1 August [[note_jul]]. Fed funds average {ei_abs} above it.",
                    "The runoff no longer takes reserves out. Treasury does: the plan for end-September means about {f_tga} less for banks [[tsy_jul]].",
                    "The trigger to watch: 16 September, when taxes and bond settlements fall on one day"]),
    ("2019-08-21", ["{res_pct} below the 2014 peak. Fed funds average {ei_abs} above IOER, SOFR {si}: calm, for now.",
                    "The July minutes say reserves should <q>decline appreciably</q> over the coming months as Treasury refills its account [[min_jul]]. At $1.46tn in early May fed funds were already 5bp above IOER.",
                    "The trigger to watch: 16 September, when taxes and bond settlements fall on one day"]),
    ("2019-09-18", ["{res_pct} below the 2014 peak. <b>The shortage is here.</b> On 17 September SOFR was 5.25% and fed funds 2.30%, above the top of the range. Reserves stood at $1.385tn a day later, the lowest in our data, which go back to June 2012.",
                    "The Fed lends {repo} in repo and cut IOER by 30bp to 1.80%, 20bp below the top of the range [[note_sep]]. SOFR was 2.01% on Wednesday.",
                    "The trigger to watch: quarter-end on Monday, and what happens after the loans expire on 10 October"]),
    ("2019-10-08", ["{res_pct} below the 2014 peak and {reserves_2w_abs} higher in two weeks, most of it Fed loans. Fed funds average {ei_abs} above IOER, SOFR {si}: calmer, on support.",
                    "Powell's conclusion: without enough reserves even routine flows can move money rates a lot [[powell_oct]]. So the level the Fed called ample was not.",
                    "The trigger to watch: the size of the repo operations. While dealers take more, the shortage is not over"]),
    ("2019-10-17", ["{res_pct} below the 2014 peak, because Treasury took more in the last two weeks than the Fed added. Fed funds average {ei_abs} above IOER and SOFR {si}; it was 2.05% on 16 October.",
                    "The Fed now has a floor in mind: reserves at or above early September's level [[bills]], about $1.45tn. Today's {reserves} is right at it.",
                    "The trigger to watch: the size of the repo operations and the next tax date"]),
    ("2019-10-30", ["{res_pct} below the 2014 peak. IOER is 1.55% since 31 October [[note_oct]]. Fed funds average {ei} against it and SOFR {si}: the pressure is easing as reserves rise.",
                    "Powell gave the floor as something like $1.45tn <q>or a little higher</q> [[press_oct]]. There is now some room above it.",
                    "The trigger to watch: year-end, when banks shrink their repo books"]),
    ("2019-11-14", ["{res_pct} below the 2014 peak. Fed funds are back level with IOER ({ei}), where they traded until March, and SOFR averages {si}.",
                    "The New York desk still expects pressure at year-end and has added repo operations that run past it [[repo_nov14]] [[min_oct]].",
                    "The trigger to watch: repo rates for the turn of the year"]),
    ("2019-12-12", ["{res_pct} below the 2014 peak, but {reserves_13w_abs} higher in 13 weeks. Fed funds trade level with IOER ({ei}) and SOFR averages {si}, even after the 16 December tax date.",
                    "The Fed has lined up several hundred billion dollars of loans for the turn of the year [[repo_dec12]], so that the last one, with SOFR at 3.15%, is not repeated.",
                    "The trigger to watch: SOFR on 31 December and 2 January"]),
]

BLOCKS["con_note"] = [
    ("2018-12-19", "Fed securities added until QE ended in October 2014, were flat for three years, and have been shrinking since runoff began in October 2017."),
    ("2019-08-01", "Fed securities added until QE ended in October 2014, were flat for three years, and shrank from October 2017 until runoff ended on 1 August 2019."),
    ("2019-09-18", "Fed securities added until QE ended in October 2014, were flat for three years, and shrank from October 2017 until runoff ended on 1 August 2019. Since 17 September other Fed assets grow through repo loans."),
    ("2019-10-15", "Fed securities added until QE ended in October 2014, were flat for three years, and shrank from October 2017 until August 2019. Since mid-September repo loans add to other Fed assets, and since 15 October bill purchases add to securities."),
]
BLOCKS["plumbing"] = [
    ("2018-12-19", "The ON RRP has been close to empty since spring 2018. A rise in Treasury cash or a fall in Fed assets therefore comes straight out of bank reserves, one for one."),
    ("2019-09-18", "The ON RRP is empty, so a rise in Treasury cash comes straight out of bank reserves. Since 17 September the Fed works against that by lending to dealers in repo, which puts reserves back."),
]

BLOCKS["anytime"] = [
    ("2018-12-19", ["The Fed changes its mind on the runoff", "Powell ruled it out on 19 December 2018 [[press_dec18]]. It remains the one catalyst for a durable UP regime.", "▲"]),
    ("2019-01-04", ["The Fed puts a change to the runoff in writing", "Powell has opened the door [[powell_jan4]]. A date for the end would be the catalyst for a durable UP regime.", "▲"]),
    ("2019-01-30", ["The Fed announces when the runoff ends", "It is evaluating the timing now [[press_jan]]. The earlier the date and the larger the balance sheet, the better for liquidity.", "▲"]),
    ("2019-03-20", ["Congress raises or suspends the debt limit", "Treasury refills its account within weeks: the fastest drain on this page.", "▼"]),
    ("2019-08-02", ["Bill sales come faster than money funds can take them", "Dealers then have to finance Treasuries in repo, and repo rates jump, as they do at month-ends [[min_jun]].", "▼"]),
    ("2019-09-18", ["The Fed decides to let its balance sheet grow again", "Powell said on 18 September that it may be needed earlier than thought [[press_sep]].", "▲"]),
    ("2019-10-11", ["Banks do not lend their reserves on at the turn of the year", "Repo rates would jump and the Fed would have to lend more.", "↕"]),
]

BLOCKS["stance_h"] = [
    ("2018-12-19", "Stance today: fewer hikes ahead, runoff on automatic pilot"),
    ("2019-01-04", "Stance today: patient on rates, and the automatic pilot can be switched off"),
    ("2019-01-30", "Stance today: rates on hold, runoff to end sooner than planned"),
    ("2019-03-20", "Stance today: no hikes this year, runoff ends in September"),
    ("2019-06-04", "Stance today: ready to act, runoff still running to September"),
    ("2019-07-31", "Stance today: cutting rates, runoff over"),
    ("2019-09-18", "Stance today: cutting rates, and lending to keep money markets working"),
    ("2019-10-11", "Stance today: buying bills to rebuild reserves, and calling it technical"),
    ("2019-10-30", "Stance today: rates in a good place, balance sheet growing"),
]
BLOCKS["stance1"] = [
    ("2018-12-19", "Fed assets held near $4.4–4.5tn from the end of QE in October 2014 until runoff began in October 2017. They are {assets3} now, {assets_qt} below the level of 4 October 2017."),
    ("2019-08-01", "Fed assets held near $4.4–4.5tn from the end of QE in October 2014 until runoff began in October 2017. The runoff stopped on 1 August. Assets are {assets3} now, {assets_qt} below the level of 4 October 2017."),
    ("2019-09-18", "Fed assets fell from about $4.5tn in October 2017 to $3.76tn on 28 August 2019. They are {assets3} now, {assets_lo} above that low."),
]
BLOCKS["stance2"] = [
    ("2018-12-19", "On 19 December 2018 the Fed raised its range to 2.25–2.50% and cut its 2019 outlook from three hikes to two [[dots_dec18]]. On the balance sheet it gave nothing: the runoff <q>has been smooth and has served its purpose. And I don't see us changing that</q> [[press_dec18]]."),
    ("2019-01-10", "Two weeks after calling the runoff automatic, Powell said on 4 January that the Fed would change any part of its plans, the balance sheet included, if it got in the way of its goals [[powell_jan4]]. On 10 January he added that the balance sheet will be <q>substantially smaller than it is now</q>, but nowhere near what it was before the crisis [[powell_jan10]]. The range is 2.25–2.50%."),
    ("2019-01-30", "On 30 January the Fed held its range at 2.25–2.50%, promised to be patient and dropped the talk of further increases [[fomc_jan]]. In a second statement it chose to keep a system with ample reserves and said it is <q>prepared to adjust any of the details</q> of the runoff [[norm_jan]]."),
    ("2019-02-26", "The Fed held its range at 2.25–2.50% on 30 January and promised patience [[fomc_jan]]. Powell told Congress on 26 February that, with the operating system chosen, the Committee can now evaluate the timing for the end of the runoff [[powell_feb]]."),
    ("2019-03-08", "The Fed held its range at 2.25–2.50% on 30 January and promised patience [[fomc_jan]]. On 8 March Powell said officials are well along in their discussion of a plan to end the runoff later this year [[powell_mar]]."),
    ("2019-03-20", "On 20 March the Fed held at 2.25–2.50%; the median official now sees no hike this year, down from two in December [[dots_mar]]. It also published the end of the runoff: a lower Treasury cap from May, a full stop at the end of September [[norm_mar]]."),
    ("2019-05-01", "The Fed held at 2.25–2.50% on 1 May. Powell sees no strong case for moving in either direction and puts part of the low inflation down to transitory factors [[press_may]]. The cut in the rate on reserves the same day is technical [[note_may]]."),
    ("2019-06-04", "The range is 2.25–2.50%. On 4 June Powell said the Fed is watching the trade disputes closely and <q>will act as appropriate to sustain the expansion</q> [[powell_jun]]. A month earlier he had seen no strong case for a move in either direction [[press_may]]."),
    ("2019-06-19", "The Fed held at 2.25–2.50% on 19 June but dropped “patient” [[fomc_jun]]. James Bullard voted for a cut, and eight of 17 officials expect at least one this year [[dots_jun]]. On the runoff Powell said it is close to its end anyway, and that the balance sheet can be adjusted if needed [[press_jun]]."),
    ("2019-07-10", "The range is 2.25–2.50%. Powell told Congress on 10 July that many officials saw a stronger case for a somewhat easier policy, and that uncertainty has weighed on the outlook since [[powell_jul]]. The market expects a cut on 31 July; the minutes say nothing about ending the runoff earlier [[min_jun]]."),
    ("2019-07-31", "On 31 July the Fed cut its range to 2.00–2.25%, the first cut since 2008, and ended the runoff two months early [[fomc_jul]]. Powell called the cut a <q>midcycle adjustment</q> and the end of the runoff a matter of simplicity and consistency [[press_jul]]. Two officials voted against."),
    ("2019-08-23", "The Fed cut its range to 2.00–2.25% on 31 July and ended the runoff [[fomc_jul]]. At Jackson Hole Powell repeated that it <q>will act as appropriate</q>, without a commitment for September [[jh]]."),
    ("2019-09-18", "On 18 September the Fed cut its range to 1.75–2.00% [[fomc_sep]]. Three officials voted against, one of them for a bigger cut. On repo Powell said the jump in rates has no implications for the economy or for policy, but that it is <q>certainly possible</q> that the balance sheet has to start growing again earlier than thought [[press_sep]]."),
    ("2019-10-08", "The Fed cut its range to 1.75–2.00% on 18 September [[fomc_sep]]. On 8 October Powell announced that securities holdings will start to grow again to add reserves, which <q>should in no way be confused</q> with the large-scale purchases after the crisis [[powell_oct]]."),
    ("2019-10-11", "On 11 October, between meetings, the Fed decided to buy Treasury bills at least into the second quarter of 2020 and to keep lending in repo at least through January [[bills]]. It calls this purely technical and no change in the stance of policy. The range is 1.75–2.00% since 19 September."),
    ("2019-10-30", "On 30 October the Fed cut its range to 1.50–1.75%, the third cut in a row [[fomc_oct]]. Powell says policy is in a good place and would change only after a <q>material reassessment</q> of the outlook [[press_oct]]. Two officials voted against."),
    ("2019-11-13", "The range is 1.50–1.75% after the third cut on 30 October [[fomc_oct]]. Powell told Congress on 13 November that this is likely to stay appropriate, and that bill purchases and repo loans are <q>purely technical</q> [[powell_nov]]."),
    ("2019-12-11", "The Fed held at 1.50–1.75% on 11 December without dissent and calls the present stance appropriate [[fomc_dec]]. The median official sees no change in 2020 [[dots_dec]]. Powell would want to see inflation rise clearly and stay there before raising rates [[press_dec]]."),
]
BLOCKS["stance3"] = [
    ("2018-12-19", "Behind that, a debate has started on how many reserves the system needs. <b>So the official line is no change. Until the line moves, the drain is the base case.</b>"),
    ("2019-01-10", "<b>So the line has moved, but only in words.</b> The caps are the same, and Powell still sees a much smaller balance sheet at the end. The FOMC of 30 January is the first chance to put it in writing."),
    ("2019-01-30", "The runoff itself is unchanged for now. Powell says it will finish sooner and with a larger balance sheet than earlier estimates [[press_jan]]. <b>The bias has turned: the question is no longer whether the runoff ends early, but when.</b>"),
    ("2019-02-20", "Almost all officials want to announce before too long a plan to stop later this year [[min_jan]]. <b>The bias has turned: the drain has months left, not years.</b>"),
    ("2019-03-20", "After September the Fed plans to hold its securities flat while currency and other liabilities grow and slowly push reserves lower, and only then to let the balance sheet grow again [[norm_mar]]. <b>The bias: a slower drain, then a long plateau. No new purchases are planned.</b>"),
    ("2019-07-31", "The next step in the plan of March is a plateau: securities flat, reserves slowly lower, and growth only once reserves have reached the level the Fed needs [[norm_mar]]. <b>The bias: no more drain from the Fed, and no add either. From here Treasury decides.</b>"),
    ("2019-09-18", "The minimum level of reserves was supposed to be found slowly. The market found it in a day. <b>The bias: the plateau is over almost before it began. The next decision is how much to buy, not whether.</b> No decision has been taken."),
    ("2019-10-08", "The September minutes show the preparation: officials want to discuss the right level of reserves soon, and some a standing repo facility [[min_sep]]. <b>The bias is to add. The size, the start and the assets are still to be announced.</b>"),
    ("2019-10-11", "The New York Fed buys about $60bn a month to begin with [[bills_ny]]. Two months of that put back what the runoff took in three. <b>Whatever it is called, the sign has changed: the Fed is now a source of liquidity.</b>"),
    ("2019-11-20", "The October minutes show no decision on a standing repo facility and a plan to let purchases replace the loans over time [[min_oct]]. <b>The bias is to add at $60bn a month at least into the second quarter of 2020, and to keep money rates quiet over year-end.</b>"),
    ("2019-12-11", "Powell expects repo loans to shrink gradually after year-end as bill purchases lift reserves, and would be ready to buy other short-term Treasuries if needed [[press_dec]]. <b>The bias is to add into the second quarter of 2020. The open question is what happens when the purchases slow down.</b>"),
]

_rn = "PCE inflation was {pce} in {pce_m} ({core} core) and unemployment {urate}. On {mkt} the 10-year yield was {y10} ({y10_13w} in 13 weeks) and the 2-year {y2}, a gap of {curve}."
BLOCKS["rate_note"] = [
    ("2018-12-19", "The range has been 2.25–2.50% since 20 December 2018; the median official sees 2.9% at the end of 2019, two more hikes [[dots_dec18]]. " + _rn),
    ("2019-03-20", "The range has been 2.25–2.50% since 20 December 2018; the median official sees no change this year and one hike in 2020 [[dots_mar]]. " + _rn),
    ("2019-06-19", "The range has been 2.25–2.50% since 20 December 2018; the median official sees no change this year and 2.1% at the end of 2020 [[dots_jun]]. " + _rn),
    ("2019-07-31", "The Fed cut its range to 2.00–2.25% on 31 July, in force since 1 August. The projections of June had no cut this year at the median and 2.1% at the end of 2020 [[dots_jun]]. " + _rn),
    ("2019-09-18", "The range has been 1.75–2.00% since 19 September; the median official sees no further cut this year or next, but seven of 17 see one more this year [[dots_sep]]. " + _rn),
    ("2019-10-30", "The range has been 1.50–1.75% since 31 October. September's median projection had 1.9% at the end of this year [[dots_sep]], so the Fed has already gone further. " + _rn),
    ("2019-12-11", "The range has been 1.50–1.75% since 31 October; the median official sees 1.6% at the end of 2020, no change, and 1.9% a year later [[dots_dec]]. " + _rn),
]

BLOCKS["ch1"] = [
    ("2018-12-19", "<b>Rates and runoff are on separate tracks, and that is the problem.</b> The Fed took a hike out of 2019 [[dots_dec18]] and left the runoff alone [[press_dec18]]. A softer rate path does not stop the drain."),
    ("2019-01-10", "<b>Rates and runoff may no longer be on separate tracks.</b> Powell now says the balance sheet can be adjusted too [[powell_jan4]]. The caps have not changed, so for the moment a softer rate path still does not stop the drain."),
    ("2019-01-30", "<b>Rates and runoff have started to move together.</b> The Fed became patient on rates and flexible on the balance sheet in the same hour [[fomc_jan]] [[norm_jan]]. What it does with one now says something about the other."),
    ("2019-03-20", "<b>Rates and runoff now have the same direction.</b> No hikes this year [[dots_mar]] and an end to runoff in September [[norm_mar]]. Powell insists the balance sheet is not a tool of monetary policy; the market reads both as easier."),
    ("2019-06-04", "<b>If the Fed cuts, the runoff looks odd.</b> Easing with one hand and draining with the other is hard to explain. A rate cut before September would raise the odds of an earlier stop."),
    ("2019-07-31", "<b>Rates pulled the runoff to an end.</b> The Fed stopped it two months early for consistency with the cut [[press_jul]]. The amount is small; the lesson is that in an easing cycle the balance sheet does not shrink."),
    ("2019-09-18", "<b>Plumbing now drives the balance sheet, not rates.</b> The Fed lends because repo rates left the range, and it would have had to do so without a rate cut. Growth of the balance sheet will be decided by money markets, not by the economy."),
    ("2019-10-11", "<b>A rate cut and a bill purchase are different things.</b> The Fed says the purchases do not change the stance of policy [[bills]]. For this page the label does not matter: each bill it buys puts reserves into the system."),
]
BLOCKS["ch2"] = [
    ("2018-12-19", "<b>Runoff hands the bond market more to absorb.</b> Treasury plans $356bn of net borrowing this quarter [[tsy_oct18]], with the Fed letting up to $50bn a month go. The 10-year yield has moved {y10_13w} in 13 weeks: fear of a slowdown outweighs supply."),
    ("2019-01-28", "<b>Runoff hands the bond market more to absorb.</b> Treasury plans $365bn of net borrowing this quarter and $83bn next [[tsy_jan]]. The 10-year yield has moved {y10_13w} in 13 weeks: a patient Fed outweighs supply."),
    ("2019-04-01", "<b>Supply eases this quarter.</b> Treasury's January plan has only $83bn of net borrowing [[tsy_jan]], and from May the Fed lets fewer Treasuries go. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2019-04-29", "<b>The debt limit keeps supply down.</b> Treasury plans $30bn of net borrowing this quarter and $160bn next [[tsy_apr]], and bill supply falls [[ref_may]]. That holds yields down now and stores up supply for later. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2019-07-01", "<b>The debt limit keeps supply down.</b> Treasury's April plan has $160bn of net borrowing this quarter [[tsy_apr]], on the assumption that the limit still binds. A deal means more bills at once. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2019-07-29", "<b>Supply is back.</b> Treasury plans $433bn of net borrowing this quarter and $381bn next [[tsy_jul]], more than twice what it had planned for this quarter in April. It comes mostly in bills, which compete with repo and deposits for the same cash. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2019-10-01", "<b>Supply stays heavy.</b> Treasury's July plan has $381bn of net borrowing this quarter after $433bn in the last one [[tsy_jul]]. Dealers have to finance what they cannot sell at once, in the repo market that broke in September. The 10-year yield has moved {y10_13w} in 13 weeks."),
    ("2019-10-28", "<b>The Fed now takes part of the supply.</b> Treasury plans $352bn of net borrowing this quarter and $389bn next [[tsy_oct]]; the Fed buys about $60bn of bills a month [[bills_ny]]. The 10-year yield has moved {y10_13w} in 13 weeks."),
]
BLOCKS["ch3"] = [
    ("2018-12-19", "<b>Mortgage rates set the pace of part of the runoff.</b> Paydowns run below their $20bn cap, so the real drain is about $40bn a month. If mortgage rates fall further, homeowners refinance and the runoff speeds up."),
    ("2019-05-22", "<b>Lower mortgage rates speed up the runoff, up to a limit.</b> Paydowns are projected to pass the $20bn cap this summer [[min_may]]. Above it the Fed reinvests, so the full $35bn a month of the new caps is likely to be used."),
    ("2019-08-01", "<b>Mortgage rates no longer change the size of the balance sheet.</b> Whatever homeowners pay back is reinvested, up to $20bn a month in Treasuries [[note_jul]]. It changes what the Fed holds, not how much."),
]
BLOCKS["ch4"] = [
    ("2018-12-19", "<b>Bills have emptied the ON RRP.</b> With {rrp_left} left there is no idle cash to draw on: new bills are paid for out of bank deposits and reserves."),
    ("2019-07-31", "<b>Bills compete with repo for the same cash.</b> With the ON RRP empty, money funds that buy the new bills lend less to dealers, who then need more funding for more Treasuries [[min_jun]]. That is how a rebuild of Treasury cash turns into higher repo rates."),
    ("2019-10-11", "<b>Bill purchases run the chain backwards.</b> The Fed takes bills out of the market and pays with reserves. Money funds that would have bought them have more to lend in repo."),
]
BLOCKS["ch5"] = [
    ("2018-12-19", "<b>Treasury cash is the counterweight this quarter.</b> The plan goes from $410bn at end-December to $320bn at end-March [[tsy_oct18]]. That gives back part of what the runoff takes."),
    ("2019-01-28", "<b>Treasury cash is the counterweight this quarter.</b> The plan has $320bn at end-March and $300bn at end-June [[tsy_jan]]. In between, the April tax date can take $100bn or more for a few weeks."),
    ("2019-04-29", "<b>The debt limit turns Treasury cash into a loan to the market.</b> The plan goes from $270bn at end-June to $85bn at end-September [[tsy_apr]]. Every dollar comes back out when the limit is raised, and usually faster than it went in."),
    ("2019-07-29", "<b>The loan is called in.</b> With the debt limit out of the way Treasury wants $350bn at end-September and $410bn at end-December [[tsy_jul]]. More cash at the Fed is less in the market, one for one."),
    ("2019-10-28", "<b>Treasury cash is close to where it is meant to be.</b> The plan has $410bn at end-December and $400bn at end-March [[tsy_oct]]. The large swings of the debt-limit year should be over; tax dates remain."),
]
BLOCKS["ch6"] = [
    ("2018-12-19", "<b>Funding rates are the tripwire, and it has been touched.</b> Fed funds trade level with the rate on reserves and SOFR averages {si} against it. The Fed blames bills [[press_dec18]]. If the pressure outlasts the year-end, the end of runoff comes into view."),
    ("2019-01-10", "<b>Funding rates are the tripwire.</b> They have calmed since year-end: SOFR averages {si} against the rate on reserves, fed funds {ei}. The next test is the April tax date."),
    ("2019-04-10", "<b>Funding rates are the tripwire, and they are moving.</b> Fed funds average {ei_abs} above the rate on reserves, after trading level with it all winter. The Fed can lower that rate, but it cannot add reserves by doing so."),
    ("2019-08-01", "<b>Funding rates are the tripwire.</b> Fed funds average {ei_abs} above the rate on reserves and SOFR {si}. If the rebuild of Treasury cash pushes them to the top of the range, the Fed has to add reserves, and the plateau is over."),
    ("2019-09-18", "<b>The tripwire went off.</b> Repo rates of more than 5% forced the Fed to lend within hours [[repo_17]]. From here the size of its loans is the measure: {repo} outstanding now."),
    ("2019-10-30", "<b>Funding rates are quiet again, on support.</b> Fed funds average {ei} against the rate on reserves and SOFR {si}, with {repo} of repo loans outstanding. The test is whether they stay quiet when the loans shrink."),
]

BLOCKS["views_sub"] = [("2018-12-19", 'Only pieces dated on or before {pub}. Each item carries a tag for how solid it is: <span class="tag2 o">Official</span> is a named Fed or Treasury source, <span class="tag2">Original note</span> was read at source, <span class="tag2">Reported</span> reached us through press reports, <span class="tag2 r">Unconfirmed</span> is speculation or rumour. The arrow is the direction for liquidity if the view is right.')]

BLOCKS["mind"] = [
    ("2018-12-19", "<b>Mind the first of March.</b> The debt limit is suspended through that day [[bba18]]. As in early 2018, a binding limit makes Treasury run down its cash: borrowed liquidity, paid back when the limit is lifted."),
    ("2019-01-30", "<b>Mind the difference between the words and the flows.</b> The Fed has changed its language; it still takes about $40bn a month out. Until the runoff has an end date, a rally on the words can run ahead of the money."),
    ("2019-02-28", "<b>Mind April.</b> Taxes are due on the 15th. Treasury cash is low now and will be high then, so the weekly numbers will swing by $100bn or more. Decide your size before, not in the middle of it."),
    ("2019-04-18", "<b>Mind the season.</b> The low after the April tax date is usually the low of the spring. Do not sell what you want to keep because of one very bad liquidity print."),
    ("2019-04-29", "<b>Mind what is borrowed.</b> The lift that comes from Treasury running its cash down to $85bn [[tsy_apr]] is paid back after a debt-limit deal. If markets rally on it over the summer, plan to be smaller before the deal, not after it."),
    ("2019-07-29", "<b>Mind September.</b> Treasury wants $350bn by the end of it [[tsy_jul]], and taxes are due on the 16th. That is the heaviest stretch of scheduled drain this year; do not enter it with more risk than you want to hold through a squeeze."),
    ("2019-09-18", "<b>Mind what is a loan.</b> {repo} of the rise in Fed assets is repo and has to be renewed every day or every two weeks. It keeps the market working. It is not yet the start of a new trend."),
    ("2019-10-11", "<b>Mind the difference between the loans and the bills.</b> Bill purchases stay on the balance sheet; repo loans ({repo} now) can disappear in weeks. When you judge the new trend, count the bills first."),
    ("2019-12-12", "<b>Mind January.</b> Part of the year-end loans will not be renewed, and the ON RRP and Treasury swing around the turn. A fall in net liquidity in the first weeks of 2020 would not end the trend; a fall that lasts beyond January would."),
]
BLOCKS["change"] = [
    ("2018-12-19", "<b>Two things would change the picture.</b> Up: the Fed dropping the automatic pilot, or Treasury cash falling well below $320bn as the debt limit returns. Down: repo rates that stay high after year-end while runoff continues."),
    ("2019-01-10", "<b>Two things would change the picture.</b> Up: the FOMC putting an early end to the runoff in writing. Down: Powell's words of January turning out to be only words, with the runoff at full pace into summer."),
    ("2019-01-30", "<b>Two things would change the picture.</b> Up: an end date for the runoff before the summer. Down: Treasury cash that stays above $400bn because the debt limit is lifted early."),
    ("2019-03-20", "<b>Two things would change the picture.</b> Up: funding pressure or weak data that brings the end of the runoff forward. Down: an April tax date larger than last year's, with reserves already {res_pct} below their peak."),
    ("2019-05-01", "<b>Two things would change the picture.</b> Up: a rate cut, which would make it hard to keep the runoff going until September. Down: an early deal on the debt limit, which would bring forward the rebuild of Treasury cash."),
    ("2019-07-31", "<b>Two things would change the picture.</b> Up: money rates forcing the Fed to add reserves before Treasury has finished. Down: Treasury reaching $350bn on schedule while dealers are full of bonds."),
    ("2019-09-18", "<b>Two things would change the picture.</b> Up: a decision to buy securities again, with a number and a start date. Down: the loans lapse on 10 October, Treasury goes on to $410bn, and reserves fall to new lows."),
    ("2019-10-11", "<b>Two things would change the picture.</b> Up: purchases above $60bn a month, or longer than the second quarter of 2020. Down: repo loans shrinking faster than bill purchases grow."),
    ("2019-12-11", "<b>Two things would change the picture.</b> Up: purchases extended to other Treasuries, which Powell does not rule out [[press_dec]]. Down: a date for slowing them, or repo loans that fall by more than $60bn a month after year-end."),
]
BLOCKS["separate"] = [
    ("2018-12-19", "<b>Do not read fewer hikes as liquidity.</b> Two hikes instead of three in 2019 [[dots_dec18]] still come with up to $50bn a month of runoff. Track the two separately."),
    ("2019-01-30", "<b>Do not read “patient” as liquidity.</b> A pause in hikes adds no reserves; an end to the runoff stops taking them out. The first is done, the second is only announced as possible. Track the two separately."),
    ("2019-03-20", "<b>Do not read the end of runoff as new money.</b> It stops a drain; it adds nothing. After September reserves still fall slowly as currency grows [[norm_mar]]. Track rates and liquidity separately."),
    ("2019-06-04", "<b>Do not read a rate cut as liquidity.</b> It makes money cheaper, not more plentiful. This summer the liquidity comes from Treasury and the debt limit, not from the Fed. Track the two separately."),
    ("2019-07-31", "<b>Do not read a rate cut as liquidity.</b> The Fed cut on 31 July and stopped draining, and on the scheduled flows net liquidity still falls, because Treasury refills its account. Track the two separately."),
    ("2019-10-11", "<b>Do not wait for the Fed to call it QE.</b> It says the purchases are technical [[bills]], and on the economy it may be right: bills are close to cash. But this page counts reserves, and those go up. Track the money, not the name."),
]

# ---------------------------------------------------------------------------------------------------------------
# Calendar. "known" is when the date was public; a later entry with the same key replaces the earlier one;
# "until" takes an entry off the page when it is overtaken by events.
# ---------------------------------------------------------------------------------------------------------------
def _e(key, known, on, title, text, dir, label=None, until="9999"):
    return dict(key=key, known=known, on=on, title=title, text=text, dir=dir, label=label, until=until)


_FP = "FOMC with projections and a press conference"
EVENTS = [
    _e("min_dec", "2018-12-19", "2019-01-09", "Minutes of the December FOMC", "How many officials share the automatic pilot, and how far the debate on the long-run balance sheet has gone.", "↕"),
    _e("tax_jan", "2018-12-01", "2019-01-15", "Quarterly income-tax payments", "Treasury cash jumps for a few days.", "▼"),
    _e("ref_1", "2018-10-31", "2019-01-30", "Treasury refunding; FOMC decision", "New cash targets on 28 January. From this year there is a press conference after every FOMC meeting.", "↕", "28–30 Jan"),
    _e("ref_1", "2019-01-10", "2019-01-30", "Treasury refunding; FOMC decision", "New cash targets on 28 January, and the first chance for the Fed to put Powell's new words on the balance sheet in writing [[powell_jan4]].", "▲", "28–30 Jan"),
    _e("refunds", "2018-12-01", "2019-02-25", "Tax-refund season", "Treasury pays out refunds and its cash falls: the usual spring lift for liquidity before the April tax date.", "▲", "Mid-Feb – Mar"),
    _e("min_jan", "2019-01-30", "2019-02-20", "Minutes of the January FOMC", "Will show how close the Fed is to a date for the end of the runoff.", "▲"),
    _e("debt", "2018-02-09", "2019-03-02", "The debt limit comes back into force", "If it binds, Treasury runs its cash down: adds liquidity until the limit is lifted, then a sharp drain [[bba18]].", "▲"),
    _e("debt", "2019-01-30", "2019-03-02", "The debt limit comes back into force", "Treasury expects to hold more cash than in earlier standoffs, so the lift should be smaller than a year ago [[ref_jan]].", "▲"),
    _e("ecb_mar", "2019-02-01", "2019-03-07", "ECB meeting", "New projections, and the last batch of cheap long-term loans to banks comes closer to expiry: a replacement is due for discussion.", "↕"),
    _e("fomc_mar", "2018-06-20", "2019-03-20", _FP, "Three months of full-pace runoff later, a test of the automatic pilot.", "↕"),
    _e("fomc_mar", "2019-01-30", "2019-03-20", _FP, "The first meeting at which an end date for the runoff could be set [[press_jan]].", "▲"),
    _e("fomc_mar", "2019-02-20", "2019-03-20", _FP, "Almost all officials want to announce the end of the runoff before too long [[min_jan]]. This is the likely date.", "▲"),
    _e("tax_apr", "2018-12-01", "2019-04-15", "Annual tax date", "The biggest inflow of the year into Treasury's account, $115bn in two weeks last April, and usually the seasonal low for liquidity.", "▼"),
    _e("ref_2", "2019-01-30", "2019-05-01", "Treasury refunding; FOMC decision", "New cash targets on 29 April, auction sizes and the FOMC decision on 1 May.", "↕", "29 Apr – 1 May"),
    _e("cap_may", "2019-03-20", "2019-05-02", "The Fed halves the Treasury cap of its runoff", "From $30bn to $15bn a month. With mortgage bonds the drain is at most $35bn a month from here [[norm_mar]].", "▲"),
    _e("min_may", "2019-05-01", "2019-05-22", "Minutes of the May FOMC", "Watch what the desk says about money rates after the April tax date.", "↕"),
    _e("ecb_jun", "2019-03-07", "2019-06-06", "ECB meeting", "The terms of the new two-year loans to banks, which start in September, are still open [[ecb_mar]].", "↕"),
    _e("tax_jun", "2018-12-01", "2019-06-17", "Quarterly tax payments", "Treasury cash jumps, as it does each quarter, just before quarter-end.", "▼"),
    _e("fomc_jun", "2018-06-20", "2019-06-19", _FP, "New rate projections, halfway to the end of the runoff.", "↕"),
    _e("fomc_jun", "2019-06-04", "2019-06-19", _FP, "After Powell's words of 4 June a signal for a cut is possible [[powell_jun]]. For this page an earlier end to the runoff would matter more.", "▲"),
    _e("min_jun", "2019-06-19", "2019-07-10", "Minutes of the June FOMC", "How many officials are ready to cut, and what they say about the runoff.", "↕"),
    _e("ref_3", "2019-05-01", "2019-07-31", "Treasury refunding; FOMC decision", "New cash targets on 29 July, the first look at how Treasury sees the debt limit after the summer.", "↕", "29–31 Jul"),
    _e("limit", "2019-05-01", "2019-08-15", "Extraordinary measures run out, by Treasury's estimate", "Some time in the second half of the year [[ref_may]]. Cash falls into the date and is rebuilt fast once Congress acts.", "▲", "Second half", until="2019-07-11"),
    _e("limit", "2019-07-12", "2019-09-06", "Treasury runs out of cash, in one of its scenarios", "Before Congress is back from its summer recess [[mnuchin]]. A deal before that turns the lift into a drain.", "▲", "Early Sept", until="2019-07-28"),
    _e("limit", "2019-07-29", "2019-08-09", "The debt-limit deal becomes law", "The House has voted for it [[ref_jul]]. Bill sales jump as soon as it is signed.", "▼", "August", until="2019-08-01"),
    _e("jh", "2019-06-01", "2019-08-23", "Jackson Hole symposium", "The place where Fed chairs explain where they are heading.", "↕"),
    _e("min_jul", "2019-07-31", "2019-08-21", "Minutes of the July FOMC", "Watch what the desk expects for reserves while Treasury refills its account.", "↕"),
    _e("ecb_sep", "2019-07-25", "2019-09-12", "ECB meeting", "The ECB is preparing a new round of easing and has asked its staff to look at fresh bond purchases [[ecb_jul]].", "▲"),
    _e("tax_sep", "2018-12-01", "2019-09-16", "Quarterly tax payments", "Treasury cash jumps two weeks before quarter-end.", "▼"),
    _e("tax_sep", "2019-07-31", "2019-09-16", "Taxes and new Treasuries are paid for on the same day", "Both take cash out of the banks, while Treasury is rebuilding its balance. The hardest day of the quarter for repo.", "▼"),
    _e("fomc_sep", "2018-06-20", "2019-09-18", _FP, "New rate projections, two weeks before the runoff is due to end.", "↕"),
    _e("fomc_sep", "2019-07-31", "2019-09-18", _FP, "Will show whether July was a midcycle adjustment or the start of more [[press_jul]].", "↕"),
    _e("runoff", "2019-03-20", "2019-09-29", "The runoff ends", "From October maturing bonds are reinvested in full and the balance sheet stops shrinking [[norm_mar]].", "▲", "End-Sept", until="2019-07-30"),
    _e("repo_end", "2019-09-20", "2019-10-10", "The New York Fed's repo schedule ends", "{repo} of loans have to be renewed or replaced by then [[repo_20]].", "▼"),
    _e("min_sep", "2019-09-18", "2019-10-09", "Minutes of the September FOMC", "The first record of how the Fed sees the repo squeeze and the need for more reserves.", "▲"),
    _e("ref_4", "2019-07-31", "2019-10-30", "Treasury refunding; FOMC decision", "New cash targets on 28 October, auction sizes and the FOMC decision on the 30th.", "↕", "28–30 Oct"),
    _e("ecb_nov", "2019-09-12", "2019-11-01", "The ECB starts to buy bonds again", "€20bn a month without an end date [[ecb_sep]].", "▲"),
    _e("min_oct", "2019-10-30", "2019-11-20", "Minutes of the October FOMC", "Watch the debate on a standing repo facility.", "↕"),
    _e("fomc_dec", "2018-06-20", "2019-12-11", _FP, "The rate outlook for 2020.", "↕"),
    _e("fomc_dec", "2019-10-11", "2019-12-11", _FP, "The rate outlook for 2020, and whether the bill purchases are enough for year-end.", "↕"),
    _e("tax_dec", "2018-12-01", "2019-12-16", "Quarterly tax payments", "Treasury cash jumps just before the year-end turn.", "▼"),
    _e("tax_dec", "2019-09-18", "2019-12-16", "Taxes and new Treasuries are paid for on the same day", "The mix that broke the repo market in September.", "▼"),
    _e("yearend", "2019-09-01", "2019-12-31", "Year-end turn", "Banks shrink their repo books. Last time SOFR jumped to 3.00% on the day and to 3.15% on 2 January.", "▼"),
    _e("yearend", "2019-11-14", "2019-12-31", "Year-end turn", "Banks shrink their repo books. Last time SOFR jumped to 3.15%; this time the Fed offers loans that run past the date [[repo_nov14]].", "↕"),
    _e("yearend", "2019-12-12", "2019-12-31", "Year-end turn", "The Fed offers at least $150bn overnight, a $75bn operation agreed in advance and term loans on top [[repo_dec12]]. Net liquidity jumps if dealers take them, and falls back in January.", "↕"),
    _e("tax_jan20", "2018-12-01", "2020-01-15", "Quarterly income-tax payments", "Treasury cash jumps for a few days.", "▼"),
    _e("fomc_jan20", "2019-08-30", "2020-01-29", "FOMC decision", "The first of 2020. The Fed's promise to lend in repo runs only through January, so it has to say what follows.", "↕"),
    _e("repo_jan", "2019-10-11", "2020-01-31", "The Fed's repo commitment ends", "It runs at least through January [[bills]]. The more bills the Fed has bought by then, the less the loans matter.", "▼", "End-Jan 2020"),
    _e("ref_5", "2019-10-30", "2020-02-05", "Treasury refunding", "Auction sizes, with new cash targets two days earlier [[ref_oct]].", "↕"),
    _e("fomc_mar20", "2019-08-30", "2020-03-18", _FP, "By then the Fed should say how fast it buys bills in the second quarter.", "↕"),
    _e("slow", "2019-10-11", "2020-04-01", "The first date from which the Fed could slow its bill purchases", "They run at least into the second quarter [[bills]].", "▼", "Spring 2020"),
]
# dates that may be mentioned ahead of time: (known from, date)
SCHEDULED = [(e["known"], e["on"]) for e in EVENTS] + [
    ("2018-10-31", "2019-01-28"), ("2018-02-09", "2019-03-01"), ("2019-01-30", "2019-04-29"), ("2019-03-20", "2019-05-01"), ("2019-05-01", "2019-07-29"), ("2019-07-31", "2019-10-28"),
    ("2019-10-11", "2019-10-15"), ("2019-07-29", "2019-09-30")]
QUARTER_END_NOTE = "{gap} {above} today's balance. The turn also brings a brief jump in the ON RRP that reverses within days."

# ---------------------------------------------------------------------------------------------------------------
# Outside views. Shown from "known" to "until"; "dir" is the direction for liquidity if the view is right.
# ---------------------------------------------------------------------------------------------------------------
def _v(box, tag, known, until, who, text, url, dir=(), when=None):
    return dict(box=box, tag=tag, known=known, until=until, who=who, text=text, url=url, dir=list(dir), when=when)


_S, _I, _R = "street", "independent", "rumour"
_SPD = NYF + "medialibrary/media/markets/survey/2019/"
_WS = "https://wolfstreet.com/2019/"
_JPM = "https://am.jpmorgan.com/"
_JPQ = "/asset-management/liq/insights/portfolio-insights/fixed-income/fixed-income-perspectives/"
_POZ = "https://exunoplures.hu/public/pdf/a-decade-on-money-"
_BPC = "https://bipartisanpolicy.org/press-release/"
VIEWS = [
    # Fed and street
    _v(_S, "Official", "2018-12-21", "2019-01-16", "John Williams, New York Fed", "Two days after the hike he tells CNBC that the Fed has not decided to change the runoff, but goes into the new year <q>with eyes wide open</q> and ready to look at the outlook again. The plan stands; it is no longer beyond question.", "https://finance.yahoo.com/news/ny-feds-williams-hints-flexibility-163144041.html", ["▲ if used"]),
    _v(_S, "Original note", "2018-11-30", "2019-01-09", "New York Fed survey of primary dealers", "Dealers expect fed funds above the rate on reserves by 1–2bp in the first quarter, 4.5bp in June and 5.5bp at the end of 2019: a slow squeeze, not a sudden one.", NYF + "medialibrary/media/markets/survey/2018/nov-2018-spd-results.pdf", ["▼"], "November 2018 survey"),
    _v(_S, "Original note", "2019-01-10", "2019-02-20", "New York Fed survey of primary dealers", "The median dealer sees reserves bottoming at $1,000bn and averaging $1,200bn in 2025. Several say they have raised their expectations for the level of reserves, which means an earlier end to the runoff.", NYF + "medialibrary/media/markets/survey/2018/dec-2018-spd-results.pdf", ["▼ until then"], "December 2018 survey"),
    _v(_S, "Original note", "2019-01-17", "2019-03-06", "J.P. Morgan Asset Management, Andrew Norelli", "Treasury is about to spend $150bn more than it borrows by 2 March, because of the debt limit. That <q>resembles quantitative easing</q> and offsets the runoff until then. Afterwards the runoff hurts again, and the market will likely force the Fed to stop.", _JPM + "us/en" + _JPQ + "near-term-views-and-the-three-phases-endgame/", ["▲ to March", "▼"]),
    _v(_S, "Reported", "2019-01-30", "2019-03-06", "JPMorgan's chief US economist", "The Fed ends up with a balance sheet of $3.5tn, he predicts this week, against more than $4tn now. That would still be a year or so of runoff at the present pace.", "https://uk.finance.yahoo.com/news/fed-could-soon-stop-trimming-224152282.html", ["▼ to $3.5tn"]),
    _v(_S, "Original note", "2019-02-21", "2019-04-11", "New York Fed survey of primary dealers", "Taken before the 30 January meeting: the median dealer had total securities at $3.44tn at the end of 2019 if rates stay where they are, about $0.1tn more if the Fed cuts.", _SPD + "jan-2019-spd-results.pdf", ["▼"], "January survey"),
    _v(_S, "Official", "2019-02-22", "2019-03-19", "Randal Quarles, Fed Board", "The Committee has discussed ending the runoff in the second half of this year, <q>with still-ample reserves in the system</q>. Nobody knows how many reserves banks really want, so <q>a degree of caution is warranted</q>.", FED + "newsevents/speech/quarles20190222a.htm", ["▲"]),
    _v(_S, "Original note", "2019-03-07", "2019-04-24", "J.P. Morgan Asset Management, Andrew Norelli", "Treasury's spending has hidden the runoff so far this year. In March <q>the reality of $50 billion per month of liquidity withdrawal is likely to return</q>, and Treasury should rebuild its cash as well.", _JPM + "es/en" + _JPQ + "talking-about-ending-qt-is-not-the-same-as-doing-it/", ["▼"]),
    _v(_S, "Official", "2019-03-08", "2019-03-19", "Jerome Powell, Fed Chair", "The Committee is <q>well along in our discussions of a plan to conclude balance sheet runoff later this year</q>. After that the balance sheet may stay flat for a time while other liabilities slowly push reserves down.", FED + "newsevents/speech/powell20190308a.htm", ["▲"]),
    _v(_S, "Reported", "2019-03-21", "2019-05-10", "JPMorgan, Marko Kolanovic", "The Fed's turn is <q>an enormous shift in monetary policy</q> that markets have not fully priced. It <q>should be a sustained tailwind for risky assets</q>.", "https://finance.yahoo.com/news/jp-morgan-marko-kolanovic-buy-stocks-after-fed-enormous-shift-in-policy-211111618.html", ["▲"]),
    _v(_S, "Original note", "2019-04-12", "2019-05-22", "New York Fed survey of primary dealers", "Taken before the 20 March meeting: the runoff ends in September, reserves bottom at $1,200bn and the Fed's holdings start to grow again in the third quarter of 2020.", _SPD + "mar-2019-spd-results.pdf", ["▼ to September"], "March survey"),
    _v(_S, "Official", "2019-04-17", "2019-06-05", "Lorie Logan, New York Fed", "The desk's view is that reserves <q>remain ample and well above the level the banking system demands</q>. She also notes that fed funds now trade above the rate on reserves, and that Treasury's cash has grown by about $100bn in a week.", NYF + "newsevents/speeches/2019/log190417", ["▼"]),
    _v(_S, "Reported", "2019-04-26", "2019-05-15", "Morgan Stanley and J.P. Morgan", "Fed funds 4bp above the rate on reserves <q>comes as a surprise to the Fed and most market participants</q>, says Morgan Stanley. J.P. Morgan sees a one-in-three chance of another cut of the rate on reserves.", "https://uk.finance.yahoo.com/news/j-p-morgan-morgan-stanley-see-u-fed-195103322--business.html", []),
    _v(_S, "Original note", "2019-05-01", "2019-07-10", "Treasury Borrowing Advisory Committee", "The dealers and investors who advise Treasury worry that its cash at the end of September would be <q>so far below</q> the five days of spending they call prudent. They expect special measures to run out in the third or fourth quarter.", TSY + "sm678", ["▲ to September", "▼"]),
    _v(_S, "Original note", "2019-05-16", "2019-06-19", "J.P. Morgan Asset Management, Andrew Norelli", "The fast fall in dollar liquidity this spring did not set off a sell-off by itself. But <q>the reserve drain did accelerate as planned and liquidity remains somewhat tight</q>, which can make a fall in prices worse.", _JPM + "sg/en/asset-management/institutional/insights/portfolio-insights/fixed-income/fixed-income-perspectives/narrative-whipsaw/", ["▼"]),
    _v(_S, "Reported", "2019-05-21", "2019-07-17", "TD Securities, Priya Misra", "The Fed will buy about $300bn of Treasuries in the open market next year, on top of replacing those that mature. <q>It will feel like QE.</q>", "https://gulfnews.com/business/markets/qe-may-be-over-but-the-feds-us-debt-hoard-is-about-to-soar-1.64089364", ["▲ 2020"]),
    _v(_S, "Reported", "2019-06-20", "2019-07-30", "Goldman Sachs economists", "<q>We now expect cuts in July and September, as well as an end to balance sheet runoff in July.</q> The Fed's own plan runs to the end of September.", "https://uk.finance.yahoo.com/news/wall-street-ratchets-up-expectations-for-a-fed-interest-rate-cut-170516682.html", ["▲"]),
    _v(_S, "Reported", "2019-06-26", "2019-07-31", "Deutsche Bank, Jim Reid", "On Bitcoin's rise: <q>if central banks are gonna be this aggressive, then alternative currencies do start to become a bit more attractive</q>. Facebook's plan for a currency explains part of it.", "https://marketrebellion.com/news/deutsche-bank-aggressive-central-banks-making-bitcoin-more-attractive", []),
    _v(_S, "Original note", "2019-07-11", "2019-08-21", "New York Fed survey of primary dealers", "Taken before the 19 June meeting: the median dealer still sees reserves bottoming at $1,200bn, about $300bn below today, and not before next year.", _SPD + "jun-2019-spd-results.pdf", ["▼"], "June survey"),
    _v(_S, "Official", "2019-07-18", "2019-08-14", "John Williams, New York Fed", "With little room above zero a central bank should cut quickly at the first sign of trouble. <q>It's better to take preventative measures than to wait for disaster to unfold.</q>", NYF + "newsevents/speeches/2019/wil190718", []),
    _v(_S, "Original note", "2019-07-31", "2019-09-11", "Treasury Borrowing Advisory Committee", "Dealers expect bill supply to rise by $178bn in the eight weeks after a debt-limit deal. They think the market can take $210bn without serious distortion of short rates.", TSY + "sm746", ["▼"]),
    _v(_S, "Reported", "2019-08-01", "2019-08-28", "Lewis Alexander, Nomura", "He tells CNBC that Treasury's decision to rebuild its cash balance matters far more for bank reserves than what the Fed decides about its own bonds.", "https://www.cnbc.com/2019/08/01/trumps-treasury-could-cause-financial-market-conditions-to-tighten-even-with-fed-cut.html", ["▼"]),
    _v(_S, "Original note", "2019-08-12", "2019-10-09", "Zoltan Pozsar, Credit Suisse", "Treasury will sell over $800bn of net new debt by year-end and add $200bn to its cash at the Fed. Supply that big <q>will lead to acute funding stresses</q>, and overnight rates will print outside the Fed's target band.", _POZ + "30.pdf", ["▼"]),
    _v(_S, "Original note", "2019-08-22", "2019-09-25", "New York Fed survey of primary dealers", "Taken before the 31 July meeting: many dealers expected the fall in the Fed's holdings to go on to September, several an end right after the July meeting.", _SPD + "jul-2019-spd-results.pdf", [], "July survey"),
    _v(_S, "Reported", "2019-09-12", "2019-10-09", "Petr Krpata, ING", "The ECB buys €20bn of bonds a month again from November. He expects the euro to stay <q>structurally suppressed</q>, between $1.05 and $1.10 to year-end. It does not change the Fed's balance sheet.", "https://fortune.com/2019/09/12/the-european-central-banks-bazooka-is-back-this-time-theres-less-of-a-bang/", []),
    _v(_S, "Official", "2019-09-23", "2019-10-16", "John Williams, New York Fed", "Taxes and settlements were expected to push funding rates up, but the jump was <q>outside of recent experience</q>. The Fed will look again at how many reserves the system needs and when the balance sheet should grow.", NYF + "newsevents/speeches/2019/wil190923", ["▲"]),
    _v(_S, "Reported", "2019-09-25", "2019-10-23", "Bank of America research", "The Fed would have to buy about $400bn of Treasuries in the first year to get reserves back to a suitable level. <q>For all intents and purposes, this will be equivalent to QE.</q>", "https://www.newsbtc.com/news/did-us-fed-repo-transactions-cause-bitcoin-price-crash/amp/", ["▲"]),
    _v(_S, "Original note", "2019-10-11", "2019-11-21", "New York Fed survey of primary dealers", "Taken before the 18 September meeting and the repo squeeze: reserves bottom at $1,200bn and the Fed's holdings start to grow in the first quarter of 2020. Both came earlier and at a higher level.", _SPD + "sep-2019-spd-results.pdf", ["▲"], "September survey"),
    _v(_S, "Official", "2019-10-17", "2019-11-13", "John Williams, New York Fed", "Bill purchases and repo loans are plumbing and <q>do not in any way represent a change in the stance of monetary policy</q>. Reserves should stay at least as high as they were in early September.", NYF + "newsevents/speeches/2019/wil191017", ["▲"]),
    _v(_S, "Original note", "2019-10-30", "2019-12-31", "Treasury Borrowing Advisory Committee", "The Fed's repo loans and bill purchases should calm money rates, but <q>they could prove insufficient to prevent year-end funding stress</q>. It blames September on a swing in Treasury cash, on top of the slow drain from the runoff.", TSY + "sm811", ["▲", "▼ year-end"]),
    _v(_S, "Official", "2019-11-04", "2019-12-31", "Lorie Logan, New York Fed", "Taxes and settlements took over $115bn out of reserves in two days in September. The desk expects to keep up the pace of bill purchases <q>for some time</q>, partly to cover the drain from April's taxes.", NYF + "newsevents/speeches/2019/log191104", ["▲"]),
    _v(_S, "Reported", "2019-11-14", "2019-12-11", "Mark Cabana, Bank of America", "He tells Reuters that the Fed has a short-term fix but no clear longer-term plan, and sees a risk of more funding pressure towards year-end.", "https://www.investing.com/news/economy/powell-faces-doubt-that-fed-really-has-repo-under-control-2021122", ["▼ year-end"]),
    _v(_S, "Original note", "2019-11-22", "2019-12-31", "New York Fed survey of primary dealers", "The median dealer expects $60bn of bill purchases a month through February, $45bn in March and $15–30bn a month in the second quarter. Repo loans peak in December.", _SPD + "oct-2019-spd-results.pdf", ["▲ to March"], "October survey"),
    _v(_S, "Reported", "2019-11-22", "2019-12-18", "Michael Wilson, Morgan Stanley", "The growing balance sheet is <q>helping further loosen financial conditions in an effort to boost growth</q>. US shares sit at records.", "https://hartfordbusiness.com/article/the-4-trillion-force-propelling-us-stocks-to-record-highs/", ["▲"]),
    _v(_S, "Original note", "2019-12-09", "2019-12-31", "Zoltan Pozsar, Credit Suisse", "The Fed's loans and bill purchases are not enough for the year-end turn. If he is right about the stress, <q>the Fed will be doing “QE4” by year-end</q> and buying notes and bonds instead of bills.", _POZ + "33.pdf", ["▼ first", "▲"]),
    _v(_S, "Reported", "2019-12-11", "2019-12-31", "NatWest and Wells Fargo strategists", "Before the tax date: more than $100bn could leave the banks. <q>The market is still quite fragile,</q> says Blake Gwinn of NatWest. Zachary Griffiths of Wells Fargo sees one big difference from September: the Fed's balance sheet is growing.", "https://finance.yahoo.com/news/wall-street-fed-prep-avoid-060305249.html", []),

    # Independent
    _v(_I, "Original note", "2018-12-16", "2019-01-29", "Stanley Druckenmiller and Kevin Warsh, Wall Street Journal", "The Fed should pause its <q>double-barreled blitz of higher interest rates and tighter liquidity</q>. Global central-bank liquidity turned around 1 October 2018 and shares began to fall then: <q>That is no coincidence.</q>", "https://www.foxbusiness.com/markets/drunkenmiller-and-warsh-perspective-on-fed-tightening", ["▲ if heard"]),
    _v(_I, "Original note", "2019-01-02", "2019-01-23", "Finadium, securities-finance research", "Overnight repo against Treasuries reached <q>an astounding 5.149%</q> on 31 December 2018, from 2.551% the day before, and the firm heard of trades above 6%.", "https://finadium.com/us-gcf-repor-rate-hits-5-149-on-last-day-of-2018-tri-party-and-sofr-up/", []),
    _v(_I, "Original note", "2019-01-11", "2019-02-06", "Wolf Richter, Wolf Street", "Powell ties the size of the balance sheet to the public's demand for banknotes. If the old relationship came back in five years, assets would have to fall to about $2.4tn.", _WS + "01/11/feds-powell-balance-sheet-to-be-substantially-smaller-how-small-he-gave-big-clues-my-dive-into-dynamics-w-charts/", ["▼"]),
    _v(_I, "Reported", "2019-01-31", "2019-03-13", "Jeffrey Gundlach, DoubleLine", "On CNBC: the Fed will not say so, but its new language means that the runoff will be slowed down, and that the balance sheet will grow again if need be.", "https://www.cnbc.com/2019/01/31/doubleline-ceo-gundlach-says-feds-powell-is-caving-to-the-stock-market.html", ["▲"]),
    _v(_I, "Original note", "2019-02-07", "2019-03-13", "Wolf Richter, Wolf Street", "For all the talk of patience the runoff goes on by itself: $32bn in January, $434bn since it began. Any change will take months, and may not be <q>what the markets had hoped for in their wildest dreams</q>.", _WS + "02/07/feds-balance-sheet-reduction-reaches-434-billion-on-autopilot/", ["▼"]),
    _v(_I, "Reported", "2019-02-21", "2019-03-19", "Bob Miller, BlackRock", "After the January minutes he expects a decision by June and an end to the runoff <q>by October, if not July</q>. That would help markets.", "https://www.egypttoday.com/Article/3/65005/Fed-flags-end-to-balance-sheet-runoff-patience-on-rates", ["▲"]),
    _v(_I, "Original note", "2019-03-04", "2019-05-08", "Bipartisan Policy Center", "The debt limit is back, at $22tn. Treasury can pay all its bills until the autumn, with <q>a small chance</q> that the money runs out in late summer.", _BPC + "bpc-projects-fall-debt-limit-x-date-amid-heightened-uncertainty/", ["▲ until then"]),
    _v(_I, "Original note", "2019-03-06", "2019-04-18", "David Andolfatto and Jane Ihrig, St. Louis Fed", "The Fed should add a standing repo facility, where banks turn Treasuries into reserves on demand. Banks would need far fewer reserves, and the balance sheet could be <q>much closer</q> to its historical size.", "https://www.stlouisfed.org/on-the-economy/2019/march/why-fed-create-standing-repo-facility", ["▼"]),
    _v(_I, "Reported", "2019-03-22", "2019-05-22", "Arthur Hayes, BitMEX", "The Fed could not stomach a 20% fall in shares: <q>We are only a hop, skip, and a jump away from an expanding Fed balance sheet.</q> He sees Bitcoin back at $10,000 this year.", "https://finance.yahoo.com/news/bitmex-ceo-arthur-hayes-predicts-173012963.html", ["▲"]),
    _v(_I, "Original note", "2019-04-01", "2019-05-22", "Travis Kling, Ikigai Asset Management", "Central banks look set to <q>keep printing money at a breakneck pace</q>. That is the case for Bitcoin as insurance, though for now it trades as a risk asset.", "https://www.theblock.co/news/ecosystems/2019-04-01-bitcoin-an-insurance-policy-against-the-largest-monetary-and-fiscal-policy-experiment-in-human-history-17838", ["▲"]),
    _v(_I, "Original note", "2019-04-19", "2019-06-05", "David Andolfatto and Jane Ihrig, St. Louis Fed", "A second post on a standing repo facility: had one been in place, reserves could be $175–300bn lower today, and the balance sheet with them.", "https://www.stlouisfed.org/on-the-economy/2019/april/fed-standing-repo-facility-follow-up", ["▼"]),
    _v(_I, "Original note", "2019-05-09", "2019-07-07", "Bipartisan Policy Center", "The date when Treasury can no longer pay all its bills is narrowed to October or early November. It still has about $600bn of cash and special measures.", _BPC + "bpc-narrows-debt-limit-x-date-range-to-october-early-november/", ["▲ until then"]),
    _v(_I, "Original note", "2019-06-06", "2019-07-05", "Wolf Richter, Wolf Street", "Everyone talks of a turn at the Fed, yet assets fell by $42bn in May to $3,848bn, the lowest since October 2013. <q>But where the heck is the “U-Turn?”</q>", _WS + "06/06/fed-balance-sheet-drops-by-42-billion-in-may-sheds-mbs-at-fastest-pace-starts-the-reverse-of-operation-twist/", ["▼"]),
    _v(_I, "Reported", "2019-06-03", "2019-07-17", "Stanley Druckenmiller, Duquesne", "Bloomberg reports that he can see the funds rate at zero within 18 months if the economy softens. After the China tariff tweet in May he sold down his shares and bought Treasuries.", "https://www.bloomberg.com/news/articles/2019-06-03/druckenmiller-piles-into-treasuries-on-possible-fed-rate-drop", []),
    _v(_I, "Reported", "2019-06-24", "2019-07-30", "Joseph Kalish, Ned Davis Research", "If the Fed cuts rates it should stop the runoff too. Doing both <q>would be like pressing on the gas and the brakes at the same time</q>.", "https://www.bankingexchange.com/news-feed/item/7924-ned-davis-research-points-to-another-potential-tactic-for-the-federal-reserve", ["▲"]),
    _v(_I, "Original note", "2019-07-06", "2019-08-14", "Wolf Richter, Wolf Street", "The Fed's assets fell $34bn in June to $3.813tn. A record $23bn of mortgage bonds rolled off, above the monthly cap for the first time.", _WS + "07/06/fed-sheds-38-billion-in-treasuries-and-mbs-dumps-mbs-at-record-pace-exceeding-cap-for-first-time/", ["▼"]),
    _v(_I, "Original note", "2019-07-08", "2019-08-01", "Shai Akabas, Bipartisan Policy Center", "New data show <q>a serious risk</q> that Treasury can no longer pay all its bills by early September. Early October is still the most likely date.", _BPC + "new-projection-debt-limit-x-date-could-arrive-in-september/", ["▲ until then"]),
    _v(_I, "Reported", "2019-08-09", "2019-09-11", "Grayscale Investments", "A crypto view: Bitcoin is a <q>global form of liquidity</q> that should do well in calm times and in liquidity crises. The firm sells a Bitcoin trust.", "https://cointelegraph.com/news/grayscale-argues-btc-hedges-with-us-china-trade-war-as-case-study", []),
    _v(_I, "Original note", "2019-08-17", "2019-09-17", "Wolf Richter, Wolf Street", "US debt has jumped by $363bn in the two weeks since the debt ceiling was suspended. He asks who is buying it, <q>because every dime has to be bought by some entity</q>.", _WS + "08/17/us-gross-national-debt-spiked-363-billion-in-two-weeks-1-trillion-in-12-months-who-bought-these-treasury-securities/", ["▼"]),
    _v(_I, "Reported", "2019-09-03", "2019-09-30", "Bill Nelson and Brett Waxman, Bank Policy Institute", "They expect trouble in money markets over the next four weeks: taxes and heavy Treasury sales will take bank reserves down quickly. Their fix is an easier liquidity rule for banks.", "https://bpi.com/impending-money-market-volatility-prompts-warning-light-for-lcr-tune-up/", ["▼"]),
    _v(_I, "Reported", "2019-09-18", "2019-10-16", "Jeffrey Gundlach, DoubleLine", "On CNBC: there are not enough reserves in the system, and the Fed might have to start what he calls “QE lite” and expand its balance sheet again.", "https://www.cnbc.com/2019/09/18/jeffrey-gundlach-says-the-fed-may-have-to-start-qe-lite-to-boost-bank-reserves.html", ["▲"]),
    _v(_I, "Reported", "2019-09-23", "2019-10-10", "Bill Dudley, former New York Fed president", "The Fed will expand its balance sheet: <q>they'll start to buy Treasury securities again</q>. He thinks officials will also consider a standing repo facility.", "https://www.bondbuyer.com/articles/dudley-says-fed-will-strongly-consider-a-standing-repo-facility", ["▲"]),
    _v(_I, "Reported", "2019-09-25", "2019-10-23", "Travis Kling, Ikigai Asset Management", "A crypto view: Bitcoin's 20% drop this week and the repo squeeze share a cause, the <q>dollar shortage</q>.", "https://www.newsbtc.com/news/did-us-fed-repo-transactions-cause-bitcoin-price-crash/amp/", ["▼"]),
    _v(_I, "Original note", "2019-09-26", "2019-11-06", "Joseph Gagnon and Brian Sack, Peterson Institute", "The Fed should lend through a standing repo facility, and there is a case for adding $250bn of reserves in two quarters. Hunting for the minimum level of reserves is a mistake: <q>steer well clear of it</q>.", "https://www.piie.com/blogs/realtime-economic-issues-watch/recent-market-turmoil-shows-fed-needs-more-resilient-monetary", ["▲"]),
    _v(_I, "Original note", "2019-10-04", "2019-10-23", "Wolf Richter, Wolf Street", "The Fed's assets are up $184bn in a month, mainly through repo. $139bn of that runs out next week, which <q>could put some strain on the repo market</q>.", _WS + "10/04/repos-boost-feds-assets-by-181-billion-most-will-unwind-next-week/", ["▼ if not renewed"]),
    _v(_I, "Reported", "2019-10-13", "2019-11-20", "Mohamed El-Erian, Bloomberg Opinion", "The new bill purchases are probably “QE lite”, he writes. What they are called matters less than the challenges central banks face.", "https://www.bloomberg.com/view/articles/2019-10-13/is-fed-s-bill-buying-spree-qe-does-it-matter", ["▲"]),
    _v(_I, "Original note", "2019-11-07", "2019-12-11", "Wolf Richter, Wolf Street", "Assets are up $278bn in two months to $4.04tn, <q>the fastest increase</q> since the months after Lehman.", _WS + "11/07/fed-goes-nuts-with-repos-t-bills-but-sheds-mortgage-backed-securities/", ["▲"]),
    _v(_I, "Reported", "2019-11-12", "2019-12-04", "George Selgin, Cato Institute", "Treasury's account and the foreign repo pool hold far more at the Fed than it plans to buy in bills. Shrink those two and reserves rise by the same amount, with no new purchases.", "https://www.cato.org/blog/stop-presses-or-how-fed-can-avoid-reserve-shortages-without-bulking-part-1", ["▲ if done"]),
    _v(_I, "Reported", "2019-11-22", "2019-12-31", "Peter Boockvar, Bleakley Advisory Group", "<q>Whether it should be considered QE4 or not, in the eyes of the market it's just semantics.</q> The growth of the balance sheet is no doubt helping to lift shares, he says.", "https://hartfordbusiness.com/article/the-4-trillion-force-propelling-us-stocks-to-record-highs/", ["▲"]),
    _v(_I, "Original note", "2019-12-05", "2019-12-31", "Bill Nelson, Bank Policy Institute", "Treasury's cash at the Fed was about $5bn before the crisis and is about $300bn now. Move it back to banks, then <q>restart the gradual decline</q> in the Fed's holdings.", "https://www.brookings.edu/wp-content/uploads/2019/11/Nelson-remarks.pdf", ["▼"]),
    _v(_I, "Original note", "2019-12-08", "2019-12-31", "BIS Quarterly Review", "US repo markets <q>currently rely heavily on four banks as marginal lenders</q>, so tax dates and settlements alone do not explain September.", "https://www.bis.org/publ/qtrpdf/r_qt1912v.htm", []),

    # Speculation and rumours
    _v(_R, "Unconfirmed", "2018-12-22", "2019-01-24", "Powell to be fired", "President Trump has talked in private about firing Jerome Powell, Bloomberg reports from unnamed sources. The White House and the Fed do not comment.", "https://e.vnexpress.net/news/world/trump-has-discussed-firing-federal-reserve-chairman-powell-bloomberg-3858171.html", []),
    _v(_R, "Unconfirmed", "2019-01-25", "2019-02-28", "An early end to the runoff", "Officials are moving closer to a decision on ending the runoff, the Wall Street Journal reports. The balance sheet could stay much larger than planned. <q>A lot of the heavy lifting has been done,</q> says Esther George of the Kansas City Fed.", "https://www.foxbusiness.com/economy/fed-officials-nearing-decision-to-increase-balance-sheet-report", ["▲"]),
    _v(_R, "Unconfirmed", "2019-03-01", "2019-05-09", "A new Fed tool to cap repo rates", "The New York Fed has asked some primary dealers about a possible new tool to manage interest rates as the runoff ends, Bloomberg hears from people familiar with the talks.", "https://www.bloomberg.com/news/articles/2019-03-01/fed-said-to-quiz-primary-dealers-about-new-tool-to-manage-rates", ["▲"]),
    _v(_R, "Unconfirmed", "2019-04-05", "2019-05-13", "The White House wants QE", "President Trump says the Fed should cut rates and buy bonds again: <q>It should actually now be quantitative easing.</q> No Fed official says they back a cut.", "https://www.malaymail.com/news/money/2019/04/05/trump-urges-fed-to-lower-us-interest-rates/1740325", ["▲"]),
    _v(_R, "Unconfirmed", "2019-05-14", "2019-06-19", "Rate cuts as a trade weapon", "President Trump expects China to cut rates to soften his tariffs, and wants the Fed to do the same: <q>it would be game over, we win!</q>", "https://finance.yahoo.com/news/trump-cut-rates-trade-war-tariffs-china-154710903.html", []),
    _v(_R, "Unconfirmed", "2019-06-18", "2019-07-10", "Powell to be demoted", "The White House looked in February at whether it could legally strip Jerome Powell of the chair, people familiar with the matter tell Bloomberg.", "https://www.inquirer.com/politics/nation/white-house-explored-legality-of-demoting-fed-chairman-powell-20190618.html", []),
    _v(_R, "Unconfirmed", "2019-06-19", "2019-07-21", "A one-year debt-limit deal", "Secretary Mnuchin offers to extend the debt limit for a year along with a budget freeze; Democrats reject the freeze. A deal would let Treasury rebuild its cash.", "https://www.foxbusiness.com/markets/white-house-offers-budget-freeze-if-dems-dont-agree-to-deal", ["▼"]),
    _v(_R, "Unconfirmed", "2019-07-08", "2019-08-28", "Washington selling dollars", "After a tweet about a “big currency manipulation game” markets guess whether President Trump would tell Treasury to sell dollars. ING thinks that would <q>involve some money creation from the Fed</q>.", "https://think.ing.com/articles/fx-intervention-does-president-trump-have-the-means-motive-and-opportunity/", ["▲"]),
    _v(_R, "Unconfirmed", "2019-08-19", "2019-09-17", "A full point of cuts, and QE", "President Trump asks for at least <q>100 basis points, with perhaps some quantitative easing as well</q>. Nothing suggests that the Fed is considering it.", "https://www.foxbusiness.com/economy/trump-urges-fed-lower-rates-by-1-start-quantitative-easing", ["▲"]),
    _v(_R, "Unconfirmed", "2019-09-11", "2019-09-30", "Rates at zero", "On Twitter President Trump wants the Fed to bring rates down to zero or less, so that the country can refinance its debt.", "https://www.presidency.ucsb.edu/documents/tweets-september-11-2019", []),
    _v(_R, "Unconfirmed", "2019-10-01", "2019-11-20", "Who was missing in September", "Unnamed rivals and analysts tell Reuters that JPMorgan was a factor in the repo squeeze: it cut its cash at the Fed by $158bn in the year to June, about a third of the fall in all reserves.", "https://thepeninsulaqatar.com/article/01/10/2019/Too-big-to-lend-JPMorgan-cash-hit-Fed-limits,-roiling-US-repos", []),
    _v(_R, "Unconfirmed", "2019-10-10", "2019-11-13", "Dealers forced the Fed's hand", "A theory reported by Wolf Street: some dealers <q>contributed to, or even instigated the turmoil</q> to get full QE. There is no evidence for it.", _WS + "10/10/are-the-crybabies-on-wall-street-trying-to-force-the-fed-into-qe-4-you-bet/", []),
    _v(_R, "Unconfirmed", "2019-11-18", "2019-12-10", "What Trump and Powell talked about", "They met at the White House. President Trump calls it <q>very good and cordial</q> and says they covered negative rates and easing. The Fed says Powell repeated what he had told Congress: cuts are likely on hold.", "https://www.pbs.org/newshour/economy/trump-summons-powell-to-discuss-interest-rates", []),
    _v(_R, "Unconfirmed", "2019-12-11", "2019-12-31", "“QE4 by year-end”", "Pozsar's warning has reached the popular investing press, which says the Fed <q>could start another aggressive money-printing campaign</q> before the year is out. The Fed insists its purchases are not QE.", "https://moneyandmarkets.com/credit-suisse-fed-qe4/", ["▲"]),
    _v(_R, "Unconfirmed", "2019-12-17", "2019-12-31", "The president asks for more", "On Twitter: it <q>would be sooo great if the Fed would further lower interest rates and quantitative ease</q>. The Fed signals no change in 2020.", "https://www.presidency.ucsb.edu/documents/tweets-december-17-2019", []),
]

BLOCKS["agree"] = [
    ("2018-12-21", ["<b>Agree:</b> the market wants a pause, in rates and in runoff, and the year-end repo squeeze has given it one more argument.",
                    "<b>Differ:</b> with the Fed, where Williams talks of open eyes but no decision has been taken.",
                    "<b>What it does to our view:</b> the base case is still down. Treasury cash should fall this quarter and soften the drain, not end it.",
                    "<b>What to prepare for:</b> an official softening on the balance sheet is the event that turns this page UP. It has not happened."]),
    ("2019-01-11", ["<b>Agree:</b> Powell's words of January have made the runoff a matter for debate, and Treasury's spending hides it into March.",
                    "<b>Differ:</b> on the end point. Wolf Richter works out $2.4tn from what Powell said about banknotes; dealers think banks will need far more reserves than before.",
                    "<b>What it does to our view:</b> the average still falls, because the flows have not changed. The odds of an earlier end have.",
                    "<b>The trade-off for the reader:</b> waiting for the formal decision costs you the first part of the move; acting on words can cost you a spring drain."]),
    ("2019-01-31", ["<b>Agree:</b> the runoff ends early. Gundlach, JPMorgan and the press say so, and Powell no longer disagrees.",
                    "<b>Differ:</b> on how much is left. JPMorgan's $3.5tn means about $0.5tn more; Wolf Richter thinks the market hopes for too much.",
                    "<b>What it does to our view:</b> the scheduled flows to end-March are flat to down, so the average stays DOWN. The reason to be below neutral is getting weaker, not stronger.",
                    "<b>What would settle it:</b> an end date. The FOMC of 20 March is the likely place."]),
    ("2019-03-04", ["<b>Agree:</b> the plan to end the runoff comes this month, and a debt-limit standoff keeps Treasury short of cash until autumn.",
                    "<b>Differ:</b> on the spring. J.P. Morgan Asset Management expects the drain to be felt again now that Treasury has spent its cash; BlackRock looks through it to the end of the runoff.",
                    "<b>What it does to our view:</b> both can be right in turn. Liquidity falls into April; the reason for it to fall for years is going away.",
                    "<b>The trade-off for the reader:</b> use the spring drain to prepare, not to give up."]),
    ("2019-03-21", ["<b>Agree:</b> the Fed has turned. Kolanovic calls it an enormous shift; even Bitcoin's supporters build their case on it.",
                    "<b>Differ:</b> on what is priced. The bond market reads the same news as a warning about growth.",
                    "<b>What it does to our view:</b> little before the summer. The runoff goes on until September, and the April tax date comes first.",
                    "<b>What to keep apart:</b> no more hikes help shares now; the end of the runoff helps liquidity later."]),
    ("2019-04-17", ["<b>Agree:</b> the runoff is nearly over as a policy question.",
                    "<b>Differ:</b> on whether there are still enough reserves. Logan says well above what banks demand; fed funds above the rate on reserves say that some banks are already paying up.",
                    "<b>What it does to our view:</b> it turns the April tax date into a test of the Fed's estimate, with real money.",
                    "<b>Why it matters for you:</b> if the estimate is too low, the next step is not a smaller drain but new purchases. That is not priced."]),
    ("2019-05-09", ["<b>Agree:</b> Treasury runs its cash down through the summer, and has to rebuild it in autumn.",
                    "<b>Differ:</b> on when. Its own advisers say the third or fourth quarter; the Bipartisan Policy Center says October or early November.",
                    "<b>What it does to our view:</b> a summer lift is likely and does not come from the Fed. The later the deal, the longer the lift and the sharper the drain after it.",
                    "<b>What nobody can date:</b> the point at which reserves become too few. Fed funds are the best sign of it."]),
    ("2019-06-04", ["<b>Agree:</b> the next move in rates is a cut.",
                    "<b>Differ:</b> on the balance sheet. TD Securities sees $300bn of purchases next year; Wolf Richter points out that assets are still falling every week.",
                    "<b>What it does to our view:</b> the runoff may end before September, which is worth $35bn a month at most. Treasury's cash is worth more than that in either direction.",
                    "<b>The gap to use:</b> the market trades the rate cut. The debt-limit deal gets far less attention, and it moves more money."]),
    ("2019-06-24", ["<b>Agree:</b> a cut in July, and many expect the runoff to stop with it.",
                    "<b>Differ:</b> on the reason. Some see insurance, others the start of a slide in growth; Druckenmiller can imagine zero.",
                    "<b>What it does to our view:</b> the 100-day average could turn UP this summer, but only because Treasury is not allowed to borrow. A deal reverses it.",
                    "<b>So the order matters:</b> first the lift, then the deal, then the drain. The deal is the date to watch, not the rate cut."]),
    ("2019-08-01", ["<b>Agree:</b> Treasury's rebuild matters more than the Fed's two months of runoff. Nomura says so outright.",
                    "<b>Differ:</b> on whether the market can take it. Treasury's advisers see room for $210bn of bills in eight weeks without serious distortion.",
                    "<b>What it does to our view:</b> it confirms the direction. Net liquidity falls into the end of September whatever the Fed does with rates.",
                    "<b>What to prepare for:</b> if repo rates jump, the Fed will have to add reserves. Trouble first, then help."]),
    ("2019-08-12", ["<b>Agree:</b> the supply is coming and somebody has to finance it.",
                    "<b>Differ:</b> on the result. Pozsar expects overnight rates outside the Fed's band; Treasury's advisers see room for $210bn without serious distortion.",
                    "<b>What it does to our view:</b> it puts a sharp edge on a drain we already have in the flows. The date to be careful with is 16 September.",
                    "<b>What to prepare for:</b> if Pozsar is right the Fed has to add reserves this year. Trouble first, then help."]),
    ("2019-09-03", ["<b>Agree:</b> the next four weeks take a lot out of bank reserves. Pozsar and the Bank Policy Institute both warn of stress in money markets.",
                    "<b>Differ:</b> with the calm in money rates so far, and with Treasury's advisers, who saw room for $210bn of bills.",
                    "<b>What it does to our view:</b> the drain is the base case; the open question is whether it is orderly.",
                    "<b>What to prepare for:</b> a squeeze would hurt at first and then force the Fed to add reserves. Have cash for the second part."]),
    ("2019-09-23", ["<b>Agree:</b> the balance sheet has to grow again. Williams, Dudley, Gundlach, Bank of America and the Peterson Institute all say so, with sizes from $250bn to $400bn.",
                    "<b>Differ:</b> on the name and on the tool: outright purchases, a standing repo facility, or both.",
                    "<b>What it does to our view:</b> this is the change these pages have waited for since 2018. The loans are in place; the decision on purchases is not.",
                    "<b>The trade-off for the reader:</b> in January the first official words were the signal, not the formal plan. The same may be true now."]),
    ("2019-10-11", ["<b>Agree:</b> reserves were too low and the Fed is putting them back.",
                    "<b>Differ:</b> on the name. Williams says plumbing; Bank of America calls it equivalent to QE, El-Erian probably “QE lite”.",
                    "<b>What it does to our view:</b> the scheduled flows now point up for the first time since July, and the averages should follow within two months.",
                    "<b>What the name decides:</b> nothing for reserves. It may decide how long it lasts: plumbing stops when the pipe is full."]),
    ("2019-11-07", ["<b>Agree:</b> the balance sheet is growing at the fastest pace since the crisis, and year-end is the next test.",
                    "<b>Differ:</b> on whether it lifts shares. The Fed says bills are close to cash and change little; the market behaves as if they matter.",
                    "<b>What it does to our view:</b> it is on schedule. The averages have almost stopped falling.",
                    "<b>What to prepare for:</b> a squeeze at year-end would be met with more loans, so it is a reason to be liquid, not to be short."]),
    ("2019-11-22", ["<b>Agree:</b> Fed money is part of the rally. Morgan Stanley and Peter Boockvar say so, whatever the Fed calls it.",
                    "<b>Differ:</b> on year-end. Bank of America sees a risk of more pressure; dealers expect the loans to peak in December and to do the job.",
                    "<b>What it does to our view:</b> it is confirmed by the averages, late as always. From here the question is the pace in spring.",
                    "<b>The date in the dealers' numbers:</b> they expect purchases to slow from March. That is when this support gets weaker."]),
    ("2019-12-11", ["<b>Agree:</b> the turn of the year is the test, and the Fed is far better prepared than last time.",
                    "<b>Differ:</b> on whether it is enough. Pozsar expects stress that ends in “QE4”; Wells Fargo points out that the balance sheet is now growing.",
                    "<b>What it does to our view:</b> both outcomes add reserves. The difference is what happens to prices in between.",
                    "<b>The date in the dealers' numbers:</b> they expect bill purchases to slow from March. That matters more for the trend than the last day of December."]),
]

# ---------------------------------------------------------------------------------------------------------------
# The editions. "lead" follows the computed two-week moves in the summary; "now" follows the mechanical tilt.
# ---------------------------------------------------------------------------------------------------------------
EDITIONS = {
    "2019-01-03": dict(
        headline="A repo squeeze over year-end, with the runoff at full speed",
        lead="The year starts as the last one ended: the Fed lets up to $50bn a month go, and Powell calls it automatic [[press_dec18]]. <b>Repo rates jumped over the turn: SOFR was 3.00% on 31 December 2018 and 3.15% on 2 January</b>, 75bp above what the Fed pays on reserves. Banks were shrinking their books for the year-end count. The S&P 500 is at {spx}, 7% above its low of Christmas Eve and {spx_dd} under its record.",
        now="The reading went below neutral on 10 May 2018, with the S&P 500 at 2,698 and Bitcoin at $9,300; they are at {spx} and {btc}. After such a fall the easy part of the tilt is behind us. Treasury cash should fall by about {f_tga} by end-March, and one sentence from the Fed could end the drain. Keep the size the rule asks for, but do not press it."),
    "2019-01-17": dict(
        headline="Powell opens the door on the balance sheet; the drain goes on",
        lead="<b>On 4 January Powell said the Fed would change any part of its plans, the balance sheet included, if it got in the way of its goals</b> [[powell_jan4]]. Two weeks before, it was on automatic pilot. The S&P 500 gained 3.4% that day and is {spx_2w} in two weeks. The flows have not changed: reserves had their year-end bounce, and Fed assets are still falling by about $40bn a month.",
        now="These pages said last year that the turn would come as a decision on the runoff. We have words, not yet a decision, and Powell still expects a much smaller balance sheet [[powell_jan10]]. The FOMC of 30 January is the test. Until then hold the size of the rule and write down what you would buy if the Fed puts it on paper."),
    "2019-01-31": dict(
        headline="The Fed puts it in writing: patient on rates, ready to adjust the runoff",
        lead="<b>On Wednesday the Fed said it is prepared to adjust any of the details of the runoff</b> [[norm_jan]], and Powell expects it to end sooner, with a larger balance sheet, than earlier estimates said [[press_jan]]. The word “patient” replaced the talk of more hikes [[fomc_jan]]. The S&P 500 is {spx_2w} in two weeks and {spx_dd} under its record. Treasury's new plan has $320bn at end-March and $300bn at end-June [[tsy_jan]].",
        now="This is the trigger these pages named last year. <b>The rule is mechanical and stays below neutral, because the averages are still falling. But this is where it is at its weakest:</b> it measures the drain of the last months, and the Fed has just said that the drain will be shorter. If you follow it, follow it lightly: no shorts, and no selling of what you want to own when the runoff ends."),
    "2019-02-14": dict(
        headline="Treasury starts to hand cash back while the runoff goes on",
        lead="Treasury spent {tga_2w_abs} net and more than paid for the {assets_2w_abs} the Fed let go. More should follow: refunds are due, and the debt limit comes back after 1 March, which keeps Treasury from building cash [[ref_jan]]. The S&P 500 is at {spx}. <b>It has made up about two thirds of its fall from September to Christmas without any help from Fed assets.</b>",
        now="Shares moved on what the Fed said on 30 January, not on flows. The next few weeks bring both: refunds lift liquidity, and the minutes on 20 February will show how far the plan to stop the runoff has come. Below neutral is still the rule, and it is costing money; the averages are slow to see a turn that starts with words."),
    "2019-02-28": dict(
        headline="Treasury spends $109bn and hides the biggest fortnight of runoff",
        lead="<b>Fed assets fell {assets_2w_abs} in two weeks, the most since the runoff began, and it hardly showed, because Treasury paid out twice as much.</b> Almost all officials now want to announce a plan to stop the runoff later this year [[min_jan]], and Powell told Congress on Tuesday that the Fed can now evaluate the timing [[powell_feb]]. The S&P 500 is {spx_13w} in 13 weeks.",
        now="Two different things are going on. The lift from Treasury is borrowed and turns at the April tax date. The end of the runoff is real and comes later. If you want to add for the second, do not do it because of the first: the calmer moment to buy is after the tax date, when the weekly numbers look worst."),
    "2019-03-14": dict(
        headline="Liquidity at its high for the spring; taxes come next",
        lead="Refunds took Treasury cash down to $214bn on 6 March, and net liquidity is {nl_13w} against 13 weeks ago. Powell said last Friday that the Fed is well along with a plan to end the runoff later this year [[powell_mar]]. The ECB announced new two-year loans for banks from September [[ecb_mar]]. <b>The next FOMC is on Wednesday and should bring the date.</b>",
        now="The number looks good for a reason that ends in four weeks. Treasury wants {target} at end-March, {f_tga} more than now, and 15 April brings the biggest inflow of the year. A strong FOMC next week is priced in part: the S&P 500 is {spx_13w} in 13 weeks. Do not chase it with money you may need in late April."),
    "2019-03-28": dict(
        headline="The end of the runoff has a date: September",
        lead="<b>On 20 March the Fed halved the Treasury cap from May and set the end of the runoff for the end of September</b> [[norm_mar]]. The median official sees no hike this year [[dots_mar]]. The bond market took it as a warning: the 10-year yield is at {y10}, the lowest since December 2017. Meanwhile mid-March debt sales and taxes took {tga_2w_abs} back into Treasury's account.",
        now="A date for the end is not yet a rise. On the published plan the Fed still takes about {f_run} by end-June, and the April tax date comes first. What has changed is the horizon: the drain now has an end you can put in a calendar. The rule stays below neutral; plan the way back for the summer, not for next week."),
    "2019-04-11": dict(
        headline="Calm before the biggest tax week of the year",
        lead="Treasury spent {tga_2w_abs} ahead of the tax date. <b>Bitcoin jumped 18% on 2 April and is {btc_2w} in two weeks</b>, with no matching news on liquidity. The S&P 500 is {spx_dd} below its record. The March minutes say the New York desk expects reserves to fall to a new low of about $1.4tn by early May [[min_mar]], and fed funds already trade {ei_abs} above the rate on reserves.",
        now="Monday is 15 April. Treasury cash rose by $115bn in two weeks at last year's date and by $152bn in 2017. This is a bad week to buy on a good chart. If shares and Bitcoin hold through the drain, that is information: it means the market is looking past it to September, and it would be an argument for a lighter touch than the rule."),
    "2019-04-25": dict(
        headline="The tax date takes $153bn; shares set a record on the lowest liquidity since 2013",
        lead="<b>Net liquidity fell {nl_2w_abs} in two weeks to {nl}, the lowest since July 2013.</b> Nearly all of it is taxes. Reserves are at their lowest since October 2012 and fed funds at {effr}, 4bp above the rate on reserves. Shares did not care: the S&P 500 closed at a record 2,934 on Tuesday. Next week brings Treasury's new cash targets and the FOMC.",
        now="Since the reading went below neutral on 10 May 2018 the S&P 500 has returned 8.5%, and since the start of this year 17%. That is what the rule has cost in shares, and it is time to say it plainly. It does not make this print bullish, but selling after it would be late: tax cash is spent again in May and June. <b>If you are underweight, this is the season to close part of the gap, not to widen it.</b>"),
    "2019-05-09": dict(
        headline="The Fed repairs its plumbing again; Treasury plans to run on empty",
        lead="Fed funds reached 2.45%, so on 1 May the Fed cut the rate on reserves by 5bp, the third technical fix in a year [[note_may]]. <b>Treasury plans to let its cash fall to $85bn by end-September</b>, because the debt limit leaves it no choice [[tsy_apr]]. The runoff slows to $35bn a month from this month. Tariffs on $200bn of Chinese goods go from 10% to 25% tomorrow [[tariff_may]], and the S&P 500 is {spx_dd} off its record.",
        now="The next four months look better than the last twelve: a slower drain from the Fed and a large lift from Treasury. It is borrowed, and it is paid back when Congress acts. The averages are still falling by about 1% every 20 days, so the rule does not move yet. If tariffs give you a lower price in the coming weeks, the flows are no longer an argument against using it."),
    "2019-05-23": dict(
        headline="Treasury covers the runoff, and Bitcoin runs far ahead of both",
        lead="Treasury spent {tga_2w_abs} and the Fed took {assets_2w_abs}. The May minutes show that the tax date had pushed Treasury's account above $400bn [[min_may]]; it is {tga} now. The S&P 500 lost 2.4% on 13 May on tariffs and is {spx_dd} below its record. <b>Bitcoin is {btc_13w} in 13 weeks, while net liquidity has moved {nl_13w}.</b>",
        now="Bitcoin is the asset this page expects to follow liquidity most closely, and it is doing the opposite. That is evidence against the rule, and you should weigh it. One reading is that Bitcoin trades the end of the runoff ahead of time, as it traded the end of easy money in 2018. Another is that it is a small market with its own cycle. Either way, do not add at this speed."),
    "2019-06-06": dict(
        headline="Powell will “act as appropriate”; the bond market has already cut",
        lead="Powell said on Tuesday that the Fed will act as appropriate to sustain the expansion [[powell_jun]], and the S&P 500 had its best day since January. <b>The 2-year yield is at {y2}, far below the Fed's range of 2.25–2.50%: the bond market has priced several cuts.</b> Under the surface Treasury paid out another {tga_2w_abs}, which more than covered the runoff.",
        now="Net liquidity is up by about $120bn since the tax date and all of that comes from Treasury. The next tax date is 17 June and takes some of it back. A cut would help shares; it would not add liquidity. What would is an earlier end to the runoff, and a Fed that cuts while it drains would find that hard to explain. Watch the 19 June meeting for that sentence."),
    "2019-06-20": dict(
        headline="The Fed leans towards a cut, and the averages are close to turning",
        lead="The June tax date took {tga_2w_abs}. On Wednesday the Fed dropped “patient”, and eight of 17 officials now see a cut this year [[dots_jun]]. The 10-year yield is at {y10}, the lowest since November 2016. The S&P 500 is within {spx_dd} of its record and Bitcoin is at {btc}. <b>The 100-day average is falling by only {s100_chg} in 20 days, inside our hurdle.</b>",
        now="For the first time this year the scheduled flows would turn the 100-day average UP. Read the small print: it depends on Treasury letting its cash fall to $85bn by end-September [[tsy_apr]], and that depends on there being no debt-limit deal. The plan is a lift of about {f_tga}; a deal turns it into a drain. So do not wait for the average with new money, and do not chase it either."),
    "2019-07-05": dict(
        headline="Record shares, and a summer lift on Treasury's account",
        lead="This edition is a day late because of the holiday. The S&P 500 closed at a record {spx} on Wednesday. Bitcoin touched $12,903 on 26 June and is at {btc}. Treasury spent {tga_2w_abs} after the tax date and is down to {tga}. <b>Money rates did not calm down with it:</b> fed funds average {ei_abs} above the rate on reserves and SOFR {si}.",
        now="Shares have earned 11% since 10 May 2018 with this page below neutral, and Bitcoin has made up its loss and more. The tilt has been wrong for the first half of this year. The reason to keep it now is a different one from last year's: the lift under this market is Treasury's cash, and there is only about {tga} of it. After a deal the direction changes within weeks."),
    "2019-07-18": dict(
        headline="Treasury could run out of cash in early September",
        lead="<b>Secretary Mnuchin has written to Congress that in one scenario the money runs out in early September</b> [[mnuchin]]. That makes a deal likely before the summer recess, and with it a quick rebuild of Treasury's account. Powell told Congress that the case for easier policy has become stronger [[powell_jul]]. The S&P 500 is {spx_dd} under its record of 15 July; Bitcoin is {btc_2w} in two weeks.",
        now="The calendar ahead has three dates: Treasury's new cash targets on 29 July, the FOMC on the 31st, and a deal somewhere around them. The market looks at the second. <b>For liquidity the first and the third matter more, and both point down.</b> If you added risk on the summer lift, the time to take it back to the size of the rule is before the deal."),
    "2019-08-01": dict(
        headline="First cut since 2008, the runoff is over, and Treasury wants $170bn back",
        lead="On Wednesday the Fed cut rates by a quarter point and ended the runoff two months early [[fomc_jul]]. Powell called it a midcycle adjustment [[press_jul]] and the S&P 500 lost 1.1%. <b>The bigger number came two days before: Treasury wants {target} of cash at end-September, after $85bn in the April plan</b> [[tsy_jul]]. The House has voted to suspend the debt limit.",
        now="This is the clearest case of the year for looking at the flows and not at the headline. The Fed has stopped taking about $35bn a month; Treasury is about to take about {f_tga} in eight weeks. Reserves are {reserves}, and at $1.46tn in early May fed funds were already straining. Hold below-neutral size into September, and keep cash: if the drain breaks something, the Fed will have to add."),
    "2019-08-15": dict(
        headline="A bad fortnight for shares, with the big drain still ahead",
        lead="The new tariffs announced on 1 August [[tariff_aug]] and a weaker yuan cost the S&P 500 3.0% on 5 August, and it lost another 2.9% on Wednesday. The 10-year yield is {y10} and the gap to the 2-year only {curve}, the smallest in our data. <b>None of this was liquidity: net liquidity rose {nl_2w_abs}</b>, because Treasury has not started to rebuild. It holds {tga} and wants {target} in six weeks.",
        now="The debt limit was suspended on 2 August [[bba19]], so the rebuild can start any day. Shares have fallen before the drain, not because of it. That argues against selling into this fall and against buying it with both hands: {f_tga} still has to come out of the market by end-September. Set your orders for the second half of September, not for this week."),
    "2019-08-29": dict(
        headline="A month to find $200bn, with the yield curve below zero",
        lead="<b>The 10-year yield has closed below the 2-year since Tuesday</b>; it is at {y10}, the lowest since July 2016. Powell gave no new signal at Jackson Hole [[jh]], and the S&P 500 lost 2.6% that day on new tariffs. Fed assets fell {assets_2w_abs} although the runoff is over: a last batch of mortgage bonds left the books. Treasury has begun to rebuild and holds {tga}.",
        now="Everything about September is known except how the market takes it. Treasury wants {f_tga} more by the end of the month, taxes and new bonds are paid for on the 16th, and the July minutes say reserves should decline appreciably [[min_jul]]. With reserves at {reserves} there is less room than before the April tax date. <b>Stay below neutral, stay liquid, and avoid leverage that has to be rolled in the middle of the month.</b>"),
    "2019-09-12": dict(
        headline="Treasury needs $166bn in two weeks, and the crunch day is Monday",
        lead="Treasury holds {tga} and wants {target} at month-end [[tsy_jul]]. <b>On Monday, 16 September, company taxes and new Treasuries are paid for on the same day.</b> Reserves are {reserves}, the lowest since 2012. The ECB cut its rate today and will buy €20bn of bonds a month from November [[ecb_sep]]. The S&P 500 is less than 1% below its record.",
        now="Markets are calm: SOFR averages only {si} against the rate on reserves. The same was true in mid-December, two weeks before a repo squeeze. The FOMC on Wednesday will be about rates; what matters here is where repo trades on Monday and Tuesday. <b>If it jumps, do not read it as a crisis of the banks. It would be the sign that reserves are too low, and the Fed can fix that by adding.</b>"),
    "2019-09-26": dict(
        headline="Repo rates hit 5%, and the Fed lends again for the first time since the crisis",
        lead="<b>On 17 September SOFR was 5.25% and fed funds left the Fed's range.</b> Taxes and new debt had taken Treasury cash up by more than $100bn, and reserves fell to $1.385tn. The New York Fed started to lend that morning [[repo_17]] and now offers at least $75bn every day [[repo_20]]. The Fed also cut rates on the 18th [[fomc_sep]]. Bitcoin lost 12% on Tuesday and is {btc_2w} in two weeks.",
        now="The rule says below neutral, and the scheduled flows to year-end still point down. But this is the event these pages have been waiting for. Powell says the balance sheet may have to grow earlier than thought [[press_sep]]. In January we waited for the formal decision and missed most of the move. <b>This time treat an official word on growing the balance sheet as the signal, and have your list ready.</b>",
        shape="The Fed's own answer is not in this arithmetic: any decision to buy securities would come on top."),
    "2019-10-10": dict(
        headline="Net liquidity jumps $99bn on Fed loans, and Powell says the balance sheet will grow",
        lead="<b>On Tuesday Powell said the Fed will soon announce measures to add reserves over time: “That time is now upon us”</b> [[powell_oct]]. Its assets are already {assets_lo} above the low of August, almost all of it since mid-September and most of it repo loans. The minutes, out on Wednesday, show officials preparing for it [[min_sep]]. The S&P 500 is {spx_dd} below its record.",
        now="This is the official word we asked for two weeks ago. The averages have not turned and the rule stays below neutral. It follows the last three months, and the next three will be different. If you have been underweight since 2018, <b>start to close the gap now, in steps, and finish when the averages confirm.</b> What is missing is the size; it may come within days.",
        shape="Powell's announcement is not in this arithmetic, because it has no size and no date yet. It can only move the result up."),
    "2019-10-24": dict(
        headline="The Fed buys $60bn of bills a month; for now Treasury takes it all",
        lead="<b>On 11 October the Fed decided to buy about $60bn of Treasury bills a month, into the second quarter of 2020</b> [[bills_ny]]. The first {bills} are in. Net liquidity fell all the same, because Treasury took {tga_2w_abs} into its account. The New York Fed raised its daily repo offer to at least $120bn from today [[repo_oct23]]. The S&P 500 is within {spx_dd} of its record; Bitcoin is at {btc}, its lowest since May.",
        now="For the first time since July the scheduled flows point UP, and this time it does not depend on a debt-limit fight. The averages still say DOWN and will take weeks to turn. The rule is late by design; you do not have to be. <b>A step towards neutral now, with the rest when the 100-day average turns, is a fair way to use both.</b>"),
    "2019-11-07": dict(
        headline="Third cut, record shares, and Fed assets above $4tn again",
        lead="The Fed cut its range to 1.50–1.75% on 30 October and signalled a pause [[press_oct]]. <b>Its assets are {assets3}, {assets_lo} above the August low</b>: {repo} of repo loans and {bills} of bills. The S&P 500 set a record on Monday. Bitcoin gained 17% on 25 October alone. Treasury's plan has $410bn at end-December and $400bn at end-March [[tsy_oct]], so there is no second rebuild in sight.",
        now="The three averages have almost stopped falling, and on the scheduled flows the 100-day turns UP before year-end. The S&P 500 has returned 14% since the reading went below neutral on 10 May 2018, and Bitcoin is back where it was: the tilt spared you a deep fall on the way and earned nothing over the whole period. There is no case left for being more cautious than the rule, and a fair one for being less."),
    "2019-11-21": dict(
        headline="The averages have stopped falling",
        lead="A quiet fortnight: the first bill purchases replaced repo loans that ran off, and Treasury gave back {tga_2w_abs}. <b>Fed funds are level with the rate on reserves again, for the first time since March.</b> Powell calls the purchases purely technical [[powell_nov]] and the New York Fed is setting up loans that run past year-end [[repo_nov14]]. The S&P 500 made its last record on Monday.",
        now="The 100-day average is up {s100_chg} in 20 days, under the hurdle of 0.25% but no longer down. The rule still says below neutral, for perhaps one or two weeks more. Do not make a stand on it. If you go to neutral today instead of when the line is crossed, you give up a formality and gain a calmer entry before the year-end headlines."),
    "2019-12-05": dict(
        headline="The first UP turn in almost two years; the tilt goes back to neutral",
        lead="<b>The 100-day average turned UP on {s100_since} and the 150-day on {s150_since}.</b> The 100-day had been DOWN since January 2018. Net liquidity is the highest since March. Bill purchases have reached {bills}, and {repo} of repo loans are out. The S&P 500 is {spx_dd} below its record of 27 November; Bitcoin is {btc_13w} in 13 weeks.",
        now="The account of the below-neutral period, from 10 May 2018: the S&P 500 returned 15% and Bitcoin −23%. The rule helped in what depends most on liquidity and cost money in shares. From here it asks for neutral size. The 200-day average, still DOWN by its last signal, should follow in the new year. Year-end can bring a scare in repo; with the Fed lending, treat it as noise unless SOFR stays high."),
    "2019-12-19": dict(
        headline="The Fed floods the turn of the year",
        lead="<b>The New York Fed offers at least $150bn overnight for 31 December and 2 January, and more in term loans</b> [[repo_dec12]]. This week's tax date, the kind that broke the repo market in September, passed quietly: SOFR averages {si} against the rate on reserves. The Fed sees no rate change in 2020 [[dots_dec]], and Washington and Beijing announced a first trade agreement on 13 December [[phase1]]. The S&P 500 set a record on Tuesday.",
        now="Two averages are UP and the third is no longer falling, so above neutral may follow within weeks. The S&P 500 has gained 27% since 2 January. Do not add in the last thin days of the year. <b>The better moment is January:</b> loans run off, net liquidity dips, and the $60bn a month of bill purchases goes on. The date to be careful with is spring, when dealers expect the purchases to slow."),
}

INDEX_LEDE = "Twenty-six editions of the net liquidity dashboard, rebuilt for the evenings they would have been published: every second H.4.1 release from 3 January to 19 December 2019. Each page uses only the data, decisions and outside views that were public that evening."


def index_lessons(s, pct, bn):
    n, spx, btc, *_ = s["stats"]["below neutral"]
    return [
        f"<b>The tilt was wrong this year.</b> It stayed below neutral for {n} of {s['n']} editions, and over those the S&amp;P 500 returned {pct(spx)} and Bitcoin {pct(btc)}. The 100-day average turned UP on 26 November, after shares had risen 28% from the first edition. "
        "The rule measured the drain of the past months. It could not see that the Fed had already decided to end it.",
        "<b>Both turns came first as words.</b> Powell opened the door on 4 January and the FOMC put it in writing on the 30th; from the next day to the turn of the average the S&amp;P 500 gained 16% and Bitcoin doubled. "
        "On 8 October he said the balance sheet would grow again; the average followed seven weeks and 9% later. <b>What to take from it:</b> go to neutral at the first official change of words on the balance sheet, and leave only the step above neutral to the averages.",
        f"<b>The flow arithmetic pointed to the right date and the wrong number.</b> From 1 August it showed a drain of $170–220bn by end-September, and on 17 September repo rates hit 5%. As a forecast it was poor: a typical miss of {bn(s['med'], False)}, against {bn(s['med_none'], False)} for simply assuming no change, and the right direction in {s['hits']} of {s['n']} cases. "
        "It was too low 23 times out of 26. One reason can be corrected: on the last Wednesday of each quarter Treasury held $24–58bn less than its target for the last day. The other cannot: the Fed answered the squeeze with loans and bills.",
        "<b>The repo squeeze was a time to buy shares, not to sell them.</b> It forced the Fed to add. The S&amp;P 500 returned 9% in the 13 weeks after the 26 September edition. Bitcoin lost 12%.",
        "<b>Bitcoin did not follow liquidity.</b> It tripled by late June, with all three averages falling, and lost over 40% from its June peak to the end of the year while net liquidity recovered. One year does not settle it, but in 2019 it moved ahead of the Fed, not with it.",
        "<b>For today:</b> the set-up of late 2026 looks like autumn 2019. Reserves are close to the floor, the ON RRP is empty, bill purchases have restarted in small size, and the debt limit should bind in 2027. In 2019 the order was: a lift while the limit was binding, a deal on 2 August, a squeeze six weeks later, then a Fed that adds. "
        "If it repeats, the deal is the date to be smaller, and the squeeze after it is the time to buy.",
    ]


INDEX_FLOW = "Treasury's cash target, runoff at the caps (from October bill purchases at the announced pace), ON RRP at its median, repo loans unchanged"
INDEX_NOTE = ("“Two weeks” for the last edition runs to 2 January 2020, and its forecast period includes the crisis of March 2020, which explains the size of the miss and the fall in shares. Three things in this archive do come from later: the regime settings (average lengths, hurdle, 20-day window), which are those of the live dashboard; "
              "the choice of which outside views to quote, made in 2026 from pieces dated at the time; and the author's knowledge of what happened next. The build cuts the data at each edition and checks the dates in the texts and the publication date of every cited source. It cannot check tone, so read the advice in the texts with that in mind.")

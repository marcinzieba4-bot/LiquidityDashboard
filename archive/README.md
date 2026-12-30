# Archive: the dashboard as it looked at the time

`2018/`, `2019/`, `2021/`, `2022/`, `2023/`, `2024/`, `2025/`, `2026/` (26 editions each) and `2020/` (27) hold the net liquidity dashboard for every second H.4.1
release of the year, in the format of the live page. Open `<year>/index.html`: it lists the editions and, in a separate part
written with hindsight, scores how the calls turned out. 2026 ends with the release of 28 December; results that were not known by
then are shown as "open" and left out of all sums. Extend the data files and rebuild the year to fill them in.

## No look-ahead

Each edition is written as of the evening of its H.4.1 release (normally Thursday, about 16:30 New York).

- **Balance sheet data** are the first prints from the original H.4.1 releases, not today's revised series.
- **Prices** stop at the last close up to that Wednesday.
- **Policy facts** carry the date they were published. The builder stops with `LOOK-AHEAD` if an edition cites
  something published later, or if its text mentions a later date that was not on a public schedule by then.
- **Outside views** are quoted only if they were dated on or before the edition.

Three things do come from later:

- the regime settings (100/150/200 days, 0.25% hurdle, 20-day window) are those of the live dashboard;
- the outside views were searched for in 2026, so which ones were picked may carry hindsight;
- the texts were written in 2026. The builder checks dates and sources, not tone.

One data gap: the H.4.1 for 24 December 2014 was filled from FRED. It affects chart history only.

## Files

- `build_archive.py` builds one year: `python3 archive/build_archive.py 2019`. It works offline from `data/`.
- `notes_2018.py`, `notes_2019.py`, `notes_2020.py`, `notes_2021.py`, `notes_2022.py`, `notes_2023.py`, `notes_2024.py`, `notes_2025.py` and `notes_2026.py` are everything written by hand: dated facts, cash targets, calendar, outside views, and the read of each edition.
- `../dist/archive.html` lists all editions by year and month. The builder rewrites it on every run, and the
  Archives button on the site reads it, so a new year shows up there after the next deploy.
- `template.html` is the live page's layout and charts, adapted to the archive.
- `data/h41_first_print.csv`: weekly H.4.1 levels in $ million with release dates, June 2012 to December 2026. Everything after an edition's date is cut off before the page is built.
- `data/h41_lending.csv`: loans, dollar swaps and lending facilities from the same releases, December 2019 to December 2026. From January 2023 also the discount window, the Bank Term Funding Program and the loans to banks taken over by the FDIC (`window`, `btfp`, `fdic`). Used in the texts of 2020 to 2026.
- `data/market.csv`: S&P 500 (Cboe); yields, fed funds, SOFR and the rate on excess reserves (FRED); Bitcoin from FRED (`CBBTCUSD`) to
  8 September 2024 and from Coinbase's daily candles (UTC close) after that. From 9 September 2024 to 3 November 2025 (and again from 4 December 2026)
  the FRED series gives each day the close of the next day, which is a look-ahead of one day. Before that the two agree but for a few single days. The
  2024 pages from 19 September on and the 2024 review were rebuilt with the corrected prices when 2025 was added.

## The mechanical parts

- **Tilt**: above neutral when all three averages are UP, below neutral when all three are DOWN, otherwise neutral.
- **Scheduled-flow forecast**: Treasury's published cash target for the next quarter-end, runoff at the caps, and
  the ON RRP going back to its 13-week median. From October 2019 bill purchases at the announced pace replace the
  runoff (a negative cap in `CAPS`), and repo loans are taken as staying at that day's size.
- **Spring 2020**: from 23 March to 10 June the Fed announced its purchases one week at a time. `BUYS` in `notes_2020.py`
  lists them by day with the date they were announced, and only those already announced are counted. Mortgage bonds are
  left out, so these forecasts are a floor. `FED_FLOW` is the sentence that explains it on the page.
- **2021**: purchases of $120bn a month, then the published taper from November on. Treasury's cash targets for the end of
  September and December assumed a higher debt limit; the forecast uses them as published. `RRP_TAG` replaces the label
  "period-end balances" on the ON RRP tile, because the balances of 2021 stayed all the time.
- **2022**: purchases until March, then no change until the Fed published the runoff on 4 May ($47.5bn a month from June, $95bn from
  September). The forecast takes the caps in full, although mortgage bonds never reached theirs, so it overstates the runoff a little.
  The cash targets for the end of December and March assumed a higher debt limit; the forecast uses them as published.
- **2023**: runoff at the full caps ($95bn a month) all year, although mortgage bonds never reached theirs. The Fed's loans to banks are taken
  as unchanged. The cash targets for the end of March and June assumed a higher debt limit; the forecast uses them as published until
  Treasury set a new one for June after the deal. The ON RRP fell all summer and autumn, so its 13-week median makes the forecasts from June on too low.
- **2024**: runoff at the full caps, $95bn a month until May and $60bn from June, when the Fed cut the cap for Treasuries to $25bn. Mortgage
  bonds never reached their $35bn, so the forecast overstates the runoff. Loans of the Bank Term Funding Program are taken as unchanged,
  although the banks paid them back during the year. The cash target for the end of March 2025 assumed a higher or suspended debt limit; the last
  forecast uses it as published, and Treasury spent its cash instead.
- **2025**: runoff at the caps, $60bn a month until March and $40bn from April, when the Fed cut the cap for Treasuries to $5bn. Mortgage bonds
  brought about $15bn of their $35bn. The runoff ends on 1 December, and from 12 December bill purchases of $40bn a month take its place. The
  cash targets until the end of June assumed a higher debt limit; the forecasts use them as published, the texts say each time that Treasury
  cannot reach them, and the year review shows what a floor of $300bn in place of the target would have given.
- **2026**: bill purchases at the pace that the New York Fed announces for one month at a time: about $40bn until 13 April, $25bn until 13 May,
  $10bn until 13 August, nothing beyond replacing what falls due until 13 December, then $10bn. The last pace known is carried on to the end
  of the quarter. Mortgage bonds that fall due go into bills, which changes nothing in the sum. No debt limit was in the way, so the cash
  targets are used as published. The forecasts from 17 September on run to quarter-ends that had no release yet.

## Another year, or weekly

Extend the two data files, then write `notes_<year>.py` with the same names as `notes_2018.py`. The dates in its
`EDITIONS` decide the rhythm. For weekly editions also change the "two weeks" comparisons and labels, which are
fixed in `build_archive.py`.

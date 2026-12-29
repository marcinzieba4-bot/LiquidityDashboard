# LiquidityDashboard

Net Liquidity dashboard, live at **zembihf.xyz → Research → Liquidity Dashboard**
(direct: https://zembihf.xyz/research/liquidity/).

Net liquidity = Fed total assets (WALCL) − Treasury General Account (WDTGAL, Wednesday level) − overnight reverse
repos with others (WLRRAL − WLRRAFOIAL). H.4.1 Wednesday levels from FRED, shown from 2017.

Bitcoin comes from FRED (CBBTCUSD) to 8 September 2024 and from Coinbase's daily candles (UTC close) after that. FRED's
series gave each day the close of the next day from 9 September 2024 to 3 November 2025, and again from 4 December 2026.

Between H.4.1 releases the page adds a daily estimate: Fed assets held at the last Wednesday level,
Treasury cash from the Daily Treasury Statement (fiscaldata.treasury.gov), ON RRP from FRED. So a
rebuild on any day moves the page forward, not only on Thursdays.

## Files

- `build.py` fetches the FRED series with curl (no API key; Python's own downloader is refused here) and writes `dist/index.html` from `template.html`.
- `template.html` is the whole page: layout, charts, regime logic and the commentary.
- `deploy_site.py` uploads the page and the archive to S3. On first run it adds the Research tab and its "Latest Report | Archives" buttons (years, then months, then editions), copied from the Cycle Analyzer tab.
- `dist/` is the last build of the page, plus `archive.html`, the list of editions that the Archives button reads.
- `archive/` holds past editions rebuilt without look-ahead, 2018 to 2025 (every second week). See `archive/README.md`. On the site under Research → Liquidity Dashboard → Archives.

## Weekly refresh

The H.4.1 comes out on Thursday, about 16:30 New York time.

```bash
python3 build.py
```

```bash
python3 deploy_site.py --dry-run
```

```bash
python3 deploy_site.py
```

Deploy needs `boto3` and the `AWS_Key` / `AWS_Pass` variables. It backs up every file it overwrites
under `veerock-site/backups/<UTC>-` and invalidates `/research/*`.

The numbers and charts refresh from data. The policy commentary (the driver cards, the calendar, the
Fed-stance and rates sections, and the Treasury cash targets of $850bn / $1.00tn) is written by hand
in `template.html` as of 16 December 2026 (after the 9 December hike and the 14 December restart of
bill purchases). Update it after each FOMC
meeting and each quarterly refunding. The "What others are saying" section (outside forecasts,
speculation and rumours, each tagged by how solid it is) is also hand-written: collected 9 December 2026, checked against events on 16 December.
On 29 December 2026 only the sentences on Treasury cash were brought up to date.

## Regime rule

A regime is the direction of the moving average of net liquidity. The raw slope flips sign every few
weeks at any length (61 / 49 / 53 flips since 2017 for SMA 100 / 150 / 200), because the data is
weekly. So a turn is confirmed only when the average has moved more than 0.25% over 20 trading days
against the old direction. With that hurdle:

| Smoother | Regimes since 2017 | Shortest | Longest |
|---|---|---|---|
| SMA 100 (default) | 15 | 2.1 months | 1.9 years |
| SMA 150 | 12 | 1.6 months | 2.3 years |
| SMA 200 | 10 | 3.4 months | 2.2 years |

SMA 100 is the default because it calls turns two to four months earlier than SMA 200. The page has
a switch for all three.

## Publish log

- 2026-12-09 08:03 UTC: first publish. Page `research/liquidity/index.html`; Research chunk
  `page-9c6ed5bb56e95d3e.js` → `page-d3dd9716db72b16c.js`; `research/index.html` and
  `research/index.txt` repointed. Backups under `veerock-site/backups/20261209T080334Z-`. To undo the
  tab, copy those two backups back and invalidate `/research/*`.
- 2026-12-09 08:40 UTC: added "What others are saying" (SMBC, Goldman, NY Fed, independent analysts,
  rumours) and the debt-ceiling scenario in the calendar and takeaways. Page only; tab unchanged.
- 2026-12-16: weekly refresh. H.4.1 to 9 Dec (net liquidity $5.875tn). Commentary updated for the hike
  to 4.00–4.25% and the restart of bill purchases ($10bn, 14 Dec–14 Jan). `build.py` now downloads with curl.
- 2026-12-16 (second publish): Treasury cash switched from the weekly average (WTREGEN) to the
  Wednesday level (WDTGAL) to match the other series, reserves likewise (WRBWFRBL); added the daily
  estimate after the last H.4.1 (to 14 Dec at this build).
- 2026-12-27 16:12 UTC: archive published (52 editions of 2018 and 2019, two year reviews, `archive.html`) with the
  "Latest Report | Archives" buttons in the tab. Research chunk `page-d3dd9716db72b16c.js` → `page-9f2aea59816f9dbd.js`;
  `research/index.html` and `research/index.txt` repointed. Backups under `veerock-site/backups/20261227T161158Z-`. To undo
  the buttons, copy those two backups back and invalidate `/research/*`. The dashboard page itself is unchanged.
- 2026-12-28 11:12 UTC: archive extended by 2020 (27 editions and the year review); `archive.html` lists it, and the
  Archives button shows the year. No change to the Research chunk or the dashboard page. The only live files overwritten
  were `archive.html` and the identical dashboard page; backups under `veerock-site/backups/20261228T111205Z-`.
- 2026-12-28 11:56 UTC: archive extended by 2021 (26 editions and the year review); `archive.html` lists it, and the
  Archives button shows the year. No change to the Research chunk or the dashboard page. The only live files overwritten
  were `archive.html` and the identical dashboard page; backups under `veerock-site/backups/20261228T115630Z-`.
- 2026-12-28 13:40 UTC: archive extended by 2022 (26 editions and the year review); `archive.html` lists it, and the
  Archives button shows the year. No change to the Research chunk or the dashboard page. The only live files overwritten
  were `archive.html` and the identical dashboard page; backups under `veerock-site/backups/20261228T134014Z-`.
- 2026-12-28 14:40 UTC: archive extended by 2023 (26 editions and the year review); `archive.html` lists it, and the
  Archives button shows the year. No change to the Research chunk or the dashboard page. The only live files overwritten
  were `archive.html` and the identical dashboard page; backups under `veerock-site/backups/20261228T144024Z-`.
- 2026-12-28 15:18 UTC: archive extended by 2024 (26 editions and the year review); `archive.html` lists it, and the
  Archives button shows the year. No change to the Research chunk or the dashboard page. The only live files overwritten
  were `archive.html` and the identical dashboard page; backups under `veerock-site/backups/20261228T151828Z-`.
- 2026-12-29 11:06 UTC: archive extended by 2025 (26 editions and the year review); `archive.html` lists it, and the
  Archives button shows the year. Eight editions of 2024 (from 19 September on) and the 2024 review replaced, because their Bitcoin
  prices were one day ahead (see `archive/README.md`). No change to the Research chunk or the dashboard page. The only live files
  overwritten were these nine, `archive.html` and the identical dashboard page; backups under `veerock-site/backups/20261229T110655Z-`.
- 2026-12-29 11:15 UTC: dashboard page only. Bitcoin from Coinbase since 9 September 2024 (FRED's dates were a day ahead), data
  to the H.4.1 of 23 December and Treasury cash to 24 December. Bitcoin's yearly return under SMA 100 is now +169% in UP and −12% in
  DOWN regimes (before: +171% and −15%). Backup under `veerock-site/backups/20261229T111509Z-`.

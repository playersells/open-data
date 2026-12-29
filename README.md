# PlayerSells Open Data

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23201221.svg)](https://doi.org/10.5281/zenodo.23201221)

Aggregate measurements of social and streaming platforms and of account sale prices, collected by [PlayerSells](https://playersells.com) with its own crawlers and marketplace records and published here under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Every number in this repository is also published on playersells.com, on the page linked from each dataset. The files hold totals, shares and percentiles only: no account lists, no channel names, no personal data.

| Dataset | What it measures | Measured |
|---|---|---|
| [social-follower-percentiles-2026-10](datasets/social-follower-percentiles-2026-10) | Followers or subscribers at every percentile on X, Bluesky, Telegram, TikTok, YouTube, Kick and Twitch | 5 Oct 2026 |
| [kick-twitch-category-viewing-2026-09-26](datasets/kick-twitch-category-viewing-2026-09-26) | Share of concurrent viewing by category on Kick and Twitch, gambling included | 26 Sep to 2 Oct 2026 |
| [kick-twitch-simulcasting-2026-09-28](datasets/kick-twitch-simulcasting-2026-09-28) | Streamers live on Kick and Twitch at once, and where their viewers watched | 28 Sep to 4 Oct 2026 |
| [telegram-subscriber-change-2026-08-to-10](datasets/telegram-subscriber-change-2026-08-to-10) | Share of Telegram channels that lost subscribers, by topic and size | Aug to Oct 2026 |
| [telegram-reach-benchmarks-2026-10](datasets/telegram-reach-benchmarks-2026-10) | Views per subscriber for 139,115 Telegram channels, by size band and niche | 3 Oct 2026 |
| [x-reach-per-follower-premium-2026](datasets/x-reach-per-follower-premium-2026) | X post views per follower by account size, Premium against no badge | Aug to Oct 2026 |
| [x-engagement-benchmarks-2026-10](datasets/x-engagement-benchmarks-2026-10) | X engagement rate percentiles by follower band, plus posting pattern effects | 30 days to 7 Oct 2026 |
| [x-link-post-reach-2026-10](datasets/x-link-post-reach-2026-10) | Views on X posts with a link against the same account's posts without one, by size, topic and link placement | 15 Jul to 7 Oct 2026 |
| [x-account-sale-prices-2026-10](datasets/x-account-sale-prices-2026-10) | Final prices X accounts sold for in 187 completed escrow deals, by follower count, against asking prices | 21 May to 19 Oct 2026 |
| [youtube-view-count-change-2026-10](datasets/youtube-view-count-change-2026-10) | Public view gains of 3,565 large YouTube channels before and after first-frame view counting began on 24 Aug 2026 | 6 Jul to 19 Oct 2026 |
| [kick-twitch-simulcast-persistence-2026-10](datasets/kick-twitch-simulcast-persistence-2026-10) | The same Kick and Twitch simulcasters over four weeks: who simulcasts again the next week, who stops, and what they do next | 28 Sep to 26 Oct 2026 |
| [streamer-awards-2026-nominees-kick-twitch](datasets/streamer-awards-2026-nominees-kick-twitch) | Where the 2026 Streamer Awards nominees stream: Kick's share of their watch time against the most-watched English-language Kick and Twitch channels | 28 Sep to 2 Nov 2026 |
| [bluesky-election-night-2026-large-accounts](datasets/bluesky-election-night-2026-large-accounts) | Daily posts of 34,033 Bluesky accounts with 10,000+ followers around the 2026 US midterm election night, by topic, language, size and join date | 6 Oct to 11 Nov 2026 |
| [streamer-awards-2026-winners-watch-time](datasets/streamer-awards-2026-winners-watch-time) | 2026 Streamer Awards: winners against Kick and Twitch watch time in 28 categories, and Twitch follower growth around the ceremony | 1 Sep to 16 Nov 2026 |
| [iraq-telegram-block-2026-channel-views](datasets/iraq-telegram-block-2026-channel-views) | Iraq's Telegram block of 16 Nov 2026: views per post and subscribers of 169 Iraqi channels against other Arabic-language channels | 12 Oct to 27 Nov 2026 |
| [gta-vi-launch-kick-twitch-2026](datasets/gta-vi-launch-kick-twitch-2026) | The GTA VI launch on Kick and Twitch: GTA VI's share of Kick watch time day by day, what happened to GTA V, and how many GTA V streamers switched | 17 to 30 Nov 2026 |
| [game-awards-2026-nominees-kick-twitch](datasets/game-awards-2026-nominees-kick-twitch) | The Game Awards 2026 nominees on Kick and Twitch: watch time of the six Game of the Year nominees in the week before the show and over 14 weeks, plus the Best Independent Game nominees | 1 Sep to 7 Dec 2026 |
| [vevo-share-of-artist-youtube-channels-2026-12](datasets/vevo-share-of-artist-youtube-channels-2026-12) | How much of 126 artists' YouTube channel views sit on Vevo-hosted videos, by artist channel size, and the Vevo-hosted share of videos added by year | 1 Jan 2014 to 11 Dec 2026 |
| [kick-slots-viewer-counts-2026-09-to-12](datasets/kick-slots-viewer-counts-2026-09-to-12) | Kick slots watch time, hours streamed and viewer counts: share of Kick watch time by period and week, the four days the counts fell, and channels by viewer band | 2 Sep to 10 Dec 2026 |
| [iraq-telegram-block-2026-one-month](datasets/iraq-telegram-block-2026-one-month) | Iraq's Telegram block one month on: views per post of Iraqi channels in three ten-day windows, the weekly index up to 17 Dec (the extension came on 16 Dec), subscribers and posting frequency | 27 Oct to 17 Dec 2026 |
| [gta-v-vs-gta-vi-kick-twitch-2026-12](datasets/gta-v-vs-gta-vi-kick-twitch-2026-12) | GTA V against GTA VI a month after launch: hours watched on Kick by period, language and streamer group, and on Twitch's top streams by day | 21 Oct to 21 Dec 2026 |
| [christmas-2026-streaming-kick-twitch](datasets/christmas-2026-streaming-kick-twitch) | Streaming on Christmas 2026: watch time by day, audience change of channels that went live, live channels by language and the emptiest hours, on Kick and Twitch | 17 to 28 Dec 2026 |

Browse the catalogue, with download links and a citation line for every dataset, at [playersells.com/open-data](https://playersells.com/open-data).

Each dataset folder has the CSV files, a README with every column, the method and the limitations, and a `dataset-metadata.json` for Kaggle. Hugging Face dataset cards are in [`hf/`](hf).

## License and attribution

[CC BY 4.0](LICENSE). You may copy, adapt and redistribute the data, commercially or not, including in research, journalism and AI-generated answers, as long as you credit:

> Source: PlayerSells (https://playersells.com)

with a link, and say if you changed the numbers. To cite a specific dataset, use the line under "How to cite" in its README, or [`CITATION.cff`](CITATION.cff) for the whole collection.

The collection is archived on Zenodo. [10.5281/zenodo.23201221](https://doi.org/10.5281/zenodo.23201221) always resolves to the latest edition; this edition (2026.10) is [10.5281/zenodo.23201222](https://doi.org/10.5281/zenodo.23201222).

## What these numbers are and are not

- They come from PlayerSells' own crawlers, which read public profiles, public channel previews and public live directories. They describe what those crawlers read, not a census of any platform.
- The exception is `x-account-sale-prices-2026-10`, which comes from completed escrow deals on the PlayerSells marketplace: aggregates only, with no account, buyer or seller in the files.
- Counts are the ones the platforms display. Bots, embedded players and inflated counts cannot be separated out.
- Every dataset README lists its own sampling limits. Read them before quoting a figure.

## Rebuilding

```
python build.py            # rebuild every CSV and document from sources/
python build.py --refresh  # re-read the published pages and source files first
python build.py --stage    # also prepare dist/hf/<slug> and dist/kaggle/<slug> for upload
```

`build.py` uses only the Python standard library. After building it compares headline figures with the numbers published on playersells.com and fails if any of them moved.

## Contact

Questions, corrections or requests for a cut of the data: info@playersells.com

---
license: cc-by-4.0
pretty_name: "Game Awards 2026 nominees on Kick and Twitch: watch time of the six Game of the Year and five indie nominees"
language:
- en
tags:
- The-Game-Awards-2026
- Game-of-the-Year
- GTA-VI
- Kick
- Twitch
- livestreaming
- watch-time
size_categories:
- n<1K
configs:
- config_name: nominees_week_dec1_7
  data_files: "nominees_week_dec1_7.csv"
  default: true
- config_name: nominees_14_weeks
  data_files: "nominees_14_weeks.csv"
- config_name: best_independent_game_nominees
  data_files: "best_independent_game_nominees.csv"
---
# Game Awards 2026 nominees on Kick and Twitch: watch time of the six Game of the Year and five indie nominees

The Game Awards 2026 take place on 10 December 2026. This dataset has the watch time of the six Game of the Year nominees on Kick, where the sampler records every live channel, and on Twitch's top streams: reading by reading for 1 to 7 December, and by each channel's main category of the day for the 14 weeks from 1 September to 7 December. It also has Twitch's biggest day per nominee, the number of Kick channels that made each nominee their main game, and the Kick and Twitch watch time of the five Best Independent Game nominees. GTA VI drew 98.3% of the six nominees' Kick watch time and 90.6% of their Twitch top-stream watch time in the week of 1 to 7 December.

**Measured:** Watch time from 15-minute samples of Kick and Twitch, 1 September to 7 December 2026 (UTC); week table 1 to 7 December 2026  
**Publisher:** PlayerSells (https://playersells.com)  
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Attribution:** Source: PlayerSells (https://playersells.com)

## Where the numbers are published

- [GTA VI Drew 98% of Kick's GOTY Nominee Watch Time](https://playersells.com/learn/which-game-awards-2026-nominees-do-streamers-watch-kick-twitch-measured)

## Files

### `nominees_week_dec1_7.csv` (6 rows)

Kick and Twitch watch time of the six Game of the Year 2026 nominees, 1 to 7 December 2026, counted reading by reading, with ranks and each nominee's share of the six.

| Column | Type | Description |
|---|---|---|
| `nominee` | string | Game of the Year 2026 nominee |
| `kick_watch_hours` | integer | Watch time on Kick, hours, 1 to 7 December 2026 (every live channel) |
| `kick_rank` | integer | Rank among the six on Kick |
| `kick_share_of_six_pct` | number | Share of the six nominees' Kick watch time, percent (computed from the hours) |
| `twitch_top_streams_hours` | integer | Watch time on Twitch's top streams, hours, 1 to 7 December 2026 |
| `twitch_rank` | integer | Rank among the six on Twitch's top streams |
| `twitch_share_of_six_pct` | number | Share of the six nominees' Twitch top-stream watch time, percent (computed from the hours) |

### `nominees_14_weeks.csv` (6 rows)

Twitch top-stream watch time of the six Game of the Year 2026 nominees over the 14 weeks from 1 September to 7 December 2026, the biggest Twitch day of each, and how many Kick channels made each their main game on at least one day.

| Column | Type | Description |
|---|---|---|
| `nominee` | string | Game of the Year 2026 nominee |
| `twitch_top_streams_million_hours` | number | Watch time on Twitch's top streams, million hours, 1 September to 7 December 2026 |
| `twitch_share_of_six_pct` | number | Share of the six nominees' Twitch top-stream watch time, percent |
| `twitch_biggest_day_utc` | date | Day (UTC) with the most Twitch top-stream watch time for the nominee |
| `twitch_biggest_day_hours` | integer | Twitch top-stream watch time on that day, hours |
| `kick_channels_main_game_on_any_day` | integer | Kick channels whose main category was the nominee on at least one day, 1 September to 7 December 2026 |

### `best_independent_game_nominees.csv` (5 rows)

Kick and Twitch watch time of the five Best Independent Game 2026 nominees, 1 September to 7 December 2026, by each channel's main category of the day.

| Column | Type | Description |
|---|---|---|
| `nominee` | string | Best Independent Game 2026 nominee |
| `kick_hours` | integer | Watch time on Kick, hours |
| `kick_channels` | integer | Kick channels that made the nominee their main category on at least one day |
| `twitch_top_streams_hours` | integer | Watch time on Twitch's top streams, hours (empty if the game never appeared in the Twitch sample) |

## How it was measured

Samplers: the Kick sampler reads Kick's full live directory every 15 minutes and stores each channel's viewer count and category. The Twitch sampler reads the 30 most watched live streams of each category it tracks every 15 minutes, because Twitch's directory stops paging deeper. Each reading counts as 15 minutes of watch time per viewer.

Week table (nominees_week_dec1_7.csv): the raw readings are kept for about eight days, so 1 to 7 December is counted reading by reading, every reading under its own category. The two share columns are computed from the hours of the six nominees.

14-week tables (nominees_14_weeks.csv, best_independent_game_nominees.csv): the readings are rolled up into one record per channel and UTC day, which keeps the category the channel streamed most that day, so every channel-day is counted under its main category. The window is 1 September to 7 December 2026 (98 days).

Check: for 1 to 7 December, total watch time is identical by both methods (152.20 million hours on Kick, 213.08 million on Twitch's top streams). For GTA VI, The Legend of Zelda: Ocarina of Time and 007 First Light on Kick, and for every nominee on Twitch, the daily record was within 0.99 to 1.33 times the reading-by-reading count. For Resident Evil Requiem, Control Resonant and Phantom Blade Zero on Kick it undercounted (0.06, 0.25 and 0.41 times).

Nominee categories are matched by name. Aggregates only; the files hold hours, shares and channel counts and no channel is named.

## Limitations

- Kick 14-week hours use each channel's main category of the day. For Resident Evil Requiem, Control Resonant and Phantom Blade Zero they are lower bounds, because many Kick streamers played them for part of a day and spent the rest in another category. This applies to the Kick figures of those games in the 14-week tables; the 1 to 7 December table is counted reading by reading.
- Twitch figures cover only the 30 most watched streams of each category at each reading, so they are lower than Twitch's platform totals for big games like GTA VI. Categories the sampler does not track do not appear at all: the empty Twitch cells for three Best Independent Game nominees mean the game never appeared in the sample, not that nobody streamed it.
- The window starts on 1 September 2026. Nominees released earlier in the year, such as Resident Evil Requiem and 007 First Light, had their launch weeks outside it, so the 14-week figures measure what streamers played in the run-up to the show, not over each game's whole life.
- Category labels are set by streamers. On Twitch the Ocarina of Time remake shares a category with the 1998 original; Kick has a separate category for the remake, and only that one is counted. Some GTA VI streams sit in other categories.
- Viewer counts are the numbers the platforms show. They are not adjusted for bots or for people watching on more than one platform at once. YouTube is not measured.
- Watch time is not quality and is not a prediction of who wins. One big channel can move a nominee's Kick total.
- PlayerSells collects these numbers with its own crawlers. They describe what those crawlers read, not a census of any platform.
- Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. PlayerSells cannot separate real people from bots, embedded players or inflated counts.

## How to cite

PlayerSells (2026). *Game Awards 2026 nominees on Kick and Twitch: watch time of the six Game of the Year and five indie nominees*. https://playersells.com/learn/which-game-awards-2026-nominees-do-streamers-watch-kick-twitch-measured. Licensed under CC BY 4.0.

When you reuse these numbers, credit "Source: PlayerSells (https://playersells.com)" with a link.

Rebuild from source: `python build.py --refresh` in the repository root.

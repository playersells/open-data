---
license: cc-by-4.0
pretty_name: "GTA VI launch on Kick and Twitch, November 2026: daily watch time of GTA VI and GTA V"
language:
- en
tags:
- GTA-VI
- GTA-6
- Kick
- Twitch
- livestreaming
- watch-time
- GTA-V
size_categories:
- n<1K
configs:
- config_name: kick_daily
  data_files: "kick_daily.csv"
  default: true
- config_name: kick_periods
  data_files: "kick_periods.csv"
- config_name: kick_gta5_regulars
  data_files: "kick_gta5_regulars.csv"
- config_name: twitch_top_streams_periods
  data_files: "twitch_top_streams_periods.csv"
---
# GTA VI launch on Kick and Twitch, November 2026: daily watch time of GTA VI and GTA V

GTA VI launched on 18 to 19 November 2026. This dataset follows the next 13 days on Kick, where the sampler records every live channel, and on Twitch's top streams. It has the daily watch time of Kick and of GTA VI and GTA V on Kick, the number of channels mainly streaming GTA VI, weekly averages against the four weeks before the launch, how many of 8,002 Kick channels that mainly streamed GTA V switched to GTA VI (against the same test a month earlier), and the same weekly view of Twitch's top 30 streams per category. GTA VI took 66.4% of Kick watch time on 19 November and 13.2% on 30 November.

**Measured:** Daily watch time per channel from 15-minute samples of Kick and Twitch, 16 September to 30 November 2026 (UTC); daily table 17 to 30 November 2026  
**Publisher:** PlayerSells (https://playersells.com)  
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Attribution:** Source: PlayerSells (https://playersells.com)

## Where the numbers are published

- [GTA VI Fell From 66% to 13% of Kick Watch Time in 11 Days](https://playersells.com/learn/how-long-did-the-gta-vi-streaming-boom-last-kick-twitch-measured)

## Files

### `kick_daily.csv` (14 rows)

Kick watch time by day, 17 to 30 November 2026: all channels, GTA VI, GTA V, and the number of channels whose main category was GTA VI.

| Column | Type | Description |
|---|---|---|
| `day_utc` | date | Day (UTC) |
| `kick_watch_time_million_hours` | number | Watch time of all Kick channels, million hours |
| `gta_vi_million_hours` | number | Watch time counted under GTA VI, million hours |
| `gta_vi_share_pct` | number | GTA VI as a share of all Kick watch time, percent |
| `channels_mainly_streaming_gta_vi` | integer | Kick channels whose main category that day was GTA VI |
| `gta_v_million_hours` | number | Watch time counted under GTA V, million hours |

### `kick_periods.csv` (3 rows)

Daily averages on Kick for the four weeks before the launch, launch week and week two, with changes against the four weeks before.

| Column | Type | Description |
|---|---|---|
| `period` | string | before (21 October to 17 November), launch_week (18 to 24 November) or week_two (25 to 30 November) |
| `start_day_utc` | date | First day of the period (UTC) |
| `end_day_utc` | date | Last day of the period (UTC) |
| `days` | integer | Days in the period |
| `kick_million_hours_per_day` | number | Watch time of all Kick channels, million hours a day |
| `kick_change_vs_before_pct` | number | Change against the four weeks before, percent (empty for the baseline) |
| `gta_vi_million_hours_per_day` | number | GTA VI watch time, million hours a day |
| `gta_v_million_hours_per_day` | number | GTA V watch time, million hours a day |
| `gta_v_change_vs_before_pct` | number | Change in GTA V against the four weeks before, percent (empty for the baseline) |
| `everything_else_million_hours_per_day` | number | Watch time of every other category, million hours a day |
| `everything_else_change_vs_before_pct` | number | Change in every other category against the four weeks before, percent (empty for the baseline) |
| `gta_vi_share_pct` | number | GTA VI as a share of Kick watch time in the period, percent |

### `kick_gta5_regulars.csv` (4 rows)

What the Kick channels that mainly streamed GTA V did in the two weeks after the launch, against the same test run one month earlier.

| Column | Type | Description |
|---|---|---|
| `comparison` | string | launch (selected on the 28 days before the launch) or one_month_earlier (selected on 16 September to 13 October) |
| `week` | integer | 1 or 2 |
| `start_day_utc` | date | First day of the week (UTC) |
| `end_day_utc` | date | Last day of the week (UTC) |
| `still_streamed_pct` | number | Share of the channels that were live at all, percent |
| `streamed_gta_v_any_day_pct` | number | Share with GTA V as main category on at least one day, percent |
| `streamed_gta_vi_any_day_pct` | number | Share with GTA VI as main category on at least one day, percent |
| `gta_v_watch_time_change_pct` | number | Change in the group's GTA V watch time against its own 28 days, percent |
| `gta_v_streaming_days_change_pct` | number | Change in the group's GTA V streaming days, percent |
| `all_watch_time_change_pct` | number | Change in the group's total watch time, percent |

### `twitch_top_streams_periods.csv` (3 rows)

Daily averages of GTA VI and GTA V watch time on Twitch streams that were among the 30 most watched of their category when sampled.

| Column | Type | Description |
|---|---|---|
| `period` | string | before (21 October to 17 November), launch_week (18 to 24 November) or week_two (25 to 30 November) |
| `start_day_utc` | date | First day of the period (UTC) |
| `end_day_utc` | date | Last day of the period (UTC) |
| `days` | integer | Days in the period |
| `gta_vi_million_hours_per_day` | number | GTA VI watch time, million hours a day |
| `gta_v_million_hours_per_day` | number | GTA V watch time, million hours a day |
| `gta_v_change_vs_before_pct` | number | Change in GTA V against the four weeks before, percent (empty for the baseline) |

## How it was measured

Samplers: the Kick sampler reads Kick's full live directory every 15 minutes and stores each channel's viewer count and category. The Twitch sampler reads the 30 most watched live streams of each category every 15 minutes, because Twitch's directory stops paging deeper.

Watch time: each reading counts as a quarter hour of watch time per viewer. A daily roll-up adds the readings per channel and day (UTC) and records the category the channel streamed most. Every channel-day is counted under its main category, so a channel that opened in GTA V and then switched to GTA VI counts as GTA VI if it spent most of the day there.

Periods: the four weeks before the launch (21 October to 17 November, 28 days), launch week (18 to 24 November) and week two (25 to 30 November). The daily table runs from 17 to 30 November.

GTA V regulars: Kick channels whose main category was GTA V on at least 7 of the 28 days before the period (8,002 channels before the launch, 7,893 channels selected on 16 September to 13 October for the test a month earlier). Changes are daily averages against those 28 days.

Check: the raw 15-minute readings are kept for about eight days, so for 24 to 30 November the roll-up was compared with them. Total watch time matches exactly on both platforms. Counting by main category gives GTA VI 6.3% more watch time on Kick and 4.7% more on Twitch than counting every reading under its own category.

Aggregates only; the files hold totals, shares and changes and no channel is named.

## Limitations

- Watch time is counted under the category a channel streamed most on a given day, not minute by minute. The check is close for GTA VI and for Twitch, and looser for GTA V on Kick, where the gap is 24.2%.
- Twitch figures cover only streams in the top 30 of their category at each reading, so they show trends and not platform totals.
- Category labels are set by streamers. Some GTA VI streams stayed in the GTA V category all day and are counted as GTA V.
- Viewer counts are the numbers the platforms show. They are not adjusted for bots or for people watching on more than one platform at once. YouTube is not measured.
- The four weeks before the launch include one unusually large day on Kick, 15 November, and week two includes the US Thanksgiving holiday on 26 November.
- Thirteen days is early. GTA VI's share may settle above or below where it was on 30 November.
- PlayerSells collects these numbers with its own crawlers. They describe what those crawlers read, not a census of any platform.
- Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. PlayerSells cannot separate real people from bots, embedded players or inflated counts.

## How to cite

PlayerSells (2026). *GTA VI launch on Kick and Twitch, November 2026: daily watch time of GTA VI and GTA V*. https://playersells.com/learn/how-long-did-the-gta-vi-streaming-boom-last-kick-twitch-measured. Licensed under CC BY 4.0.

When you reuse these numbers, credit "Source: PlayerSells (https://playersells.com)" with a link.

Rebuild from source: `python build.py --refresh` in the repository root.

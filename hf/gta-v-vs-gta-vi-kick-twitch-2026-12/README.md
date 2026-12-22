---
license: cc-by-4.0
pretty_name: "GTA V against GTA VI on Kick and Twitch, one month after the GTA VI launch, 21 October to 21 December 2026"
language:
- en
tags:
- gta-v
- gta-vi
- gta-6
- kick
- twitch
- live-streaming
- watch-time
size_categories:
- n<1K
configs:
- config_name: kick_periods
  data_files: "kick_periods.csv"
  default: true
- config_name: twitch_top_streams_daily
  data_files: "twitch_top_streams_daily.csv"
- config_name: kick_languages
  data_files: "kick_languages.csv"
- config_name: kick_streamer_groups
  data_files: "kick_streamer_groups.csv"
---
# GTA V against GTA VI on Kick and Twitch, one month after the GTA VI launch, 21 October to 21 December 2026

One month after GTA VI came out, GTA V streams on Kick drew 2.99 million hours of watch time a day and GTA VI streams 1.37 million (17 to 21 December 2026). GTA V has led on Kick every day since 2 December. Among Twitch's top streams GTA VI led until a Japanese GTA V streamer event opened on 13 December and was ahead again on 21 December. This dataset holds the two games' hours by period and share on Kick, daily hours on Twitch around the event, Kick hours by channel language, and what launch-week GTA VI streamers and GTA V regulars streamed a month later.

**Measured:** 15-minute readings of Kick's live directory and of up to 30 streams per Twitch category, stored as one record per channel per UTC day, 21 October to 21 December 2026  
**Publisher:** PlayerSells (https://playersells.com)  
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Attribution:** Source: PlayerSells (https://playersells.com)

## Where the numbers are published

- [GTA V Has Twice GTA VI's Kick Audience a Month After Launch](https://playersells.com/learn/is-gta-v-more-watched-than-gta-vi-on-kick-and-twitch-one-month-later)

## Files

### `kick_periods.csv` (5 rows)

Average hours watched a day and share of all Kick watch time for GTA V and GTA VI in five periods.

| Column | Type | Description |
|---|---|---|
| `period` | string | Period label as published |
| `date_from` | date | First day, UTC |
| `date_to` | date | Last day, UTC |
| `gta_v_million_hours_per_day` | number | GTA V, million hours watched a day |
| `gta_vi_million_hours_per_day` | number | GTA VI, million hours watched a day |
| `gta_v_share_of_kick_pct` | number | GTA V share of all Kick hours watched, percent |
| `gta_vi_share_of_kick_pct` | number | GTA VI share of all Kick hours watched, percent |

### `twitch_top_streams_daily.csv` (8 rows)

Hours watched of the two games among Twitch's top streams (up to 30 per category at each reading) on eight days around the VCR STORY event.

| Column | Type | Description |
|---|---|---|
| `date` | date | Day, UTC |
| `gta_v_million_hours` | number | GTA V, million hours watched |
| `gta_vi_million_hours` | number | GTA VI, million hours watched |
| `note` | string | Event note as published, empty on other days |

### `kick_languages.csv` (7 rows)

Thousands of hours watched a day on Kick by the language set on the channel, in two periods.

| Column | Type | Description |
|---|---|---|
| `channel_language` | string | Language set on the channel |
| `gta_v_thousand_hours_per_day_dec_1_to_10` | integer | GTA V, 1 to 10 December |
| `gta_vi_thousand_hours_per_day_dec_1_to_10` | integer | GTA VI, 1 to 10 December |
| `gta_v_thousand_hours_per_day_dec_17_to_21` | integer | GTA V, 17 to 21 December |
| `gta_vi_thousand_hours_per_day_dec_17_to_21` | integer | GTA VI, 17 to 21 December |

### `kick_streamer_groups.csv` (3 rows)

What three groups of Kick channels streamed on 17 to 21 December 2026.

| Column | Type | Description |
|---|---|---|
| `group` | string | Channel group |
| `channels` | integer | Channels in the group |
| `live_dec_17_to_21_pct` | number | Share live at least once on 17 to 21 December, percent |
| `had_gta_v_day_pct` | number | Share with at least one day with GTA V as the main game, percent |
| `had_gta_vi_day_pct` | number | Share with at least one day with GTA VI as the main game, percent |

## How it was measured

Kick: every channel in the live directory is read every 15 minutes. One record per channel per UTC day holds average viewers, minutes live and the main category; hours watched are viewers multiplied by time live.

Twitch: up to 30 streams per category are read at each pass, so totals describe the top streams of each game and not all of Twitch.

Check against the raw readings of 17 to 21 December, counting categories directly: the GTA V to GTA VI ratio on Kick is 2.34 to 1, against 2.18 to 1 in the daily records used here.

GTA V regulars are channels with GTA V as their main game on at least 7 of the 28 days from 21 October to 17 November. Launch week is 18 to 24 November in UTC days. Aggregates only; no channel is named.

## Limitations

- Readings were missed from 11 to 16 December. Both games were read in the same passes, so which one led is unaffected, but hour totals for those days are too low.
- Kick readings appear to have been more complete since 17 December: recorded time per live channel rose from 2.12 to 2.55 hours a day while the number of live channels hardly changed. Compare the two games within a period, or shares between periods, not hours across that date.
- Viewer counts are the numbers the platforms display; artificial viewers cannot be removed.
- Kick has one category for GTA V, so roleplay servers and ordinary play cannot be separated.
- The last window is five days long. Occasional streamers are easier to miss in it.
- PlayerSells collects these numbers with its own crawlers. They describe what those crawlers read, not a census of any platform.
- Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. PlayerSells cannot separate real people from bots, embedded players or inflated counts.

## How to cite

PlayerSells (2026). *GTA V against GTA VI on Kick and Twitch, one month after the GTA VI launch, 21 October to 21 December 2026*. https://playersells.com/learn/is-gta-v-more-watched-than-gta-vi-on-kick-and-twitch-one-month-later. Licensed under CC BY 4.0.

When you reuse these numbers, credit "Source: PlayerSells (https://playersells.com)" with a link.

Rebuild from source: `python build.py --refresh` in the repository root.

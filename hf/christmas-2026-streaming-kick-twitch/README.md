---
license: cc-by-4.0
pretty_name: "Live streaming on Christmas 2026: watch time, live channels and audiences on Kick and Twitch, 17 to 28 December 2026"
language:
- en
tags:
- christmas
- holidays
- kick
- twitch
- live-streaming
- watch-time
- streamers
size_categories:
- n<1K
configs:
- config_name: watch_time_by_day
  data_files: "watch_time_by_day.csv"
  default: true
- config_name: audience_of_live_channels
  data_files: "audience_of_live_channels.csv"
- config_name: live_channels_by_language
  data_files: "live_channels_by_language.csv"
- config_name: emptiest_hours_twitch
  data_files: "emptiest_hours_twitch.csv"
---
# Live streaming on Christmas 2026: watch time, live channels and audiences on Kick and Twitch, 17 to 28 December 2026

On 25 December 2026 watch time was 19.6% lower on Kick and 22.0% lower among Twitch's top streams than on the median day of the week before. Channels that went live kept their audience: the median change against their own week before was +1.4% on Kick and +5.9% on Twitch. The fall came mostly from regular streamers who did not go live. This dataset holds watch time by day, audience change by channel size, the share of regular channels that were live by language, and the hour at which Polish, German, French and Italian channels were most absent.

**Measured:** 15-minute readings of Kick's live directory and of up to 30 streams per Twitch category, stored as one record per channel per UTC day, 17 to 28 December 2026, with four ordinary weeks from 15 October to 13 November 2026 for comparison  
**Publisher:** PlayerSells (https://playersells.com)  
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Attribution:** Source: PlayerSells (https://playersells.com)

## Where the numbers are published

- [Streamers Who Went Live on Christmas Kept Their Viewers](https://playersells.com/learn/do-streamers-lose-viewers-on-christmas-day-kick-twitch-measured)

## Files

### `watch_time_by_day.csv` (5 rows)

Hours watched on 24 to 28 December 2026 and the change against the median day of 17 to 23 December.

| Column | Type | Description |
|---|---|---|
| `date` | date | Day, UTC |
| `kick_million_hours` | number | Kick, million hours watched |
| `kick_change_vs_week_before_pct` | number | Kick, change against the median day of 17 to 23 December, percent |
| `twitch_top_streams_million_hours` | number | Twitch top streams, million hours watched |
| `twitch_change_vs_week_before_pct` | number | Twitch top streams, change against the median day of 17 to 23 December, percent |

### `audience_of_live_channels.csv` (6 rows)

Regular channels that streamed on 25 December: average viewers against the channel's own median in the week before, by usual audience, with the same figure for ordinary Fridays.

| Column | Type | Description |
|---|---|---|
| `platform` | string | Kick or Twitch |
| `usual_audience` | string | Median average viewers in the base week |
| `channels_live_dec_25` | integer | Channels in the group that streamed on 25 December |
| `median_change_in_viewers_pct` | number | Median change in average viewers, percent |
| `ordinary_friday_median_change_pct` | number | Same measure, average of four ordinary Fridays, percent |
| `lost_more_than_a_fifth_pct` | number | Share of channels that lost more than a fifth of their viewers, percent |
| `ordinary_friday_lost_more_than_a_fifth_pct` | number | Same measure, average of four ordinary Fridays, percent |

### `live_channels_by_language.csv` (11 rows)

Share of regular channels (Kick and Twitch together) that were live on 24 and 25 December, by the language set on the channel.

| Column | Type | Description |
|---|---|---|
| `channel_language` | string | Language set on the channel |
| `regular_channels` | integer | Channels live on at least five of the seven days from 17 to 23 December |
| `live_dec_24_pct` | number | Live on Thursday 24 December, percent |
| `live_ordinary_thursday_pct` | number | Live on the Thursday after an ordinary base week, average of four, percent |
| `live_dec_25_pct` | number | Live on Friday 25 December, percent |
| `live_ordinary_friday_pct` | number | Live on the Friday after an ordinary base week, average of four, percent |

### `emptiest_hours_twitch.csv` (4 rows)

The hour with the largest shortfall of live channels among Twitch's top streams, by channel language, against the same hour on 22, 23 and 28 December.

| Column | Type | Description |
|---|---|---|
| `channel_language` | string | Language set on the channel |
| `emptiest_hour_dec_24_cet` | string | Start of the hour on 24 December, Central European Time |
| `live_channels_change_dec_24_pct` | number | Live channels in that hour against the usual number, percent |
| `emptiest_hour_dec_25_10_to_18_cet` | string | Start of the emptiest hour between 10:00 and 17:59 on 25 December, Central European Time |
| `live_channels_change_dec_25_pct` | number | Live channels in that hour against the usual number, percent |

## How it was measured

Kick: every channel in the live directory is read every 15 minutes. One record per channel per UTC day holds average viewers and minutes live; hours watched are viewers multiplied by time live.

Twitch: up to 30 streams per category are read at each pass, so totals describe the top streams and not all of Twitch.

Base week: 17 to 23 December. Regular channels were live on at least five of its seven days. Audience change covers regular channels with a usual audience of 10 or more viewers.

Ordinary weeks: the same steps with base weeks starting 15, 22 and 29 October and 5 November 2026, followed by the Thursday and Friday after each. Aggregates only; no channel is named.

## Limitations

- Streamers who chose to go live on Christmas may differ from those who did not. The figures describe the channels that streamed.
- On Twitch a regular channel that streamed outside the top 30 of its category looks absent.
- One Christmas, on a Friday. Days are UTC, so 25 December includes the evening of 24 December in the Americas.
- A streamer who uses both platforms counts twice in the language table.
- Viewer counts are the numbers the platforms display; artificial viewers cannot be removed.
- PlayerSells collects these numbers with its own crawlers. They describe what those crawlers read, not a census of any platform.
- Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. PlayerSells cannot separate real people from bots, embedded players or inflated counts.

## How to cite

PlayerSells (2026). *Live streaming on Christmas 2026: watch time, live channels and audiences on Kick and Twitch, 17 to 28 December 2026*. https://playersells.com/learn/do-streamers-lose-viewers-on-christmas-day-kick-twitch-measured. Licensed under CC BY 4.0.

When you reuse these numbers, credit "Source: PlayerSells (https://playersells.com)" with a link.

Rebuild from source: `python build.py --refresh` in the repository root.

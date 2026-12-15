---
license: cc-by-4.0
pretty_name: "Kick slots viewer counts, September to December 2026: watch time, hours streamed and the four days the counts fell"
language:
- en
tags:
- Kick
- slots
- gambling-streams
- viewer-counts
- live-streaming
- watch-time
- Stake.us
size_categories:
- n<1K
configs:
- config_name: slots_by_period
  data_files: "slots_by_period.csv"
  default: true
- config_name: slots_drop_days
  data_files: "slots_drop_days.csv"
- config_name: channels_by_viewer_band
  data_files: "channels_by_viewer_band.csv"
- config_name: slots_share_by_week
  data_files: "slots_share_by_week.csv"
---
# Kick slots viewer counts, September to December 2026: watch time, hours streamed and the four days the counts fell

Slots took 12.4% of Kick watch time on September 2 to 21, 2026 and 4.8% on October 11 to December 10, a fall of 64.5% in slots watch time, while slots hours streamed fell 12.4%, in line with the 11.0% fall across the rest of Kick. This dataset has slots watch time, its share of Kick watch time, hours streamed and viewers per stream by period and by week, the four days (September 16, September 22, September 28 and October 11) on which hundreds of slots channels lost half or more of their displayed viewers, and how many channels a day sat in each average viewer band before and after. The viewer counts are the ones Kick displays, read from its public live directory every 15 minutes.

**Measured:** Kick's public live directory read every 15 minutes, one record per channel per UTC day, 2 September to 10 December 2026  
**Publisher:** PlayerSells (https://playersells.com)  
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Attribution:** Source: PlayerSells (https://playersells.com)

## Where the numbers are published

- [Kick Slots Watch Time Fell 64.5% While Streams Stayed Live](https://playersells.com/learn/kick-slots-viewer-counts-fell-in-four-steps-while-streams-stayed-live)

## Files

### `slots_by_period.csv` (5 rows)

Daily averages for Slots on Kick in five periods from 2 September to 10 December 2026: watch hours, share of all Kick watch time, hours streamed and viewers per stream, with the same viewers per stream figure for every other category.

| Column | Type | Description |
|---|---|---|
| `period` | string | Period label as published, for example September 2 to 9 (UTC days, both ends included) |
| `period_from` | date | First day of the period, ISO date (2026) |
| `period_to` | date | Last day of the period, ISO date (2026) |
| `slots_watch_hours_per_day_million` | number | Watch hours of Slots channel-days per day, millions (average viewers multiplied by time live) |
| `share_of_kick_watch_time_pct` | number | Slots watch hours as a share of all Kick watch hours, percent |
| `slots_hours_streamed_per_day` | integer | Hours that Slots channels were live per day, counted from the 15-minute readings |
| `viewers_per_slots_stream` | integer | Slots watch hours divided by Slots hours streamed, average viewers per hour live |
| `viewers_per_stream_other_categories_per_hour` | integer | The same figure for all other Kick categories combined |

### `slots_drop_days.csv` (4 rows)

The four days on which the viewer counts of slots channels fell: how many channels were compared, what share lost half or more of their average viewers from the day before, and the median change.

| Column | Type | Description |
|---|---|---|
| `day` | date | The UTC day on which the counts fell, ISO date (2026) |
| `channels_compared` | integer | Kick channels that streamed Slots on both that day and the day before, with at least 100 average viewers on the day before |
| `lost_half_or_more_pct` | number | Share of those channels whose average viewers were half or less of the day before, percent. On a normal day the figure is 6.7% (median across 99 pairs of consecutive days) |
| `median_change_pct` | number | Median change in average viewers from the day before, percent; negative means lower |

### `channels_by_viewer_band.csv` (4 rows)

Channels live on Kick per day by the average viewer count of that day, for Slots and for all other categories, before the drops (2 to 21 September) and after them (11 October to 10 December).

| Column | Type | Description |
|---|---|---|
| `average_viewers_band` | string | Band of the channel's average viewers that day: 1,000 or more, 100 to 999, 10 to 99, under 10 |
| `slots_channels_per_day_sep_2_to_21` | integer | Slots channels a day in the band, 2 to 21 September 2026 |
| `slots_channels_per_day_oct_11_to_dec_10` | integer | Slots channels a day in the band, 11 October to 10 December 2026 |
| `other_channels_per_day_sep_2_to_21` | integer | Channels a day in the band in all other Kick categories combined, 2 to 21 September 2026 |
| `other_channels_per_day_oct_11_to_dec_10` | integer | Channels a day in the band in all other Kick categories combined, 11 October to 10 December 2026 |

### `slots_share_by_week.csv` (14 rows)

Slots watch hours, its share of Kick watch time and viewers per stream for each of 14 weeks from 2 September to 7 December 2026.

| Column | Type | Description |
|---|---|---|
| `week` | string | Week label as published, for example September 2 to 7. Weeks run Tuesday to Monday (UTC); the first row has six days because September 1, a partial day, is left out |
| `week_from` | date | First day of the week, ISO date (2026) |
| `week_to` | date | Last day of the week, ISO date (2026) |
| `slots_watch_hours_million` | number | Watch hours of Slots channel-days in the week, millions |
| `share_of_kick_watch_time_pct` | number | Slots watch hours as a share of all Kick watch hours in the week, percent |
| `viewers_per_slots_stream` | integer | Slots watch hours divided by Slots hours streamed, average viewers per hour live |
| `viewers_per_stream_other_categories_per_hour` | integer | The same figure for all other Kick categories combined |

## How it was measured

Source: PlayerSells runs a sampler that reads Kick's public live directory every 15 minutes: every live channel, its category and the viewer count Kick displays. From those readings it keeps one record per channel per UTC day with minutes live, average viewers, watch hours and the category the channel spent most of that day in. The daily records used here run from 2 September to 10 December 2026. 1 September, the first day of the record, is partial and left out.

Slots: a channel-day counts as Slots when Slots was the channel's main category that day. Watch hours are average viewers multiplied by time live. Hours streamed are counted from the readings in which a channel was live. Viewers per stream is watch hours divided by hours streamed. Other categories are everything else on Kick.

Periods: the comparison periods are 2 to 21 September, before the second drop, and 11 October to 10 December, after the last drop and before the Stake.us registration cut-off. The periods in slots_by_period.csv are chosen around the four days on which the counts fell.

Drop days (slots_drop_days.csv): for each day, the channels that streamed Slots both that day and the day before, with at least 100 average viewers on the day before, and the share of them whose average viewers were half or less of the day before.

Check: the daily records were compared with the raw 15-minute readings for 8 to 10 December. The records hold 88.7% of the Slots watch hours in the raw readings, because a channel that streams Slots for a minor part of its day is counted under its main category. Aggregates only; the files hold totals, shares and channel counts and no channel is named.

## Limitations

- These are the viewer counts Kick displays. PlayerSells cannot tell a real viewer from an artificial one, so the cause of the drops is an inference from their shape and not an observation, and no channel is labelled.
- The records begin on 1 September 2026, so September cannot be compared with August. A monthly figure from Streams Charts suggests September was itself unusually high.
- The periods are chosen around the drops found, so the size of the fall depends on the starting point: 70.8% from the six peak days (10 to 15 September), 64.5% from 2 to 21 September and 59.3% from the first eight days of September.
- Main-category attribution undercounts Slots watch time by about a tenth (11.3% on 8 to 10 December). Hours streamed are built from 15-minute readings and are an approximation.
- Language is the channel's language setting and not the streamer's country.
- PlayerSells collects these numbers with its own crawlers. They describe what those crawlers read, not a census of any platform.
- Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. PlayerSells cannot separate real people from bots, embedded players or inflated counts.

## How to cite

PlayerSells (2026). *Kick slots viewer counts, September to December 2026: watch time, hours streamed and the four days the counts fell*. https://playersells.com/learn/kick-slots-viewer-counts-fell-in-four-steps-while-streams-stayed-live. Licensed under CC BY 4.0.

When you reuse these numbers, credit "Source: PlayerSells (https://playersells.com)" with a link.

Rebuild from source: `python build.py --refresh` in the repository root.

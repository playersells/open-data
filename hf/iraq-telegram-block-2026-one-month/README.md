---
license: cc-by-4.0
pretty_name: "Iraq's Telegram block, one month on: views per post and subscribers of Iraqi channels, 17 November to 17 December 2026"
language:
- en
tags:
- telegram
- iraq
- internet-censorship
- platform-block
- channel-views
- messaging-apps
- middle-east
size_categories:
- n<1K
configs:
- config_name: window_comparison
  data_files: "window_comparison.csv"
  default: true
- config_name: weekly_index
  data_files: "weekly_index.csv"
- config_name: subscribers
  data_files: "subscribers.csv"
- config_name: by_posting_frequency
  data_files: "by_posting_frequency.csv"
---
# Iraq's Telegram block, one month on: views per post and subscribers of Iraqi channels, 17 November to 17 December 2026

A month after Iraq's Communications and Media Commission blocked Telegram on 16 November 2026, the median Iraqi channel in the PlayerSells panel showed 17.6% fewer views per post in days 21 to 30 (7 to 16 December) than in the ten days before the order, while 1,344 comparison channels moved -1.6%. That is a partial recovery from -23.7% in days 1 to 10. This dataset is the one-month follow-up to iraq-telegram-block-2026-channel-views. It has the median change in views per post in three ten-day windows, the weekly average of the daily index up to 17 December, the day after the commission said the block would stay in place indefinitely, combined subscriber counts on four dates, and the change by how often a channel posts. The median Iraqi channel lost 0.52% of its subscribers over the month.

**Measured:** Daily readings of public channel previews (last reading of each day, UTC), each channel compared with its own 6 to 15 November 2026 median, 17 November to 17 December 2026; subscriber counts on 15 November, 26 November, 6 December and 16 December 2026  
**Publisher:** PlayerSells (https://playersells.com)  
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Attribution:** Source: PlayerSells (https://playersells.com)

## Where the numbers are published

- [A Month Into Iraq's Telegram Block, Views Are Still Down 18%](https://playersells.com/learn/iraq-telegram-block-one-month-later-channel-views-measured)

## Files

### `window_comparison.csv` (4 rows)

Median change in views per post in three ten-day windows of the block, 17 November to 16 December 2026, against each channel's own median of 6 to 15 November, for Iraqi channels and the comparison groups.

| Column | Type | Description |
|---|---|---|
| `group` | string | Iraqi channels, Arabic channels naming another country, Arabic channels naming no country, or both comparison groups together |
| `median_change_days_1_to_10_pct` | number | Median across channels of the change in views per post, days 1 to 10 (17 to 26 November), percent |
| `median_change_days_11_to_20_pct` | number | The same for days 11 to 20 (27 November to 6 December), percent |
| `median_change_days_21_to_30_pct` | number | The same for days 21 to 30 (7 to 16 December), percent |
| `share_lost_more_than_20_pct_days_21_to_30` | number | Share of channels whose views per post were more than 20% below their 6 to 15 November level in days 21 to 30, percent |
| `channels_days_21_to_30` | integer | Channels with at least 3 daily readings in both the baseline and the days 21 to 30 window |

### `weekly_index.csv` (6 rows)

Median across channels of views per post as a percentage of each channel's own 6 to 15 November 2026 median (100 = no change), averaged over the days of each week of the block, up to 17 December 2026.

| Column | Type | Description |
|---|---|---|
| `week_of_the_block` | string | Week label as published, for example Week 1: November 17 to November 23; the last two rows are the last two days before the deadline and the day of the extension announcement |
| `week_from` | date | First day of the period, ISO date (2026) |
| `week_to` | date | Last day of the period, ISO date (2026) |
| `days` | integer | Days in the period (UTC) |
| `iraqi_channels_average_daily_index` | number | Average over the days of the daily index of Iraqi channels |
| `comparison_channels_average_daily_index` | number | Average over the days of the daily index of the comparison channels |

### `subscribers.csv` (3 rows)

Combined subscriber counts on 15 November, 26 November, 6 December and 16 December 2026 for channels with a count on every checkpoint.

| Column | Type | Description |
|---|---|---|
| `group` | string | Channel group |
| `channels` | integer | Channels with a subscriber count on every checkpoint (a missing day falls back up to three days) |
| `subscribers_nov_15` | integer | Combined subscribers on 15 November 2026 |
| `subscribers_nov_26` | integer | Combined subscribers on 26 November 2026 |
| `subscribers_dec_6` | integer | Combined subscribers on 6 December 2026 |
| `subscribers_dec_16` | integer | Combined subscribers on 16 December 2026 |
| `total_change_nov_15_to_dec_16_pct` | number | Change of the combined count from 15 November to 16 December, percent |
| `median_channel_change_pct` | number | Median across channels of each channel's own change from 15 November to 16 December, percent |

### `by_posting_frequency.csv` (4 rows)

Median change in views per post by how often a channel posts: Iraqi channels in days 1 to 10 and days 21 to 30, and the comparison channels in days 21 to 30.

| Column | Type | Description |
|---|---|---|
| `posts_per_day` | string | Posting frequency band (rate over the posts on the preview page at the latest reading) |
| `iraqi_median_change_days_1_to_10_pct` | number | Median change in views per post, Iraqi channels, days 1 to 10, percent |
| `iraqi_median_change_days_21_to_30_pct` | number | Median change in views per post, Iraqi channels, days 21 to 30, percent |
| `iraqi_channels` | integer | Iraqi channels in the band |
| `comparison_median_change_days_21_to_30_pct` | number | Median change in views per post, comparison channels, days 21 to 30, percent |
| `comparison_channels` | integer | Comparison channels in the band |

## How it was measured

Follow-up: this is the one-month follow-up to iraq-telegram-block-2026-channel-views (https://github.com/playersells/open-data/tree/master/datasets/iraq-telegram-block-2026-channel-views), with the same panel, the same country keywords and the same baseline (6 to 15 November 2026), extended to 17 December 2026. Iraq's Communications and Media Commission had given Telegram 30 days to comply with Iraqi rules and said when the deadline ran out on 16 December that the block would stay in place indefinitely.

Panel: every public channel the PlayerSells Telegram directory engine labels as Arabic-language and read on at least 15 days between 1 and 26 November 2026 (2,163 channels, 2,145 after removing 18 flagged as adult). The engine fetches the public preview page of each channel about once a day, takes the view counter of every post shown (about the latest 20) and stores the average with the subscriber count. The last reading of each day is used: 124,030 daily rows from 12 October to 17 December 2026. 18 December was incomplete when the queries ran and is left out.

Groups: the engine has no country field for Telegram. A channel counts as Iraqi when its title, description or username contains Iraq, the Iraqi flag or an Iraqi city or governorate, in Arabic or English, and no other Arab country (165 channels). 215 channels name another Arab country and 1,763 name none; 2 that name more than one were left out.

Windows: three ten-day windows (17 to 26 November, 27 November to 6 December, 7 to 16 December), each compared with the channel's own median of 6 to 15 November; channels need at least 3 readings in both and a starting level of at least 50 views. The same test run on 6 to 15 November against 27 October to 5 November gave +2.4% for Iraqi channels and +1.1% for the comparison channels, so there was no gap before the order.

Index: the median across channels of views per post as a percentage of each channel's own 6 to 15 November median (100 = no change), averaged over the days of each week. Days are UTC.

Difference from the first report: the first ten days read -23.7% here and -21.0% in the first report because the engine's rows for 25 and 26 November were updated after the first extract was taken. The Iraqi group is 165 channels instead of 169 because 5 channels no longer name Iraq and 1 now does. The files here hold the more complete figure.

Stricter versions of the panel agree: keeping only channels read on at least 8 of the 10 days in both the baseline and the last window gives -16.7% for Iraqi channels (114 channels) and -1.7% for the comparison (1,220); keeping only channels matched on the country name or flag gives -20.9% (88 channels). Aggregates only; the files hold group medians, shares, index values, subscriber totals and channel counts, and no channel is named.

## Limitations

- Channels that name another Arab country drifted down over the month (-2.1%, -5.6%, -9.0%) while channels that name no country stayed flat. Against that group alone the Iraqi gap in days 21 to 30 is 8.5 points with an interval from 15.7 points below to 0.8 above, so it is not clear on that comparison by itself. What moved that group is not known.
- Country comes from keywords, not from where a channel's readers are; Iraqi channels that never name the country sit in the comparison groups, and channels that name Iraq can have readers abroad.
- A public view counter does not show the viewer's location or connection, so views through a VPN, from the Kurdistan Region and from abroad cannot be separated. IntelliNews reported that the Kurdistan Regional Government told providers in the Region to block Telegram on 22 November, at Baghdad's request.
- The engine does not read every channel every day: 120 of the 165 Iraqi channels (72.7%) and 1,392 of 1,978 comparison channels (70.4%) had a reading on 16 December. The gaps hit both groups alike.
- Channels that post less than once a day show little change because their preview pages still hold posts from before the block, so the average barely moves.
- This is a before and after comparison with comparison groups, not an experiment; other events in Iraq over a month can add to or offset the effect of the block.
- The panel covers public channels of some size, not private groups or one-to-one messaging. Jordan blocked Telegram on the same day as Iraq, but no channel in the panel can be identified as Jordanian.
- PlayerSells collects these numbers with its own crawlers. They describe what those crawlers read, not a census of any platform.
- Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. PlayerSells cannot separate real people from bots, embedded players or inflated counts.

## How to cite

PlayerSells (2026). *Iraq's Telegram block, one month on: views per post and subscribers of Iraqi channels, 17 November to 17 December 2026*. https://playersells.com/learn/iraq-telegram-block-one-month-later-channel-views-measured. Licensed under CC BY 4.0.

When you reuse these numbers, credit "Source: PlayerSells (https://playersells.com)" with a link.

Rebuild from source: `python build.py --refresh` in the repository root.

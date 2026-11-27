---
license: cc-by-4.0
pretty_name: "Iraq's Telegram block of November 2026: views per post and subscribers of Iraqi channels"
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
- config_name: group_comparison
  data_files: "group_comparison.csv"
  default: true
- config_name: daily_index
  data_files: "daily_index.csv"
- config_name: subscribers
  data_files: "subscribers.csv"
- config_name: by_posting_frequency
  data_files: "by_posting_frequency.csv"
- config_name: iraqi_channels_by_subject
  data_files: "iraqi_channels_by_subject.csv"
- config_name: posts_by_publication_day
  data_files: "posts_by_publication_day.csv"
---
# Iraq's Telegram block of November 2026: views per post and subscribers of Iraqi channels

Iraq's Communications and Media Commission ordered Telegram blocked on 16 November 2026. For 169 Arabic-language public channels that name Iraq, and for comparison groups of other Arabic-language channels, this dataset gives the change in views per post between the ten days before and the ten days after the order, a daily index, combined subscriber counts, splits by posting frequency and subject, and a post-by-post check by publication day. The median Iraqi channel lost 21.0% of its views per post while the comparison channels moved +0.9%; subscriber counts did not fall.

**Measured:** Daily readings of public channel previews, 12 October to 27 November 2026 (UTC); post-by-post reading on 27 November 2026  
**Publisher:** PlayerSells (https://playersells.com)  
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Attribution:** Source: PlayerSells (https://playersells.com)

## Where the numbers are published

- [Iraq's Telegram Block Cut Iraqi Channel Views by 21%](https://playersells.com/learn/how-much-did-iraqs-telegram-block-cut-channel-views-measured)

## Files

### `group_comparison.csv` (4 rows)

Change in views per post, 17 to 26 November against 6 to 15 November 2026, for Iraqi channels and the comparison groups, with the same test run ten days earlier.

| Column | Type | Description |
|---|---|---|
| `group` | string | Iraqi channels, Arabic channels naming another country, Arabic channels naming no country, or both comparison groups together |
| `channels` | integer | Channels with at least 3 daily readings in both windows |
| `median_change_views_per_post_pct` | number | Median across channels of the change in views per post, percent |
| `middle_half_low_pct` | number | First quartile of that change, percent |
| `middle_half_high_pct` | number | Third quartile of that change, percent |
| `share_lost_more_than_20_pct` | number | Share of channels whose views per post fell by more than 20%, percent |
| `share_lost_more_than_50_pct` | number | Share of channels whose views per post fell by more than 50%, percent |
| `same_test_ten_days_earlier_pct` | number | Median change of 6 to 15 November against 27 October to 5 November, percent |

### `daily_index.csv` (14 rows)

Daily median of views per post as a percentage of each channel's own 6 to 15 November median (100 = no change), 13 to 26 November 2026.

| Column | Type | Description |
|---|---|---|
| `day_utc` | date | Day (UTC) |
| `weekday` | string | Day of the week |
| `iraqi_channels_index` | number | Index for Iraqi channels |
| `another_country_named_index` | number | Index for Arabic channels naming another Arab country |
| `no_country_named_index` | number | Index for Arabic channels naming no country |

### `subscribers.csv` (3 rows)

Combined subscriber counts on 5, 15 and 26 November 2026 for channels with a count on all three dates.

| Column | Type | Description |
|---|---|---|
| `group` | string | Channel group |
| `channels` | integer | Channels with a subscriber count on all three dates |
| `subscribers_nov_5` | integer | Combined subscribers on 5 November 2026 |
| `subscribers_nov_15` | integer | Combined subscribers on 15 November 2026 |
| `subscribers_nov_26` | integer | Combined subscribers on 26 November 2026 |
| `change_nov_5_to_15_pct` | number | Change from 5 to 15 November, percent |
| `change_nov_15_to_26_pct` | number | Change from 15 to 26 November, percent |

### `by_posting_frequency.csv` (4 rows)

Median change in views per post by how often a channel posts, Iraqi channels against the comparison groups.

| Column | Type | Description |
|---|---|---|
| `posts_per_day` | string | Posting frequency band (rate over the posts on the preview page at the latest reading) |
| `iraqi_channels` | integer | Iraqi channels in the band |
| `iraqi_median_change_pct` | number | Median change in views per post, Iraqi channels, percent |
| `comparison_channels` | integer | Comparison channels in the band |
| `comparison_median_change_pct` | number | Median change in views per post, comparison channels, percent |

### `iraqi_channels_by_subject.csv` (3 rows)

Median change in views per post of Iraqi channels by subject (keywords in title, description and username).

| Column | Type | Description |
|---|---|---|
| `subject` | string | News, Education or Everything else |
| `channels` | integer | Iraqi channels with the subject |
| `median_change_views_per_post_pct` | number | Median change in views per post, percent |
| `share_lost_more_than_20_pct` | number | Share of channels whose views per post fell by more than 20%, percent |

### `posts_by_publication_day.csv` (13 rows)

Post-by-post check: median across channels of the views on posts published each day, as a percentage of the channel's median for posts published 6 to 15 November (read on 27 November 2026).

| Column | Type | Description |
|---|---|---|
| `published_day_utc` | date | Day the posts were published (UTC) |
| `weekday` | string | Day of the week |
| `iraqi_channels_index` | number | Index for Iraqi channels |
| `another_country_named_index` | number | Index for Arabic channels naming another Arab country |

## How it was measured

Panel: every public channel the PlayerSells Telegram directory labels as Arabic-language and read on at least 15 days between 1 and 26 November 2026 (2,164 channels, 2,146 after removing 18 flagged as adult).

Views per post: the average public view counter of the posts shown on a channel's public preview page (about the latest 20 posts), taken at the last reading of each day.

Groups: the directory has no country field for Telegram. A channel counts as Iraqi when its title, description or username contains Iraq, the Iraqi flag or the name of an Iraqi city or governorate, in Arabic or English, and no other Arab country (169 channels). 214 channels name another Arab country and 1,760 name none.

Comparison: each channel's median daily reading in the ten days after the order (17 to 26 November) divided by its median in the ten days before (6 to 15 November); channels need at least 3 readings in each window and a starting level of at least 50 views.

Post-by-post check: on 27 November 2026 the previews of 383 channels (Iraqi and another-country groups) were read post by post back to 4 November, 70,375 posts with a view counter. Aggregates only; no channel is named in the files.

## Limitations

- Country comes from keywords, not from where a channel's readers are; Iraqi channels that never name the country sit in the comparison groups.
- A public view counter does not show the viewer's location, so views through a VPN, from the Kurdistan Region and from abroad cannot be separated.
- Views per post is an average over the posts on the preview page and lags for channels that post rarely.
- The directory read fewer channels per day after 16 November, evenly across groups; the comparison covers the first ten days only.
- Jordan blocked Telegram on the same day but the panel has no channels that can be identified as Jordanian.
- PlayerSells collects these numbers with its own crawlers. They describe what those crawlers read, not a census of any platform.
- Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. PlayerSells cannot separate real people from bots, embedded players or inflated counts.

## How to cite

PlayerSells (2026). *Iraq's Telegram block of November 2026: views per post and subscribers of Iraqi channels*. https://playersells.com/learn/how-much-did-iraqs-telegram-block-cut-channel-views-measured. Licensed under CC BY 4.0.

When you reuse these numbers, credit "Source: PlayerSells (https://playersells.com)" with a link.

Rebuild from source: `python build.py --refresh` in the repository root.

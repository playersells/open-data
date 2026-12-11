---
license: cc-by-4.0
pretty_name: "Vevo share of artist YouTube channels: how much of 126 artists' channel views sit on Vevo-hosted videos (December 2026)"
language:
- en
tags:
- Vevo
- YouTube
- music-videos
- official-artist-channel
- view-counts
- music-industry
size_categories:
- n<1K
configs:
- config_name: vevo_share_by_artist_channel_size
  data_files: "vevo_share_by_artist_channel_size.csv"
  default: true
- config_name: vevo_share_of_uploads_by_year
  data_files: "vevo_share_of_uploads_by_year.csv"
---
# Vevo share of artist YouTube channels: how much of 126 artists' channel views sit on Vevo-hosted videos (December 2026)

Vevo announced its closure on 8 December 2026. This dataset has how much of the lifetime views of 126 artists' official YouTube channels is on videos hosted by the artist's Vevo channel, by the size of the artist channel, and how the share of videos added to those channels that were hosted on a Vevo channel changed by year of publication. Across the 126 artists, Vevo-hosted videos hold 68.0% of the artist channels' views and the artists' own uploads 8.4%. The Vevo share of videos added fell from 59.8% in 2019 to 9.6% in 2026. Counters and upload lists were read from YouTube's public API on 11 December 2026.

**Measured:** Public YouTube view counters and upload lists read on 11 December 2026; videos published 1 January 2014 to 11 December 2026  
**Publisher:** PlayerSells (https://playersells.com)  
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Attribution:** Source: PlayerSells (https://playersells.com)

## Where the numbers are published

- [Vevo Hosts 68% of Views on Artists' YouTube Channels](https://playersells.com/learn/how-much-of-an-artists-youtube-channel-is-vevo-126-artists-measured)

## Files

### `vevo_share_by_artist_channel_size.csv` (4 rows)

Where the lifetime views of 126 artists' YouTube channels sit, in four groups by the size of the artist channel: on Vevo-hosted videos, on the artist's own uploads, or not in the upload list.

| Column | Type | Description |
|---|---|---|
| `artist_channel_size` | string | Group by the artist channel's lifetime view counter: 5 billion views or more, 1 to 5 billion, 100 million to 1 billion, under 100 million |
| `artists` | integer | Artist channels in the group |
| `channel_views_billion` | number | Combined lifetime views of the group's artist channels, billions |
| `vevo_hosted_pct` | number | Share of those views that is on videos hosted by the artists' Vevo channels (Vevo channel counter divided by artist channel counter), percent |
| `own_uploads_pct` | number | Share on videos the artist channels host themselves (summed views of their own uploads), percent |
| `not_in_upload_list_pct` | number | Remainder: views that are in neither upload list, percent (not measured directly) |
| `median_artist_vevo_share_pct` | number | Vevo-hosted share of the median artist in the group, percent |

### `vevo_share_of_uploads_by_year.csv` (10 rows)

Videos in the upload lists of the 126 artist channels by year of publication and by the channel that hosts them, for 2014, 2017 and 2019 to 2026.

| Column | Type | Description |
|---|---|---|
| `year_published` | integer | Year the video was published (2026 covers 1 January to 11 December) |
| `videos_added` | integer | Videos published that year that are still public in the upload lists of the artist channels |
| `hosted_on_vevo_channel` | integer | Of those, videos hosted on the artist's Vevo channel |
| `uploaded_by_artist_channel` | integer | Of those, videos uploaded by the artist channel itself |
| `vevo_share_pct` | number | Vevo-hosted videos as a share of videos added, percent |
| `artists_with_vevo_hosted_upload` | integer | Artists with at least one Vevo-hosted video published that year |

## How it was measured

Sample: every channel in the PlayerSells YouTube directory whose name ends in VEVO, 195 channels. For each one, the public counters and the upload list were read through the YouTube Data API on 11 December 2026.

Pairs: a Vevo channel counts as attached to an artist channel when the artist channel's upload list contains the Vevo channel's videos. This attached 128 Vevo channels to an artist channel. 2 artist channels with upload lists too long to read in full were left out, which leaves 126 artist and Vevo channel pairs.

Shares (vevo_share_by_artist_channel_size.csv): the Vevo-hosted share is the Vevo channel's lifetime view counter divided by the artist channel's lifetime view counter. The own-uploads share is the summed views of the videos the artist channel hosts itself, divided by the artist channel's counter. The remainder is the views of videos that are not in the upload list. The artists are grouped by the artist channel's lifetime views, and the shares are of each group's combined views. The last column is the median of the individual artists' Vevo-hosted shares.

Videos by year (vevo_share_of_uploads_by_year.csv): the videos in the upload lists of these 126 artist channels, by year of publication and by the channel that hosts them. The table has 10 selected years, not every year. A few videos in the lists are hosted by neither channel, so the two counts can add to slightly less than videos_added.

Check: on 14 pairs, a Vevo channel's counter equalled the sum of its own videos (ratio 0.9997 to 1.0000), while an artist channel's counter was larger than every video in its upload list combined (median ratio 1.31, range 1.05 to 4.68). Aggregates only; the files hold counts and shares and no channel is named.

## Limitations

- This is a sample, not a census of Vevo. The directory holds 195 channels with a VEVO name, and Vevo's network is larger. The 126 artists are those whose Vevo channel is in the directory and could be matched, so they are not a random sample of Vevo's artists.
- The VEVO name is a convention and not a verified badge, so a few small channels that use it without belonging to Vevo's network may be included.
- All figures are public counters. YouTube updates the counters of some artist channels in batches, sometimes weeks apart, so lifetime shares can be off by a fraction of a point.
- The share of views that is not in the upload lists was not measured directly. It is consistent with audio tracks from topic channels, but that was not confirmed.
- Upload counts by year reflect videos that are still public today. Videos that were removed or made private are not counted.
- PlayerSells collects these numbers with its own crawlers. They describe what those crawlers read, not a census of any platform.
- Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. PlayerSells cannot separate real people from bots, embedded players or inflated counts.

## How to cite

PlayerSells (2026). *Vevo share of artist YouTube channels: how much of 126 artists' channel views sit on Vevo-hosted videos (December 2026)*. https://playersells.com/learn/how-much-of-an-artists-youtube-channel-is-vevo-126-artists-measured. Licensed under CC BY 4.0.

When you reuse these numbers, credit "Source: PlayerSells (https://playersells.com)" with a link.

Rebuild from source: `python build.py --refresh` in the repository root.

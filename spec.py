"""
Descriptions of every dataset in this repository.

build.py writes the CSV files, then renders three documents per dataset from
the entries below: the dataset README, the Hugging Face dataset card and the
Kaggle dataset-metadata.json. Keeping the words in one place means the three
platforms cannot drift apart.

House rules for the text: plain English, no em dashes, no claims about size or
superiority, and every number must be one that is published on playersells.com.
"""

SITE = "https://playersells.com"
ATTRIBUTION = "Source: PlayerSells (https://playersells.com)"
LICENSE_NAME = "CC BY 4.0"
LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"

COMMON_LIMITS = [
    "PlayerSells collects these numbers with its own crawlers. They describe what those crawlers "
    "read, not a census of any platform.",
    "Counts shown by the platforms (followers, subscribers, views, viewers) are taken as displayed. "
    "PlayerSells cannot separate real people from bots, embedded players or inflated counts.",
]

DATASETS = [
    # ------------------------------------------------------------------
    {
        "slug": "social-follower-percentiles-2026-10",
        "title": "Follower count percentiles on seven social platforms (October 2026)",
        "kaggle_title": "Follower Count Percentiles, 7 Platforms 2026",
        "subtitle": "Followers or subscribers at every percentile for X, Bluesky, Telegram and more",
        "summary": (
            "How many followers or subscribers an account needs to reach each percentile on X (Twitter), "
            "Bluesky, Telegram, TikTok, YouTube, Kick and Twitch, measured on 5 October 2026 over the "
            "accounts in the PlayerSells index."
        ),
        "measured": "5 October 2026",
        "temporal_coverage": "2026-10-05",
        "method_urls": [
            ("X (Twitter) follower rank", SITE + "/tools/twitter-follower-rank"),
            ("Bluesky follower rank", SITE + "/tools/bluesky-follower-rank"),
            ("Telegram channel rank", SITE + "/tools/telegram-channel-rank"),
            ("TikTok follower rank", SITE + "/tools/tiktok-follower-rank"),
            ("YouTube subscriber rank", SITE + "/tools/youtube-subscriber-rank"),
            ("Kick follower rank", SITE + "/tools/kick-follower-rank"),
            ("Twitch follower rank", SITE + "/tools/twitch-follower-rank"),
        ],
        "keywords": ["social media", "followers", "percentiles", "twitter", "telegram", "youtube",
                     "tiktok", "twitch", "kick", "bluesky", "creator economy"],
        "files": [
            {
                "name": "follower_percentiles.csv",
                "description": "One row per platform and percentile: the follower or subscriber count at that percentile.",
                "columns": [
                    ("platform", "string", "x, bluesky, telegram, tiktok, youtube, kick or twitch"),
                    ("percentile", "number", "0 to 99 in steps of 1, then the extra top-1% breakpoints (99.5, 99.8, 99.9, 99.95, 99.99) where the sample is large enough"),
                    ("value", "integer", "Followers (subscribers on Telegram and YouTube) at that percentile"),
                    ("metric", "string", "followers or subscribers"),
                    ("measured_on", "date", "Date the percentile ladder was measured"),
                ],
            },
            {
                "name": "platforms.csv",
                "description": "One row per platform: what was measured, how many accounts, and how far the numbers generalise.",
                "columns": [
                    ("platform", "string", "Platform key used in follower_percentiles.csv"),
                    ("label", "string", "Platform name"),
                    ("unit", "string", "What one row of the index is (account, channel, creator)"),
                    ("metric", "string", "followers or subscribers"),
                    ("framing", "string", "population: the index has a long tail of small accounts; tracked: the catalog covers a selected part of the platform and percentiles describe that part only"),
                    ("sample_size", "integer", "Accounts the percentiles were computed over"),
                    ("indexed_total", "integer", "Accounts in the PlayerSells index for that platform when measured"),
                    ("measured_on", "date", "Date the percentiles were measured"),
                    ("coverage_note", "string", "What the sample does and does not represent"),
                    ("method_url", "string", "Page on playersells.com that publishes and explains these numbers"),
                ],
            },
        ],
        "method": [
            "For each platform PlayerSells computes a 101-point ladder of the follower or subscriber count "
            "(percentile_disc at every whole percentile) over the accounts in its index. On X, Bluesky and "
            "Telegram the ladder is computed over a sample of the index (459,415 of 22,837,969 X accounts, "
            "970,889 of 4,173,274 Bluesky accounts, 1,020,191 of 3,384,503 Telegram channels). TikTok, "
            "YouTube and Twitch are measured whole. On Kick the ladder covers the 328,559 channels whose "
            "follower count has been read, out of 458,657 in the catalog, because Kick's live directory "
            "does not return follower counts and a separate per-channel pass fills them in.",
            "Inside the top 1% a single step from p99 to p100 spans several orders of magnitude, so extra "
            "breakpoints are measured at 99.5, 99.8, 99.9, 99.95 and 99.99 where the sample holds enough "
            "accounts above them. TikTok and YouTube stop at 99.9.",
            "p100, the single largest account in each sample, is left out: it is one account, not a "
            "distribution, and on a sampled platform it is not even the largest account in the index.",
            "These are the same ladders the rank tools on playersells.com use to place an account.",
        ],
        "limits": [
            "Percentiles describe the accounts in the PlayerSells index, which is built by crawling public "
            "profiles. Accounts nobody links to, private accounts and deleted accounts are missing.",
            "TikTok and YouTube are tracked catalogs seeded from larger creators (median 5,738 TikTok "
            "followers and 63,500 YouTube subscribers), so a small creator placing low there has learned "
            "something about the catalog, not about the platform.",
            "Kick and Twitch hold channels PlayerSells has recorded going live, not every registered "
            "account. Read their percentiles as a place among channels that actually stream.",
            "The streaming catalogs grow every week, so their ladders date quickly.",
        ],
    },
    # ------------------------------------------------------------------
    {
        "slug": "kick-twitch-category-viewing-2026-09-26",
        "title": "Kick and Twitch share of viewing by category, week of 26 September 2026",
        "kaggle_title": "Kick vs Twitch Viewing by Category, Sep 2026",
        "subtitle": "Share of concurrent viewers per category, gambling included, same week",
        "summary": (
            "Share of concurrent viewing that each streaming category took on Kick and on Twitch from "
            "26 September to 2 October 2026, daily and for the whole week, measured with one method on "
            "both platforms. Gambling took 7.2% of Kick viewing and 1.7% of Twitch viewing on these readings."
        ),
        "measured": "26 September 2026 00:00 UTC to 3 October 2026 00:00 UTC",
        "temporal_coverage": "2026-09-26/2026-10-02",
        "method_urls": [
            ("How Much of Kick Is Gambling? One Week vs Twitch",
             SITE + "/learn/how-much-of-kick-is-gambling-one-week-measured-against-twitch"),
        ],
        "keywords": ["kick", "twitch", "live streaming", "gambling", "slots", "viewership", "categories"],
        "files": [
            {
                "name": "category_viewing_share.csv",
                "description": "Share of concurrent viewing per category, per platform, per day and for the whole week.",
                "columns": [
                    ("platform", "string", "kick or twitch"),
                    ("period", "string", "A UTC date (YYYY-MM-DD) or week for the whole seven days"),
                    ("category", "string", "Kick category slug or Twitch category name, as the platforms publish them. One row per period groups every category with fewer than 5 channels"),
                    ("share_of_viewing_pct", "number", "Viewers in the category as a percentage of all viewers on the platform in that period"),
                    ("channels", "integer", "Distinct channels seen live in the category during the period. On Twitch this counts only streams that reached the top 30 of their category"),
                    ("is_gambling", "boolean", "true for the categories counted as gambling: Kick slots, poker and sports-betting; Twitch Slots, Poker and Virtual Casino"),
                ],
            },
            {
                "name": "gambling_share_week.csv",
                "description": "The gambling comparison table as published, for the whole week.",
                "columns": [
                    ("category", "string", "Gambling category or the total"),
                    ("kick_share_of_viewing_pct", "number", "Share of Kick viewing; empty where Kick has no such category"),
                    ("twitch_share_of_viewing_pct", "number", "Share of Twitch viewing; empty where Twitch has no such category"),
                ],
            },
            {
                "name": "rank_comparison_30d.csv",
                "description": "Channels by average concurrent viewers while live, Twitch against Kick, 30 days to 3 October 2026.",
                "columns": [
                    ("measure", "string", "What is counted"),
                    ("twitch", "integer", "Value on Twitch"),
                    ("kick", "integer", "Value on Kick"),
                ],
            },
        ],
        "method": [
            "Kick: a sampler walks Kick's whole public live directory page by page and records every live "
            "channel's viewer count and category. Over the week it recorded 201,070 channels.",
            "Twitch: Twitch's public interface does not let a crawler page through the full live list, so "
            "the sampler reads every category every 15 minutes and records up to 30 streams per category, "
            "the most watched first. Over the week it recorded 385,643 channels.",
            "Share of viewing: one reading per channel per 15-minute block (the average if there were "
            "several), viewers summed by category and divided by the platform total for the period. This is "
            "the share of concurrent viewers, not of hours watched.",
            "A spot check on 3 October 2026 found the Twitch sampler holding about 62% of the viewers "
            "Twitch's own counters showed in Slots, Virtual Casino and Poker, against about 70% in other "
            "large categories. Adjusted for that, Twitch's gambling share is about 1.9%. The Kick sampler "
            "held about 95% to 97% of Kick's own counters.",
            "The rank comparison counts channels live at least once in the 10 days to 3 October 2026, "
            "ranked by average concurrent viewers while live over the 30 days to that date.",
        ],
        "limits": [
            "One week. Gambling viewing moves with events and individual streamers.",
            "Category labels are the streamers' own. A slots stream filed under Just Chatting counts as "
            "Just Chatting.",
            "The Twitch sampler sees only the top 30 streams of each category at a time, so Twitch channel "
            "counts are floors and Twitch shares in very large categories miss the long tail.",
            "No absolute viewer or hours-watched totals are published, because the samplers measure shares "
            "more reliably than totals.",
        ],
    },
    # ------------------------------------------------------------------
    {
        "slug": "kick-twitch-simulcasting-2026-09-28",
        "title": "Kick and Twitch simulcasting, week of 28 September 2026",
        "kaggle_title": "Kick and Twitch Simulcasting, Sep-Oct 2026",
        "subtitle": "5,063 streamers live on both at once and where their viewers watched",
        "summary": (
            "Streamers who broadcast on Kick and Twitch at the same time from 28 September to 4 October "
            "2026, and how their concurrent viewers split between the two platforms. Twitch drew 83.3% of "
            "the combined viewers and Kick 16.7%."
        ),
        "measured": "28 September 2026 00:00 UTC to 5 October 2026 00:00 UTC",
        "temporal_coverage": "2026-09-28/2026-10-04",
        "method_urls": [
            ("Kick and Twitch Simulcasts: 83% of Viewers Watch on Twitch",
             SITE + "/learn/kick-and-twitch-simulcasting-measured-where-viewers-watch"),
        ],
        "keywords": ["kick", "twitch", "simulcasting", "multistreaming", "live streaming", "viewership"],
        "files": [
            {
                "name": "summary.csv",
                "description": "Headline measures of the week, including the sensitivity checks.",
                "columns": [
                    ("measure", "string", "What is measured"),
                    ("value", "number", "The value"),
                    ("unit", "string", "count, hours or percent"),
                    ("note", "string", "How to read it"),
                ],
            },
            {
                "name": "kick_share_distribution.csv",
                "description": "Simulcasters grouped by the share of their combined viewers that watched on Kick.",
                "columns": [
                    ("kick_share_band", "string", "Share of the streamer's combined viewers on Kick"),
                    ("simulcasters", "integer", "Streamers in the band"),
                ],
            },
            {
                "name": "split_by_audience_size.csv",
                "description": "Kick's share of combined viewers by the simulcaster's average combined audience.",
                "columns": [
                    ("avg_combined_viewers_band", "string", "Average combined viewers while simulcasting"),
                    ("simulcasters", "integer", "Streamers in the band"),
                    ("kick_share_of_combined_viewers_pct", "number", "Kick's share of the band's combined viewers"),
                ],
            },
            {
                "name": "top_channels_simulcasting.csv",
                "description": "How many of each platform's most watched channels of the week simulcast on the other.",
                "columns": [
                    ("top_n", "integer", "The N most watched channels on the platform in the week"),
                    ("twitch_channels_simulcasting_on_kick", "integer", "Of Twitch's top N"),
                    ("kick_channels_simulcasting_on_twitch_min", "integer", "Of Kick's top N, a minimum (see limits)"),
                ],
            },
            {
                "name": "twitch_category_split.csv",
                "description": "Every Twitch category with 10 or more simulcasters, ranked by combined viewing during simulcasts.",
                "columns": [
                    ("rank_by_simulcast_viewing", "integer", "1 = the category with the most combined viewing during simulcasts"),
                    ("twitch_category", "string", "The simulcaster's main Twitch category"),
                    ("simulcasters", "integer", "Streamers whose main Twitch category this was"),
                    ("kick_share_of_combined_viewers_pct", "number", "Kick's share of those streamers' combined viewers"),
                ],
            },
            {
                "name": "kick_category_simulcast_share.csv",
                "description": "For Kick's largest categories, the share of Kick viewing that came from simulcasts.",
                "columns": [
                    ("rank_by_kick_viewing", "integer", "1 = the most watched Kick category of the week"),
                    ("kick_category", "string", "Kick category slug"),
                    ("simulcast_share_of_category_viewing_min_pct", "number", "Minimum share of the category's Kick viewing that came from simulcasting channels"),
                ],
            },
        ],
        "method": [
            "Both samplers read every 15 minutes: the Kick sampler walks Kick's whole public live directory "
            "(201,145 channels in the week), the Twitch sampler reads every category and records up to 30 "
            "streams per category, the most watched first (388,927 channels in the week).",
            "A simulcaster is a Kick channel and a Twitch channel with the same name (compared in lower case "
            "with hyphens and underscores removed) that were both live in the same 15-minute block for at "
            "least four blocks (one hour) in the week, in matching categories in at least half of those "
            "blocks. 11,782 names were live on both platforms at some point; 6,736 overlapped for an hour "
            "or more; 5,063 of those also matched on category.",
            "Audience split: for each simulcaster, viewer counts on each platform summed over the blocks in "
            "which both streams were read, and Kick's sum divided by the total. Platform totals are sums "
            "over all simulcasters; the median is taken per streamer.",
            "Robustness: repeating the split only in blocks where the Twitch category had fewer than 30 live "
            "streams (so every stream in it was read) gives Kick 16.6% of combined viewers against 16.7% "
            "overall.",
        ],
        "limits": [
            "One week. Simulcasting follows events, contracts and individual streamers.",
            "Matching is by name, time and category. A streamer who uses different names on the two "
            "platforms is missed; a third party rebroadcasting under the same name would be counted.",
            "A Twitch stream is visible only while it is in the top 30 of its category, so every Kick-side "
            "figure is a minimum and Twitch figures describe streams that reached that level.",
            "Channel names are not published here; the files hold totals only.",
        ],
    },
    # ------------------------------------------------------------------
    {
        "slug": "telegram-subscriber-change-2026-08-to-10",
        "title": "Telegram channel subscriber change by topic, August to October 2026",
        "kaggle_title": "Telegram Channel Subscriber Change 2026",
        "subtitle": "Share of 14,874 Telegram channels that lost subscribers, by topic and size",
        "summary": (
            "Which Telegram channels gained or lost subscribers between early August and early October "
            "2026, by topic and starting size. 85.6% of 814 crypto channels lost subscribers, against 64.6% "
            "of all 14,874 channels in the panel."
        ),
        "measured": "First reading 1 to 7 August 2026, last reading 26 September to 2 October 2026",
        "temporal_coverage": "2026-08-01/2026-10-02",
        "method_urls": [
            ("Crypto Telegram Channels Are Shrinking: 86% Lost Subscribers",
             SITE + "/learn/crypto-telegram-channels-are-losing-subscribers-measured"),
        ],
        "keywords": ["telegram", "channels", "subscribers", "crypto", "audience growth"],
        "files": [
            {
                "name": "subscriber_change_by_category.csv",
                "description": "Share of channels that lost or gained subscribers, and the median change, by topic.",
                "columns": [
                    ("category", "string", "Topic label from a keyword classifier, or Not classified, or All channels"),
                    ("channels", "integer", "Channels in the panel with that label"),
                    ("lost_subscribers_pct", "number", "Share of those channels whose last reading was lower than their first"),
                    ("gained_subscribers_pct", "number", "Share whose last reading was higher"),
                    ("median_change_pct", "number", "Median percentage change in subscribers between the two readings"),
                ],
            },
            {
                "name": "shrink_rate_by_size.csv",
                "description": "Share of channels that lost subscribers, by starting size and topic.",
                "columns": [
                    ("starting_size_band", "string", "Subscribers at the first reading"),
                    ("category", "string", "Topic label"),
                    ("channels", "integer", "Channels in the cell; empty when too few to publish"),
                    ("lost_subscribers_pct", "number", "Share that lost subscribers; empty when too few to publish"),
                ],
            },
        ],
        "method": [
            "PlayerSells' crawler stores a daily subscriber reading for the Telegram channels it tracks "
            "closely. For each channel the first reading between 1 and 7 August 2026 was compared with the "
            "last reading between 26 September and 2 October 2026, a median of 62 days later.",
            "Only broadcast channels with at least 1,000 subscribers at the first reading are included; "
            "groups are excluded. That leaves 14,874 channels.",
            "Topic labels come from a keyword classifier over each channel's name and description. 3,471 of "
            "the 14,874 channels carry a label; the rest are Not classified. Topics with fewer than 150 "
            "channels are not shown.",
            "Every central figure is a median.",
        ],
        "limits": [
            "The panel is made of large channels: only 27 of the 14,874 started below 10,000 subscribers and "
            "the median channel started with 121,871.",
            "The panel is not a random sample of Telegram. Private channels and channels nobody links to "
            "are missing.",
            "Topic labels are approximate and about three quarters of the panel has none.",
            "Nine weeks is short, and the data does not say why channels lost subscribers.",
        ],
    },
    # ------------------------------------------------------------------
    {
        "slug": "telegram-reach-benchmarks-2026-10",
        "title": "Telegram channel reach per post by size and niche, October 2026 edition",
        "kaggle_title": "Telegram Reach Benchmarks, October 2026",
        "subtitle": "Views per subscriber for 139,115 Telegram channels, by size and niche",
        "summary": (
            "How many views a Telegram channel's average post gets per subscriber, for every public "
            "broadcast channel with at least 1,000 subscribers whose page PlayerSells read in the 60 days "
            "to 3 October 2026. The typical channel with 1,000 to 5,000 subscribers reaches 27.5% of its "
            "subscribers per post; above 500,000 it is 3.1%."
        ),
        "measured": "3 October 2026 (pages read 4 August to 3 October 2026)",
        "temporal_coverage": "2026-08-04/2026-10-03",
        "method_urls": [
            ("What is a good Telegram engagement rate?", SITE + "/telegram-engagement-rate"),
        ],
        "keywords": ["telegram", "engagement rate", "reach", "benchmarks", "views per subscriber"],
        "files": [
            {
                "name": "reach_by_size.csv",
                "description": "Distribution of views per subscriber in each subscriber band, plus an all-channels row.",
                "columns": [
                    ("band", "string", "Subscriber band, or all"),
                    ("min_subscribers", "integer", "Lower bound of the band (inclusive)"),
                    ("max_subscribers", "integer", "Upper bound of the band (exclusive); empty for the top band"),
                    ("channels", "integer", "Channels measured in the band"),
                    ("p10_reach_pct", "number", "10th percentile of average views per post divided by subscribers, in percent"),
                    ("p25_reach_pct", "number", "25th percentile"),
                    ("median_reach_pct", "number", "Median"),
                    ("p75_reach_pct", "number", "75th percentile"),
                    ("p90_reach_pct", "number", "90th percentile"),
                    ("median_views_per_post", "integer", "Median average views per post"),
                ],
            },
            {
                "name": "reach_by_niche.csv",
                "description": "Median views per subscriber by niche, channels with 5,000 to 100,000 subscribers.",
                "columns": [
                    ("niche", "string", "Topic label from a keyword classifier"),
                    ("channels", "integer", "Channels measured"),
                    ("median_reach_pct", "number", "Median average views per post divided by subscribers, in percent"),
                ],
            },
        ],
        "method": [
            "For every public channel it tracks, PlayerSells reads the subscriber count and the view counts "
            "of the most recent posts from the channel's public t.me preview. Reach per post is the average "
            "view count divided by the subscriber count.",
            "The table counts every qualifying channel with no sampling: broadcast channels with at least "
            "1,000 subscribers, a view count above zero and a public page read between 4 August and "
            "3 October 2026. 139,115 channels, measured on 3 October 2026 at 14:29 UTC.",
            "Across all of them the median is 14.5%, and 10.1% of channels average more views per post than "
            "they have subscribers.",
            "The niche table holds channels with 5,000 to 100,000 subscribers that the classifier assigned a "
            "niche, in niches with at least 200 such channels.",
        ],
        "limits": [
            "Private and invite-only channels, and groups, cannot be measured this way.",
            "Average views include posts that are still collecting views, so channels that post many times a "
            "day can read lower than their settled reach.",
            "Views per subscriber above 100% come from forwards, cross-posts or paid promotion.",
            "This is a dated edition, re-measured once a quarter.",
        ],
    },
    # ------------------------------------------------------------------
    {
        "slug": "x-reach-per-follower-premium-2026",
        "title": "X (Twitter) views per follower by account size and Premium badge, 2026",
        "kaggle_title": "X Views per Follower and Premium Badge 2026",
        "subtitle": "Post views per follower for 60,892 X accounts, Premium vs no badge",
        "summary": (
            "How many views an X account's typical post gets relative to its follower count, by account "
            "size, and how accounts with the blue Premium badge compare with no-badge accounts of the same "
            "size. Premium accounts drew 1.6x to 1.8x the views per follower between 5,000 and 1 million "
            "followers. This is a correlation, not proof that Premium causes it."
        ),
        "measured": "Engagement records computed 19 August to 3 October 2026, each covering 30 days of posts",
        "temporal_coverage": "2026-08-19/2026-10-03",
        "method_urls": [
            ("X Premium Linked to 1.6x-1.8x More Reach at the Same Size",
             SITE + "/learn/does-x-premium-increase-reach-60000-accounts-compared"),
        ],
        "keywords": ["twitter", "x", "premium", "reach", "views", "engagement", "verification"],
        "files": [
            {
                "name": "reach_by_follower_band.csv",
                "description": "Median post views and engagement as a share of followers, by follower band.",
                "columns": [
                    ("follower_band", "string", "Follower band"),
                    ("accounts", "integer", "Accounts in the band"),
                    ("median_followers", "integer", "Median follower count inside the band"),
                    ("median_views_per_post", "integer", "Median of the accounts' median original-post views"),
                    ("views_per_follower_pct", "number", "Median views as a share of followers"),
                    ("views_per_follower_p25_pct", "number", "25th percentile"),
                    ("views_per_follower_p75_pct", "number", "75th percentile"),
                    ("engagement_per_follower_pct", "number", "Median likes, replies, reposts and quotes on the median post, as a share of followers"),
                ],
            },
            {
                "name": "premium_vs_no_badge.csv",
                "description": "Views per follower for Premium and no-badge accounts of the same size.",
                "columns": [
                    ("follower_band", "string", "Follower band"),
                    ("band_note", "string", "Median follower counts of the two groups, as published"),
                    ("premium_accounts", "integer", "Accounts with the blue badge and no organisation badge"),
                    ("no_badge_accounts", "integer", "Accounts with no badge"),
                    ("premium_views_per_follower_pct", "number", "Median for Premium accounts"),
                    ("no_badge_views_per_follower_pct", "number", "Median for no-badge accounts"),
                    ("ratio", "number", "Premium divided by no badge; empty where there are too few accounts to compare"),
                ],
            },
            {
                "name": "premium_by_posting_rate.csv",
                "description": "The Premium comparison split by how often accounts post.",
                "columns": [
                    ("follower_band", "string", "Follower band"),
                    ("posts_per_day", "string", "Posting-rate group"),
                    ("premium_accounts", "integer", "Premium accounts in the group"),
                    ("no_badge_accounts", "integer", "No-badge accounts in the group"),
                    ("premium_views_per_follower_pct", "number", "Median for Premium accounts"),
                    ("no_badge_views_per_follower_pct", "number", "Median for no-badge accounts"),
                ],
            },
        ],
        "method": [
            "PlayerSells' X engine reads the recent public posts of accounts in its index and keeps one "
            "engagement record per account, covering the 30 days before it was computed. Records computed "
            "between 19 August and 3 October 2026 are used.",
            "Accounts with at least 10 original posts in the window and at most 10% retweets are kept: "
            "60,892 accounts. Reach is the median view count of the account's original posts divided by its "
            "follower count when the record was computed.",
            "Premium means the blue badge and no organisation badge. 6,955 accounts with gold or grey "
            "organisation badges are left out of the comparison, leaving 53,937. The badge is read at the "
            "most recent crawl, a median of 7.2 days after the engagement record.",
            "Every figure is a median.",
        ],
        "limits": [
            "Correlation only. People who pay for Premium may differ in ways the data cannot see.",
            "Not a random sample of X: the engine reads accounts in size tiers, largest first, so each band "
            "is dense near its top. Use the median follower count of each band.",
            "Views are X's own impression counter and include people who do not follow the account.",
            "Badge status is current, not historical, and Premium and Premium+ cannot be told apart.",
        ],
    },
    # ------------------------------------------------------------------
    {
        "slug": "x-engagement-benchmarks-2026-10",
        "title": "X (Twitter) engagement rate benchmarks and posting pattern effects, October 2026",
        "kaggle_title": "X Engagement Rate Benchmarks, October 2026",
        "subtitle": "Engagement rate by follower band, plus timing, media and link effects",
        "summary": (
            "Engagement rate percentiles for 152,291 measured X accounts, broken down by follower band, and "
            "45 posting pattern effects (hour, weekday, length, hashtags, links, media) measured within "
            "accounts with 95% intervals."
        ),
        "measured": "Trailing 30-day windows ending 6 and 7 October 2026 (see the files)",
        "temporal_coverage": "2026-09-06/2026-10-07",
        "method_urls": [
            ("What Is a Good Engagement Rate on X?", SITE + "/insights/engagement-rate-benchmarks"),
            ("X Engagement Insights", SITE + "/insights"),
            ("Machine-readable findings (JSON)", SITE + "/insights/data.json"),
        ],
        "keywords": ["twitter", "x", "engagement rate", "benchmarks", "best time to post", "hashtags"],
        "files": [
            {
                "name": "engagement_rate_percentiles.csv",
                "description": "Engagement rate percentiles across all measured accounts.",
                "columns": [
                    ("statistic", "string", "p10, p25, p50, p75, p90 or mean"),
                    ("engagement_rate_pct", "number", "Median interactions per original post divided by followers, in percent"),
                    ("accounts", "integer", "Accounts in the measured population"),
                    ("window_end", "date", "Last day of the 30-day window"),
                ],
            },
            {
                "name": "engagement_rate_by_follower_band.csv",
                "description": "Engagement rate quartiles by follower band. Bands with fewer than 30 accounts are not shown.",
                "columns": [
                    ("follower_band", "string", "Follower band"),
                    ("accounts", "integer", "Accounts in the band"),
                    ("p25_engagement_rate_pct", "number", "Lower quartile"),
                    ("median_engagement_rate_pct", "number", "Median"),
                    ("p75_engagement_rate_pct", "number", "Upper quartile"),
                    ("window_end", "date", "Last day of the 30-day window"),
                ],
            },
            {
                "name": "posting_pattern_effects.csv",
                "description": "Within-account effect of a posting choice on engagement, with a distribution-free 95% interval.",
                "columns": [
                    ("dimension", "string", "hour_utc, dow, length_bucket, hashtag_count, link, media or video"),
                    ("bucket", "string", "The value of the dimension"),
                    ("label", "string", "Readable label"),
                    ("effect_pct", "number", "Median per-account change in engagement on posts in the bucket against the same accounts' other posts"),
                    ("effect_lo_pct", "number", "Lower end of the 95% interval"),
                    ("effect_hi_pct", "number", "Upper end of the 95% interval"),
                    ("significant", "boolean", "true when the effect survives a Benjamini-Hochberg multiple-testing correction across all findings and at least 30 accounts contribute. A raw 95% interval that excludes zero is not enough on its own"),
                    ("accounts", "integer", "Accounts contributing"),
                    ("accounts_agreeing", "integer", "Accounts whose own effect points the same way as the median"),
                    ("posts", "integer", "Posts in the bucket"),
                    ("median_multiple", "number", "Median of the per-account engagement multiples"),
                    ("p90_multiple", "number", "90th percentile of the per-account multiples"),
                    ("window_end", "date", "Last day of the 30-day window"),
                ],
            },
        ],
        "method": [
            "Engagement rate is the median number of interactions (likes, reposts, replies and quotes) on an "
            "account's original posts over a 30-day window, divided by the account's follower count. "
            "Replies and reposts by the account are excluded.",
            "Percentiles are computed in the database over every account with at least 8 original posts in "
            "the window, with linear interpolation. The measured population held 152,291 accounts, from 985 "
            "to 242M followers with a median of 78K.",
            "Posting pattern effects compare, within each account, the median engagement of posts in a "
            "bucket with the same account's other posts, giving one ratio per account. The effect is the "
            "median of those ratios with a distribution-free 95% interval, so account size cancels out and "
            "the unit of evidence is the account, not the post. A finding is marked significant only after "
            "a Benjamini-Hochberg correction for testing many buckets at once, so a few rows have a raw "
            "interval that excludes zero and are still reported as no measurable difference.",
            "These figures are recomputed daily on playersells.com. This file is a snapshot; build.py "
            "--refresh takes a new one.",
        ],
        "limits": [
            "The accounts are the ones the catalog has scanned deeply enough to produce a stable median. The "
            "catalog is scanned largest first, so this is not a random sample of X.",
            "Pooled percentiles mix very different account sizes. Compare an account with its own band.",
            "Effects are observational associations, not causal estimates.",
            "Interaction counts are read at collection time, not live.",
        ],
    },
    # ------------------------------------------------------------------
    {
        "slug": "x-link-post-reach-2026-10",
        "title": "Views on X (Twitter) posts with a link against the same account's posts without one, 2026",
        "kaggle_title": "X Link Posts vs Link-Free Posts, Views 2026",
        "subtitle": "Within-account view gap for link posts on X, by size, topic and link placement",
        "summary": (
            "How many views X (Twitter) posts with a link drew compared with the same account's posts without "
            "a link, measured on 6,447,046 original posts from 285,579 accounts published between 15 July and "
            "7 October 2026. For the median account, text posts with a link drew 10.4% fewer views; for "
            "accounts with over 1 million followers, 30.4% fewer; for accounts under 1,000 followers, 16.6% more."
        ),
        "measured": "Original posts published 15 July to 7 October 2026, views read at least 48 hours after posting",
        "temporal_coverage": "2026-07-15/2026-10-07",
        "method_urls": [
            ("Does X Still Penalize Links? 6.4 Million Posts Measured",
             SITE + "/learn/does-x-still-penalize-links-we-measured-6-million-posts"),
        ],
        "keywords": ["twitter", "x", "links", "reach", "views", "algorithm", "engagement", "social media"],
        "files": [
            {
                "name": "link_gap_overall.csv",
                "description": "The within-account view gap for link posts, text-only posts and posts with an image or video.",
                "columns": [
                    ("post_type", "string", "Text only, or with image or video"),
                    ("accounts", "integer", "Accounts with at least three link posts and three link-free posts of this type"),
                    ("views_change_pct", "number", "Median across accounts of (median views of link posts / median views of link-free posts) minus 1, in percent"),
                    ("accounts_with_fewer_views_pct", "number", "Share of those accounts whose link posts got fewer views"),
                ],
            },
            {
                "name": "link_gap_by_follower_band.csv",
                "description": "The same gap by the account's follower count.",
                "columns": [
                    ("follower_band", "string", "Follower band, from the median follower count recorded when the account's posts were read"),
                    ("text_accounts", "integer", "Accounts in the text-only comparison"),
                    ("text_views_change_pct", "number", "Median view change on text posts with a link"),
                    ("media_accounts", "integer", "Accounts in the image or video comparison"),
                    ("media_views_change_pct", "number", "Median view change on image or video posts with a link"),
                ],
            },
            {
                "name": "link_gap_by_category.csv",
                "description": "The same gap by account topic, for topics with at least 100 accounts in the text comparison.",
                "columns": [
                    ("account_category", "string", "Topic from the PlayerSells account classifier, or none assigned"),
                    ("text_accounts", "integer", "Accounts in the text-only comparison"),
                    ("text_views_change_pct", "number", "Median view change on text posts with a link"),
                    ("media_accounts", "integer", "Accounts in the image or video comparison"),
                    ("media_views_change_pct", "number", "Median view change on image or video posts with a link"),
                ],
            },
            {
                "name": "link_gap_by_period.csv",
                "description": "The same gap in three periods of 2026: before Elon Musk's late July statement that X had not penalized links for over a year, after it, and after X's 8 September creator payout change.",
                "columns": [
                    ("period_2026", "string", "Publication dates of the posts"),
                    ("text_accounts", "integer", "Accounts in the text-only comparison inside the period"),
                    ("text_views_change_pct", "number", "Median view change on text posts with a link"),
                    ("media_accounts", "integer", "Accounts in the image or video comparison inside the period"),
                    ("media_views_change_pct", "number", "Median view change on image or video posts with a link"),
                ],
            },
            {
                "name": "engagement_per_view_change.csv",
                "description": "Change in likes, replies, reposts and bookmarks per view on link posts against the same account's link-free posts.",
                "columns": [
                    ("measure", "string", "Engagement measure per view"),
                    ("text_change_pct", "number", "Median change for text posts with a link, from each group's totals"),
                    ("media_change_pct", "number", "Median change for image or video posts with a link"),
                ],
            },
            {
                "name": "link_placement.csv",
                "description": "Views on posts with the link in the post and posts with the link only in the author's own reply, against the same account's posts with no link.",
                "columns": [
                    ("link_location", "string", "In the post, or in the author's own reply"),
                    ("post_type", "string", "Text only, or with image or video"),
                    ("accounts", "integer", "Accounts with at least three link-in-reply posts and three posts in the group"),
                    ("views_change_vs_no_link_pct", "number", "Median view change against the same account's posts with no link"),
                ],
            },
        ],
        "method": [
            "PlayerSells' X crawler reads public posts of the accounts in its directory. Every original post "
            "it had read that was published between 15 July and 7 October 2026 is used: 6,447,046 posts from "
            "285,579 accounts. Reposts, quote posts, replies and thread continuations are excluded. Only posts "
            "whose view counter was read at least 48 hours after publication are kept.",
            "A link post is one for which X reports at least one URL. Uploaded photos and videos are not links. "
            "Posts are split into text only and posts with an image or video.",
            "For each account with at least three link posts and three link-free posts of the same type, the "
            "median views of its link posts are divided by the median views of its link-free posts. Tables "
            "report the median of those ratios across accounts, as a percent change. 68,604 accounts had at "
            "least three posts with a link and three without.",
            "A link-in-reply post is an original post without a link whose author replied to it with a post "
            "that carries a link.",
        ],
        "limits": [
            "Observational: comparing an account with itself removes differences between accounts, not "
            "differences between the posts an account chooses to link.",
            "The figures describe outcomes. They cannot show whether X applies a rule to links.",
            "The crawler reads the largest accounts first, so small accounts are fewer in the sample.",
            "Views are X's own impression counter, taken as published.",
            "No post data from before July 2026 is included.",
        ],
    },
    # ------------------------------------------------------------------
    {
        "slug": "x-account-sale-prices-2026-10",
        "title": "Prices X (Twitter) accounts sold for in completed escrow deals, 2026",
        "kaggle_title": "X (Twitter) Account Sale Prices, Escrow Deals 2026",
        "subtitle": "Final sale prices of 187 X accounts by follower count, against asking prices",
        "crawler": False,
        "summary": (
            "What X (Twitter) accounts actually sold for in 187 completed PlayerSells escrow deals between "
            "21 May and 19 October 2026: final prices paid, not asking prices. The median sale was $60 and half "
            "of all sales closed between $19 and $125. The median price per 1,000 followers fell from $35.48 at "
            "1,000 to 2,500 followers to $6.93 at 20,000 and up. 69.5% of accounts sold at their asking price."
        ),
        "measured": "Completed sales 21 May to 19 October 2026, read 20 October 2026",
        "temporal_coverage": "2026-05-21/2026-10-19",
        "method_urls": [
            ("What X Accounts Actually Sell For: 187 Escrow Sales",
             SITE + "/learn/what-x-accounts-actually-sell-for-2026-escrow-data"),
            ("X (Twitter) account prices, updated from every completed sale",
             SITE + "/pricing/x-account-prices-2026"),
        ],
        "keywords": ["twitter", "x", "account prices", "social media accounts", "marketplace", "escrow",
                     "creator economy", "prices"],
        "files": [
            {
                "name": "sale_prices_by_follower_band.csv",
                "description": "Completed sales by the account's follower count: median and middle 50% of the sale price, and the median price per 1,000 followers.",
                "columns": [
                    ("follower_band", "string", "Follower count recorded on the listing when it sold"),
                    ("sales", "integer", "Completed sales in the band"),
                    ("median_usd", "number", "Median final sale price, US dollars"),
                    ("p25_usd", "number", "25th percentile sale price"),
                    ("p75_usd", "number", "75th percentile sale price"),
                    ("median_followers", "integer", "Median follower count of the accounts sold"),
                    ("median_usd_per_1000_followers", "number", "Median across sales of price divided by followers, times 1,000"),
                ],
            },
            {
                "name": "discount_vs_asking_price.csv",
                "description": "Share of completed sales that closed below the listing's asking price, and the median discount of those.",
                "columns": [
                    ("follower_band", "string", "Follower count recorded on the listing"),
                    ("sales", "integer", "Completed sales in the band"),
                    ("closed_below_ask_pct", "number", "Share of sales whose final price was below the asking price"),
                    ("median_discount_when_below_pct", "number", "Median of (1 - sale price / asking price) among those, in percent"),
                ],
            },
            {
                "name": "asking_vs_sale_price.csv",
                "description": "Median asking price of X accounts listed on 20 October 2026 against the median completed sale price, by follower count.",
                "columns": [
                    ("follower_band", "string", "Follower count on the listing"),
                    ("live_listings", "integer", "X accounts listed for sale on 20 October 2026"),
                    ("median_ask_usd", "number", "Median asking price of those listings"),
                    ("median_sale_usd", "number", "Median completed sale price in the band"),
                    ("ask_divided_by_sale", "number", "Median ask divided by median sale"),
                ],
            },
            {
                "name": "sell_through_by_asking_price.csv",
                "description": "Share of X listings that sold, by asking price, for listings live on or before 20 September 2026 (at least 30 days on the market).",
                "columns": [
                    ("asking_price", "string", "Current asking price of the listing"),
                    ("listings", "integer", "Listings that went live on or before 20 September 2026"),
                    ("sold", "integer", "Of those, listings with a completed escrow sale by 19 October 2026"),
                    ("sold_pct", "number", "Share sold"),
                ],
            },
            {
                "name": "sales_by_price_bracket.csv",
                "description": "Completed sales by final price bracket.",
                "columns": [
                    ("sale_price", "string", "Final sale price bracket, US dollars"),
                    ("sales", "integer", "Completed sales in the bracket"),
                    ("share_pct", "number", "Share of all 187 sales"),
                ],
            },
            {
                "name": "blue_check_by_follower_band.csv",
                "description": "Median sale price of accounts with and without a blue check, by follower count, independent sellers only; bands with fewer than 5 verified sales are left out.",
                "columns": [
                    ("follower_band", "string", "Follower count on the listing"),
                    ("verified_sales", "integer", "Sales of accounts that showed a blue check when listed"),
                    ("verified_median_usd", "number", "Their median sale price"),
                    ("unverified_sales", "integer", "Sales of accounts without one"),
                    ("unverified_median_usd", "number", "Their median sale price"),
                ],
            },
            {
                "name": "price_by_account_age.csv",
                "description": "Sale price by account age, compared inside each follower band, independent sellers only.",
                "columns": [
                    ("account_age", "string", "Age of the X account when listed"),
                    ("sales", "integer", "Completed sales"),
                    ("price_vs_band_median", "number", "Median of (sale price / median sale of the account's follower band); 1.00 = typical for its size"),
                    ("median_usd", "number", "Median sale price, all sizes mixed"),
                ],
            },
        ],
        "method": [
            "Every figure comes from the PlayerSells marketplace database, read on 20 October 2026. A sale is an "
            "escrow deal for an X account that reached completed status: the account was handed over and the "
            "payment was released to the seller. Cancelled and refunded deals never reach that status. Price is "
            "the final amount the buyer paid, in US dollars; the seller's escrow fee comes out of it.",
            "Follower count, blue check, account age and asking price are the listing's own fields. While a "
            "listing is live they are refreshed from X; they stop updating when it sells.",
            "70 internal records created to fill the seller leaderboard, between two PlayerSells staff accounts, "
            "are excluded, and one sale whose listing had no follower count is left out: 187 sales, one per "
            "listing, from 118 buyers and 90 sellers. The filters are the same as on the live X account prices "
            "page. Medians and percentiles are computed without trimming or weighting.",
            "28 of the 187 sales were accounts sold by the PlayerSells store at set prices of $80 to $400. They "
            "are in the price, discount and bracket tables and left out of the blue check and account age tables, "
            "which compare each sale with the median sale of its follower band among independent sellers.",
            "No account, handle, buyer or seller is included. The files hold aggregates only.",
        ],
        "limits": [
            "187 sales is a small sample; rows with 10 to 25 sales can move as more deals close.",
            "Prices from one escrow marketplace. Private deals and other marketplaces may close at different prices.",
            "Asking prices are read from the listing on 20 October 2026; a seller who edited the price during a "
            "negotiation shows as sold at the ask.",
            "Blue check and account age comparisons are observational and rest on small groups.",
        ],
    },
    {
        "slug": "youtube-view-count-change-2026-10",
        "title": "YouTube public view gains before and after first-frame view counting, 2026",
        "kaggle_title": "YouTube View Count Change, August 2026",
        "subtitle": "Public view gains of 3,565 large YouTube channels around the Aug 24 change",
        "summary": (
            "How fast 3,565 large YouTube channels gained public views in the 28 days after YouTube began counting "
            "views from the first frame of playback on 24 August 2026, against the 28 days before. The median "
            "channel gained views 12.5% faster, against -3.5% and +2.1% in comparisons made entirely before the "
            "change, and total views gained by the same channels fell 8.3%."
        ),
        "measured": "Daily public view counters, 6 July to 19 October 2026, read 23 October 2026",
        "temporal_coverage": "2026-07-06/2026-10-19",
        "method_urls": [
            ("Did YouTube's New View Count Inflate Views? 3,565 Channels",
             SITE + "/learn/did-youtubes-new-view-count-inflate-views-3565-channels-measured"),
        ],
        "keywords": ["youtube", "view count", "engaged views", "creator economy", "video", "social media",
                     "benchmarks"],
        "files": [
            {
                "name": "comparisons.csv",
                "description": "Change in views gained per day, same channels, for windows across, before and after 24 August 2026.",
                "columns": [
                    ("comparison", "string", "Which pair of windows is compared"),
                    ("windows_2026", "string", "The earlier window, against the later window"),
                    ("channels", "integer", "Channels in the comparison"),
                    ("median_change_pct", "number", "Median across channels of (views gained per day, later window / earlier window - 1), in percent"),
                    ("p25_change_pct", "number", "25th percentile of the same"),
                    ("p75_change_pct", "number", "75th percentile of the same"),
                    ("channels_faster_pct", "number", "Share of channels that gained views faster in the later window"),
                    ("total_change_pct", "number", "Change in the sum of views gained across all channels"),
                ],
            },
            {
                "name": "weekly_index.csv",
                "description": "Each channel's weekly view gain against its own average week from 27 July to 24 August 2026, median across 3,564 channels.",
                "columns": [
                    ("week_start", "date", "First day of the 7-day window"),
                    ("median_change_vs_pre_change_week_pct", "number", "Median across channels of (weekly gain / average pre-change week - 1), in percent"),
                    ("channels_above_pre_change_pace_pct", "number", "Share of channels whose weekly gain was above their pre-change average week"),
                    ("total_views_gained_billion", "number", "Sum of public views gained by the channels in the week, billions"),
                ],
            },
            {
                "name": "change_by_subscribers.csv",
                "description": "Main comparison (27 July to 24 August against 24 August to 21 September 2026) by subscriber count on 24 August.",
                "columns": [
                    ("subscribers_on_2026_08_24", "string", "Subscriber band on 24 August 2026; the smallest channel had 1,440,000"),
                    ("channels", "integer", "Channels in the band"),
                    ("median_change_pct", "number", "Median change in views gained per day, in percent"),
                    ("channels_faster_pct", "number", "Share of channels that gained views faster"),
                    ("channels_30pct_faster_pct", "number", "Share of channels that gained views at least 30% faster"),
                    ("total_change_pct", "number", "Change in the sum of views gained"),
                ],
            },
            {
                "name": "change_by_topic_and_language.csv",
                "description": "Main comparison by channel topic (PlayerSells directory label, at least 80 channels) and by main language.",
                "columns": [
                    ("group", "string", "Topic label, Unlabeled, English, or Other or unknown language"),
                    ("channels", "integer", "Channels in the group"),
                    ("median_change_pct", "number", "Median change in views gained per day, in percent"),
                    ("channels_faster_pct", "number", "Share of channels that gained views faster"),
                    ("total_change_pct", "number", "Change in the sum of views gained"),
                ],
            },
        ],
        "method": [
            "PlayerSells' YouTube directory reads the public statistics of the channels it tracks through the YouTube "
            "Data API and keeps one view counter reading per channel per day. The panel is every channel with at "
            "least 20 daily readings before 24 August 2026 (5,981 channels) and a reading on every day from 27 July "
            "to 21 September 2026: 3,681 channels, all with at least 1,440,000 subscribers on 24 August (median "
            "3,080,000). Queries ran on 23 October 2026.",
            "For each channel, views gained per day in a window is the counter at the end minus the counter at the "
            "start, divided by the number of days. A channel's change is the later window over the earlier one. "
            "The tables give the median across channels, the 25th and 75th percentiles, the share of channels that "
            "gained faster, and the change in the sum across channels. Channels with no views gained in the earlier "
            "window are left out (116 in the main comparison). The trend variant uses the least squares slope of "
            "the daily counter in each window.",
            "Comparisons that sit entirely before or entirely after 24 August show how much views drift without a "
            "counting change. The weekly table divides each channel's weekly gain by its average week from 27 July "
            "to 24 August 2026, for the 3,564 channels also read every day to 19 October.",
            "Instrument check, 23 October 2026: for 25 channels, the public view counts of all their uploads added "
            "up to a median 1.0003 times the channel counter, so the channel counter follows the public video "
            "counters that viewers see.",
            "Topic labels come from the PlayerSells directory's own classification; 1,601 channels in the panel have "
            "none. No channel name, handle or identifier is included. The files hold aggregates only.",
        ],
        "limits": [
            "Large channels only: every channel in the panel had at least 1,440,000 subscribers.",
            "There are no 2025 readings for these channels, so late-summer seasonality cannot be fully separated "
            "from the counting change.",
            "The channel counter mixes long-form videos, Shorts, live streams and podcasts. Shorts views were "
            "already counted from the first frame before 24 August 2026.",
            "Public counters only: no engaged views, watch time or unique viewers.",
            "Public counters sometimes pause for a day and then catch up, so single weeks are noisy.",
        ],
    },
    {
        "slug": "kick-twitch-simulcast-persistence-2026-10",
        "title": "Do streamers keep simulcasting? Kick and Twitch simulcasters over four weeks, 2026",
        "kaggle_title": "Kick and Twitch Simulcast Persistence, 2026",
        "subtitle": "How many Kick and Twitch simulcasters do it again the next week, and who stops",
        "summary": (
            "The same Kick and Twitch streamers followed for four weeks, 28 September to 26 October 2026. "
            "10,328 streamers were live on both platforms at once, under the same name and in the same category, "
            "for at least an hour in at least one week. 49.3% did it in only one week and 15.4% in all four; "
            "from one week to the next, 42.3% stopped. The streamers who simulcast every week carried 71.8% of "
            "all simulcast viewing."
        ),
        "measured": "15-minute live samples, weeks of 28 September to 26 October 2026 (UTC), read 27 October 2026",
        "temporal_coverage": "2026-09-28/2026-10-26",
        "method_urls": [
            ("Do Streamers Keep Simulcasting? 10,328 Tracked for 4 Weeks", SITE + "/learn/do-streamers-keep-simulcasting-kick-and-twitch-four-weeks-measured"),
        ],
        "keywords": ["kick", "twitch", "simulcasting", "multistreaming", "live streaming", "creator economy",
                     "streamers"],
        "files": [
            {
                "name": "weekly_series.csv",
                "description": "Simulcasters and the audience split in each of the four weeks.",
                "columns": [
                    ("week_2026", "string", "The 7-day week, UTC"),
                    ("simulcasters", "integer", "Streamers live on Kick and Twitch at once for at least an hour in the week, same name, matching category"),
                    ("kick_share_of_combined_viewers_pct", "number", "Kick viewers as a share of Kick plus Twitch viewers, summed over the blocks live on both"),
                    ("median_streamer_kick_share_pct", "number", "Median across simulcasters of their own Kick share"),
                    ("hours_live_on_both", "integer", "Hours live on both platforms, all simulcasters"),
                    ("kick_channels_live_2h_that_simulcast_pct", "number", "Share of Kick channels live 2 hours or more in the week that were simulcasters"),
                ],
            },
            {
                "name": "week_to_week.csv",
                "description": "How many of a week's simulcasters simulcast again the following week.",
                "columns": [
                    ("weeks_2026", "string", "The first week, then the following week"),
                    ("simulcasters_first_week", "integer", "Simulcasters in the first week"),
                    ("simulcast_again_pct", "number", "Share who met the same definition in the following week"),
                    ("stopped_pct", "number", "Share who did not"),
                    ("new_in_second_week", "integer", "Simulcasters of the following week who were not simulcasters in the first"),
                    ("new_share_of_second_week_pct", "number", "The same as a share of the following week's simulcasters"),
                    ("first_week_viewing_that_continued_pct", "number", "Share of the first week's simulcast viewer hours that belonged to streamers who continued"),
                ],
            },
            {
                "name": "persistence_by_group.csv",
                "description": "Share who simulcast again the next week, by hours simulcast, audience size and Kick verified badge in the first week (three steps pooled), with a check in fully read Twitch categories.",
                "columns": [
                    ("group", "string", "Group in the first week"),
                    ("simulcaster_weeks", "integer", "Weekly simulcasters in the group, three week-to-week steps pooled"),
                    ("simulcast_again_next_week_pct", "number", "Share who simulcast again the following week"),
                    ("fully_read_check_streamers", "integer", "Oct 13 to 19 simulcasters live on Kick for at least 2 hours the next week in blocks where every Twitch stream of the matching category was read"),
                    ("fully_read_check_seen_simulcasting_pct", "number", "Share of those seen live on Twitch for at least an hour of those blocks"),
                ],
            },
            {
                "name": "persistence_by_kick_share.csv",
                "description": "Share who simulcast again the next week by the streamer's Kick share of combined viewers, overall and within bands of hours simulcast.",
                "columns": [
                    ("kick_share_of_combined_viewers", "string", "The streamer's Kick share in the first week"),
                    ("simulcaster_weeks", "integer", "Weekly simulcasters in the band, three steps pooled"),
                    ("simulcast_again_all_pct", "number", "Share who simulcast again"),
                    ("simulcast_again_under_2h_pct", "number", "The same, streamers who simulcast under 2 hours that week"),
                    ("simulcast_again_2_to_10h_pct", "number", "The same, 2 to 10 hours"),
                    ("simulcast_again_10_to_30h_pct", "number", "The same, 10 to 30 hours"),
                    ("simulcast_again_30h_plus_pct", "number", "The same, 30 hours or more"),
                    ("fully_read_check_seen_simulcasting_pct", "number", "Fully read check as in persistence_by_group.csv"),
                ],
            },
            {
                "name": "weeks_simulcasting.csv",
                "description": "Streamers who simulcast at least once in the four weeks, by the number of weeks they did.",
                "columns": [
                    ("weeks_simulcasting_of_4", "integer", "Weeks in which the streamer met the simulcast definition"),
                    ("streamers", "integer", "Streamers"),
                    ("share_of_streamers_pct", "number", "Share of the streamers who simulcast at least once"),
                    ("share_of_simulcast_viewing_pct", "number", "Share of all Kick plus Twitch viewer hours while live on both, four weeks"),
                    ("median_hours_simulcast_per_week", "number", "Median over the streamers' simulcasting weeks"),
                    ("median_kick_share_pct", "number", "Median Kick share of combined viewers over the same weeks"),
                ],
            },
            {
                "name": "after_stopping.csv",
                "description": "What streamers did in the week after they stopped simulcasting (three steps pooled).",
                "columns": [
                    ("following_week", "string", "Status in the following week"),
                    ("times", "integer", "Cases"),
                    ("share_pct", "number", "Share of cases"),
                    ("share_of_their_earlier_simulcast_viewing_pct", "number", "Share of the stopped streamers' simulcast viewer hours in the week before"),
                ],
            },
            {
                "name": "same_streamer_test.csv",
                "description": "Same streamer, category and 3-hour window of the day: viewers in simulcast hours against single-platform hours, Oct 13 to 19 and Oct 20 to 26, 2026.",
                "columns": [
                    ("comparison", "string", "What is compared"),
                    ("median_change_oct13_19_pct", "number", "Median change across channels, Oct 13 to 19"),
                    ("channels_oct13_19", "integer", "Channels in the comparison, Oct 13 to 19"),
                    ("median_change_oct20_26_pct", "number", "Median change across channels, Oct 20 to 26"),
                    ("channels_oct20_26", "integer", "Channels in the comparison, Oct 20 to 26"),
                ],
            },
        ],
        "method": [
            "Two PlayerSells samplers run every 15 minutes. The Kick sampler reads Kick's whole live directory with "
            "each channel's viewer count and category. The Twitch sampler reads the top 30 live streams of every "
            "Twitch category, because Twitch's public API stops paging there.",
            "A streamer is a simulcaster in a week when the Kick channel name and the Twitch login match after "
            "lower-casing and removing '-' and '_', both are live in the same 15-minute block in at least 4 blocks "
            "(an hour), and the categories match in at least half of those blocks. A simulcaster 'simulcast again' "
            "when the same name met the definition the following week.",
            "Weeks: 28 September to 4 October, 6 to 12 October, 13 to 19 October and 20 to 26 October 2026, UTC. "
            "Raw samples are kept for about 8 days, so the first three weeks were rebuilt from the per-channel "
            "outputs saved when each week was first measured; the counts match the articles published then.",
            "The fully read check uses only blocks where the same-named Twitch category had fewer than 30 live "
            "streams, so a missing Twitch stream is a real absence. No channel name, handle or identifier is "
            "included. The files hold aggregates only.",
        ],
        "limits": [
            "Twitch is read only for the top 30 streams of each category, so some streamers counted as stopping "
            "were still live on Twitch; the fully read check covers one step only.",
            "Streamers using different names on Kick and Twitch are missed, and a change of name looks like stopping.",
            "Four weeks only; 5 October 2026 is not covered.",
            "Behaviour only: no Partner status, contracts, payouts or reasons for stopping.",
        ],
    },
    {
        "slug": "streamer-awards-2026-nominees-kick-twitch",
        "title": "Where do the 2026 Streamer Awards nominees stream? Kick and Twitch watch time, 2026",
        "kaggle_title": "Streamer Awards 2026 Nominees on Kick and Twitch",
        "subtitle": "Kick's share of the nominees' watch time against the most-watched English-language channels",
        "summary": (
            "The 110 nominees of the 28 single-streamer categories of the 2026 Streamer Awards, the first "
            "edition open to Kick streamers, measured on Kick and Twitch from 28 September to 2 November 2026. "
            "12 were live on Kick for at least an hour and 5 drew more viewing on Kick than on Twitch. "
            "Kick carried 4.5% of the nominees' combined Kick and Twitch watch time, against "
            "21.9% for the 1,000 most-watched English-language channels on the two platforms."
        ),
        "measured": "15-minute live samples, 28 September to 2 November 2026 (UTC), read 3 November 2026",
        "temporal_coverage": "2026-09-28/2026-11-02",
        "method_urls": [
            ("Streamer Awards 2026 Nominees: 4.5% of Watch Time on Kick", SITE + "/learn/where-do-streamer-awards-2026-nominees-stream-kick-and-twitch-measured"),
        ],
        "keywords": ["kick", "twitch", "streamer awards", "live streaming", "creator economy", "streamers"],
        "files": [
            {
                "name": "nominees_by_platform.csv",
                "description": "Nominees by the platforms they were live on for at least an hour in the five weeks.",
                "columns": [
                    ("where_streamed", "string", "Twitch only, both, Kick only, or neither"),
                    ("nominees", "integer", "Nominees"),
                    ("share_pct", "number", "Share of the 110 nominees"),
                ],
            },
            {
                "name": "kick_share_benchmark.csv",
                "description": "Kick's share of watch time among the most-watched Kick and Twitch channels (English-language and all languages) and among the nominees.",
                "columns": [
                    ("group", "string", "Channel group"),
                    ("kick_channels", "string", "Kick channels in the English-language group (for the nominees: nominees active on Kick)"),
                    ("kick_share_of_watch_time_english_pct", "number", "Kick hours watched as a share of Kick plus Twitch hours watched, English-language channels"),
                    ("kick_share_of_watch_time_all_languages_pct", "number", "The same without the language filter"),
                ],
            },
            {
                "name": "categories.csv",
                "description": "Award categories with any Kick viewing (categories at 0.0% omitted).",
                "columns": [
                    ("category", "string", "Award category"),
                    ("nominees", "integer", "Nominees in the category"),
                    ("active_on_kick", "integer", "Nominees live on Kick for at least an hour"),
                    ("mainly_on_kick", "integer", "Nominees with more Kick than Twitch watch time"),
                    ("kick_share_of_watch_time_pct", "number", "Kick share of the category nominees' combined watch time"),
                ],
            },
            {
                "name": "weekly.csv",
                "description": "The nominee group week by week.",
                "columns": [
                    ("week_2026", "string", "The 7-day week, UTC"),
                    ("nominees_live_on_kick_1h_plus", "integer", "Nominees live on Kick for at least an hour that week"),
                    ("kick_share_of_watch_time_pct", "number", "Kick share of the group's Kick plus Twitch watch time"),
                ],
            },
        ],
        "method": [
            "Panel: every unique nominee of the 28 categories of the 2026 Streamer Awards that name one streamer per "
            "nominee (nominee list on Wikipedia, 3 November 2026). Brand, game, group, duo, collab, marathon, event and "
            "series categories are left out.",
            "Each name was matched to a Twitch channel whose login or display name equals it and to a Kick channel whose "
            "name equals it and that carries Kick's verified badge; three Twitch matches use a handle variant.",
            "Two PlayerSells samplers run every 15 minutes: Kick's whole live directory, and the top 30 live streams of "
            "every Twitch category. Hours watched = viewer count at each reading times a quarter hour. Weeks 28 Sep to "
            "4 Oct, 6 to 12 Oct, 13 to 19 Oct, 20 to 26 Oct and 27 Oct to 2 Nov 2026 (UTC).",
            "Benchmark: every Kick and Twitch channel ranked by five-week watch time; language is the channel's language "
            "setting in each platform's directory. No channel name, handle or identifier is included. Aggregates only.",
        ],
        "limits": [
            "Kick and Twitch only: YouTube and other platforms are not measured.",
            "Twitch is read only for the top 30 streams of each category, so Twitch hours of small nominees are a lower bound.",
            "Nominees using a different name on a platform are missed; unverified Kick channels are not used.",
            "Five weeks only; 5 October 2026 is not covered. Displayed viewer counts are the platforms' own.",
        ],
    },
    {
        "slug": "bluesky-election-night-2026-large-accounts",
        "title": "Bluesky's 2026 US midterm election night spike among accounts with 10,000+ followers",
        "kaggle_title": "Bluesky Election Night 2026, Large Accounts",
        "subtitle": "Daily posts of 34,033 large Bluesky accounts before, during and after the 2026 US midterms",
        "summary": (
            "Daily posting by a fixed panel of 34,033 Bluesky accounts with 10,000 or more followers, from "
            "6 October to 11 November 2026. On 4 November 2026 (UTC), the night the US midterm results came in, the panel "
            "posted 59.5% more than on the same weekday in the four weeks before; four days later the excess "
            "was 5.4%. Over election week the panel wrote 23.5% more than in a normal week. "
            "Breakdowns by topic label, profile language, follower band and account creation date, plus weekly net new followers."
        ),
        "measured": "Daily readings of public profile counters, 6 October to 11 November 2026 (UTC), read 13 November 2026",
        "temporal_coverage": "2026-10-06/2026-11-11",
        "method_urls": [
            ("Bluesky's Election Night Spike Faded in Four Days", SITE + "/learn/how-long-did-blueskys-election-night-spike-last-34033-accounts-measured"),
        ],
        "keywords": ["bluesky", "social media", "elections", "us midterms 2026", "posting activity", "at protocol"],
        "files": [
            {
                "name": "daily_posts.csv",
                "description": "Posts and replies written by the panel on each UTC day from 1 to 11 November 2026, against the same weekday average of the four baseline weeks.",
                "columns": [
                    ("day_utc", "date", "UTC day"),
                    ("weekday", "string", "Day of the week"),
                    ("posts", "integer", "Posts and replies by the 34,033 accounts (reposts are not counted)"),
                    ("baseline_same_weekday", "integer", "Average of the same weekday, 6 October to 2 November 2026"),
                    ("difference_pct", "number", "Posts against the baseline, percent"),
                ],
            },
            {
                "name": "by_topic_group.csv",
                "description": "Politics, news, other labelled topics and unlabelled accounts.",
                "columns": [
                    ("account_group", "string", "Topic group (label from keywords in the profile bio)"),
                    ("accounts", "integer", "Accounts in the group"),
                    ("baseline_posts_per_account_per_day", "number", "Posts per account per day in the baseline"),
                    ("peak_day_pct", "number", "4 November against the group's own baseline, percent"),
                    ("election_week_pct", "number", "3 to 9 November against the group's average baseline week, percent"),
                    ("nov_10_11_pct", "number", "10 and 11 November against the same weekdays of the baseline, percent"),
                    ("share_of_extra_posts_pct", "number", "Share of the panel's net extra posts of election week"),
                ],
            },
            {
                "name": "by_topic_label.csv",
                "description": "Single topic labels with at least 300 accounts in the panel.",
                "columns": [
                    ("topic_label", "string", "Topic label"),
                    ("accounts", "integer", "Accounts with the label"),
                    ("peak_day_pct", "number", "4 November against the group's own baseline, percent"),
                    ("election_week_pct", "number", "3 to 9 November against the group's average baseline week, percent"),
                ],
            },
            {
                "name": "by_language.csv",
                "description": "English against all other detected profile languages, and single languages with at least 300 accounts.",
                "columns": [
                    ("profile_language", "string", "Language detected from the profile text"),
                    ("accounts", "integer", "Accounts"),
                    ("peak_day_pct", "number", "4 November against the group's own baseline, percent"),
                    ("election_week_pct", "number", "3 to 9 November against the group's average baseline week, percent"),
                ],
            },
            {
                "name": "by_follower_band.csv",
                "description": "The panel split by follower count on 6 October 2026.",
                "columns": [
                    ("followers_on_oct_6", "string", "Follower band"),
                    ("accounts", "integer", "Accounts"),
                    ("baseline_posts_per_account_per_day", "number", "Posts per account per day in the baseline"),
                    ("peak_day_pct", "number", "4 November against the band's own baseline, percent"),
                    ("election_week_pct", "number", "3 to 9 November against the band's average baseline week, percent"),
                ],
            },
            {
                "name": "by_join_date.csv",
                "description": "The panel split by account creation date, with the share that did not post in the 28 baseline days.",
                "columns": [
                    ("account_created", "string", "Creation period"),
                    ("accounts", "integer", "Accounts"),
                    ("silent_28_days_before_pct", "number", "Share whose post counter did not change from 6 October to 2 November 2026"),
                    ("peak_day_pct", "number", "4 November against the group's own baseline, percent"),
                    ("election_week_pct", "number", "3 to 9 November against the group's average baseline week, percent"),
                ],
            },
            {
                "name": "weekly_net_new_followers.csv",
                "description": "Net change in the panel's combined follower count, Tuesday to Monday weeks.",
                "columns": [
                    ("week_2026", "string", "Week (UTC)"),
                    ("net_new_followers", "integer", "Net new followers across the panel"),
                    ("change_on_previous_week_pct", "number", "Change on the previous week, percent (empty for the first week)"),
                ],
            },
            {
                "name": "x_very_large_accounts.csv",
                "description": "Context only: the same test on a separate sample of very large X accounts (median 3,813,048 followers). Not a platform comparison.",
                "columns": [
                    ("x_account_group", "string", "Group of X accounts"),
                    ("accounts", "integer", "Accounts"),
                    ("peak_day_pct", "number", "4 November against the group's own baseline, percent"),
                    ("election_week_pct", "number", "3 to 9 November against the group's average baseline week, percent"),
                ],
            },
        ],
        "method": [
            "Source: the PlayerSells Bluesky directory reads the public profile counters (followers, posts) of every "
            "account above 10,000 followers about once a day (median 24.4 hours between readings).",
            "For each account the post counter at every midnight UTC was estimated by linear interpolation between the "
            "readings on either side; a day's posts are the difference between consecutive midnights.",
            "Panel: accounts with 10,000+ followers on 6 October 2026 and a reading on both sides of every midnight with "
            "no gap above 50 hours (34,290 accounts), minus 257 accounts that averaged more than 100 posts a day "
            "in the baseline or whose counter fell by 100 or more between two readings: 34,033 accounts.",
            "Baseline: the four Tuesday to Monday weeks from 6 October to 2 November 2026; each day is compared with the "
            "average of the same weekday. Election week is 3 to 9 November 2026.",
            "Topic labels come from keywords in the profile bio; language is detected from the profile text. "
            "No account name, handle or identifier is included. Aggregates only.",
        ],
        "limits": [
            "Accounts with 10,000+ followers only: smaller accounts and people who joined during the election are not covered.",
            "One reading a day: day boundaries are blurred, which lowers the peak day and raises its neighbours.",
            "The post counter is net of deletions and counts posts and replies, not reposts or likes.",
            "The look a week later covers two days (10 and 11 November 2026).",
            "The X file describes much larger accounts and a counter that includes reposts; it is context, not a comparison.",
        ],
    },
    {
        "slug": "streamer-awards-2026-winners-watch-time",
        "title": "Streamer Awards 2026 winners against Kick and Twitch watch time and follower growth",
        "kaggle_title": "Streamer Awards 2026 Winners and Watch Time",
        "subtitle": "Did the most-watched nominee win? 28 categories, 110 nominees, Kick and Twitch",
        "summary": (
            "For the 28 categories of the 2026 Streamer Awards that put single streamers against each other (110 nominees), "
            "the Kick and Twitch watch time of every nominee while fan voting was open (16 to 31 October 2026), the rank of "
            "each category's winner, and how often the top-ranked nominee won under five ranking measures. The most-watched "
            "nominee won 6 of 28 categories, against 6.3 expected from a random draw; ranking by followers or "
            "average viewers picked 11. Also: median Twitch follower growth of award winners and other nominees "
            "in the four days before and after the ceremony of 12 November 2026."
        ),
        "measured": "Kick and Twitch live samples every 15 minutes, 1 September to 16 November 2026 (UTC), read 17 November 2026",
        "temporal_coverage": "2026-09-01/2026-11-16",
        "method_urls": [
            ("Streamer Awards 2026: Most-Watched Nominee Won 6 of 28", SITE + "/learn/did-the-most-watched-nominee-win-streamer-awards-2026-measured"),
        ],
        "keywords": ["streamer awards", "twitch", "kick", "live streaming", "awards", "watch time", "followers"],
        "files": [
            {
                "name": "category_results.csv",
                "description": "One row per category: the winner's rank by Kick and Twitch hours watched during the vote, and the hours of the winner and of the most-watched nominee. Streamer names are not included.",
                "columns": [
                    ("category", "string", "Award category"),
                    ("nominees", "integer", "Nominees in the category"),
                    ("winner_rank_by_hours_watched", "integer", "Winner's rank by hours watched, 1 = most watched (competition ranking)"),
                    ("winner_hours_watched", "integer", "Winner's hours watched on Twitch and verified Kick channels, 16 to 31 October 2026"),
                    ("most_watched_nominee_hours_watched", "integer", "Hours watched of the category's most-watched nominee, same window"),
                    ("most_watched_nominee_won", "string", "yes if the most-watched nominee won the category"),
                ],
            },
            {
                "name": "ranking_measures.csv",
                "description": "How often the top-ranked and the lowest-ranked nominee won, by ranking measure, and the winners' average percentile (50 = what a random draw gives).",
                "columns": [
                    ("ranking_measure", "string", "Measure used to rank the nominees of each category"),
                    ("categories_won_by_top_ranked", "integer", "Categories won by the nominee ranked first on the measure"),
                    ("categories", "integer", "Categories"),
                    ("categories_won_by_lowest_ranked", "integer", "Categories won by a nominee strictly last on the measure"),
                    ("winner_average_percentile", "number", "Average percentile of the winner within its category (ties count half)"),
                ],
            },
            {
                "name": "follower_growth.csv",
                "description": "Median Twitch follower growth over three four-day stretches around the ceremony (12 November 2026), award winners against nominees who won nothing.",
                "columns": [
                    ("group", "string", "Won an award (any award at the 2026 show) or nominated and won nothing"),
                    ("twitch_channels", "integer", "Twitch channels with a follower count on 4, 8, 12 and 16 November 2026"),
                    ("median_growth_nov_4_to_8_pct", "number", "Median follower growth, 4 to 8 November, percent"),
                    ("median_growth_nov_8_to_12_pct", "number", "Median follower growth, 8 to 12 November, percent"),
                    ("median_growth_nov_12_to_16_pct", "number", "Median follower growth, 12 to 16 November, percent"),
                    ("channels_faster_after_ceremony", "integer", "Channels that grew faster from 12 to 16 November than from 8 to 12 November"),
                ],
            },
        ],
        "method": [
            "Winners and nominees: the Wikipedia page of the 2026 Streamer Awards (read 17 November 2026). Kept: the "
            "28 categories in which each nominee is a single streamer and more than one was nominated.",
            "Channels: each nominee matched to a Twitch channel by login or display name (100 nominees, "
            "3 through a close variant) and to a Kick channel only on an exact name match with a verified "
            "channel (17); 8 nominees had neither.",
            "Watch time: the PlayerSells samplers read Kick's whole live directory and the 30 most-watched live streams of "
            "every Twitch category every 15 minutes; hours watched = viewers at each reading x 0.25 hours, summed over "
            "16 to 31 October 2026 (UTC), the fan voting window.",
            "Chance: if each nominee in a category were equally likely to win, the top-ranked nominee would win "
            "6.3 of 28 categories on average (exact Poisson binomial).",
            "Followers: daily Twitch follower counts recorded by the PlayerSells directory; a missing day takes the "
            "previous day's count. Aggregates only; no streamer is named in the files.",
        ],
        "limits": [
            "YouTube and TikTok are not measured: winners who stream mainly there look smaller than they are.",
            "On Twitch a stream is counted only while it is among the 30 most-watched of its category; small channels are a lower bound.",
            "Votes are not public, and fans voted with a 30% panel weight: the data shows how far apart votes and watch time are, not whether the vote was fair.",
            "The follower comparison covers four days and Twitch only and cannot separate the award from the attention of the broadcast.",
        ],
    },
    {
        "slug": "iraq-telegram-block-2026-channel-views",
        "title": "Iraq's Telegram block of November 2026: views per post and subscribers of Iraqi channels",
        "kaggle_title": "Iraq Telegram Block 2026 Channel Views",
        "subtitle": "Views per post on 169 Iraqi channels before and after the 16 November 2026 block order",
        "summary": (
            "Iraq's Communications and Media Commission ordered Telegram blocked on 16 November 2026. For 169 "
            "Arabic-language public channels that name Iraq, and for comparison groups of other Arabic-language channels, "
            "this dataset gives the change in views per post between the ten days before and the ten days after the "
            "order, a daily index, combined subscriber counts, splits by posting frequency and subject, and a "
            "post-by-post check by publication day. The median Iraqi channel lost 21.0% of its views per post "
            "while the comparison channels moved +0.9%; subscriber counts did not fall."
        ),
        "measured": "Daily readings of public channel previews, 12 October to 27 November 2026 (UTC); post-by-post reading on 27 November 2026",
        "temporal_coverage": "2026-10-12/2026-11-27",
        "method_urls": [
            ("Iraq's Telegram Block Cut Iraqi Channel Views by 21%", SITE + "/learn/how-much-did-iraqs-telegram-block-cut-channel-views-measured"),
        ],
        "keywords": ["telegram", "iraq", "internet censorship", "platform block", "channel views", "messaging apps", "middle east"],
        "files": [
            {
                "name": "group_comparison.csv",
                "description": "Change in views per post, 17 to 26 November against 6 to 15 November 2026, for Iraqi channels and the comparison groups, with the same test run ten days earlier.",
                "columns": [
                    ("group", "string", "Iraqi channels, Arabic channels naming another country, Arabic channels naming no country, or both comparison groups together"),
                    ("channels", "integer", "Channels with at least 3 daily readings in both windows"),
                    ("median_change_views_per_post_pct", "number", "Median across channels of the change in views per post, percent"),
                    ("middle_half_low_pct", "number", "First quartile of that change, percent"),
                    ("middle_half_high_pct", "number", "Third quartile of that change, percent"),
                    ("share_lost_more_than_20_pct", "number", "Share of channels whose views per post fell by more than 20%, percent"),
                    ("share_lost_more_than_50_pct", "number", "Share of channels whose views per post fell by more than 50%, percent"),
                    ("same_test_ten_days_earlier_pct", "number", "Median change of 6 to 15 November against 27 October to 5 November, percent"),
                ],
            },
            {
                "name": "daily_index.csv",
                "description": "Daily median of views per post as a percentage of each channel's own 6 to 15 November median (100 = no change), 13 to 26 November 2026.",
                "columns": [
                    ("day_utc", "date", "Day (UTC)"),
                    ("weekday", "string", "Day of the week"),
                    ("iraqi_channels_index", "number", "Index for Iraqi channels"),
                    ("another_country_named_index", "number", "Index for Arabic channels naming another Arab country"),
                    ("no_country_named_index", "number", "Index for Arabic channels naming no country"),
                ],
            },
            {
                "name": "subscribers.csv",
                "description": "Combined subscriber counts on 5, 15 and 26 November 2026 for channels with a count on all three dates.",
                "columns": [
                    ("group", "string", "Channel group"),
                    ("channels", "integer", "Channels with a subscriber count on all three dates"),
                    ("subscribers_nov_5", "integer", "Combined subscribers on 5 November 2026"),
                    ("subscribers_nov_15", "integer", "Combined subscribers on 15 November 2026"),
                    ("subscribers_nov_26", "integer", "Combined subscribers on 26 November 2026"),
                    ("change_nov_5_to_15_pct", "number", "Change from 5 to 15 November, percent"),
                    ("change_nov_15_to_26_pct", "number", "Change from 15 to 26 November, percent"),
                ],
            },
            {
                "name": "by_posting_frequency.csv",
                "description": "Median change in views per post by how often a channel posts, Iraqi channels against the comparison groups.",
                "columns": [
                    ("posts_per_day", "string", "Posting frequency band (rate over the posts on the preview page at the latest reading)"),
                    ("iraqi_channels", "integer", "Iraqi channels in the band"),
                    ("iraqi_median_change_pct", "number", "Median change in views per post, Iraqi channels, percent"),
                    ("comparison_channels", "integer", "Comparison channels in the band"),
                    ("comparison_median_change_pct", "number", "Median change in views per post, comparison channels, percent"),
                ],
            },
            {
                "name": "iraqi_channels_by_subject.csv",
                "description": "Median change in views per post of Iraqi channels by subject (keywords in title, description and username).",
                "columns": [
                    ("subject", "string", "News, Education or Everything else"),
                    ("channels", "integer", "Iraqi channels with the subject"),
                    ("median_change_views_per_post_pct", "number", "Median change in views per post, percent"),
                    ("share_lost_more_than_20_pct", "number", "Share of channels whose views per post fell by more than 20%, percent"),
                ],
            },
            {
                "name": "posts_by_publication_day.csv",
                "description": "Post-by-post check: median across channels of the views on posts published each day, as a percentage of the channel's median for posts published 6 to 15 November (read on 27 November 2026).",
                "columns": [
                    ("published_day_utc", "date", "Day the posts were published (UTC)"),
                    ("weekday", "string", "Day of the week"),
                    ("iraqi_channels_index", "number", "Index for Iraqi channels"),
                    ("another_country_named_index", "number", "Index for Arabic channels naming another Arab country"),
                ],
            },
        ],
        "method": [
            "Panel: every public channel the PlayerSells Telegram directory labels as Arabic-language and read on at least "
            "15 days between 1 and 26 November 2026 (2,164 channels, 2,146 after removing 18 flagged as adult).",
            "Views per post: the average public view counter of the posts shown on a channel's public preview page "
            "(about the latest 20 posts), taken at the last reading of each day.",
            "Groups: the directory has no country field for Telegram. A channel counts as Iraqi when its title, "
            "description or username contains Iraq, the Iraqi flag or the name of an Iraqi city or governorate, in Arabic "
            "or English, and no other Arab country (169 channels). 214 channels name another Arab country and "
            "1,760 name none.",
            "Comparison: each channel's median daily reading in the ten days after the order (17 to 26 November) divided "
            "by its median in the ten days before (6 to 15 November); channels need at least 3 readings in each "
            "window and a starting level of at least 50 views.",
            "Post-by-post check: on 27 November 2026 the previews of 383 channels (Iraqi and another-country groups) "
            "were read post by post back to 4 November, 70,375 posts with a view counter. Aggregates only; "
            "no channel is named in the files.",
        ],
        "limits": [
            "Country comes from keywords, not from where a channel's readers are; Iraqi channels that never name the country sit in the comparison groups.",
            "A public view counter does not show the viewer's location, so views through a VPN, from the Kurdistan Region and from abroad cannot be separated.",
            "Views per post is an average over the posts on the preview page and lags for channels that post rarely.",
            "The directory read fewer channels per day after 16 November, evenly across groups; the comparison covers the first ten days only.",
            "Jordan blocked Telegram on the same day but the panel has no channels that can be identified as Jordanian.",
        ],
    },
    {
        "slug": "gta-vi-launch-kick-twitch-2026",
        "title": "GTA VI launch on Kick and Twitch, November 2026: daily watch time of GTA VI and GTA V",
        "kaggle_title": "GTA VI Launch Kick and Twitch 2026",
        "subtitle": "Share of Kick watch time taken by GTA VI each day from 17 to 30 November 2026, and what happened to GTA V",
        "summary": (
            "GTA VI launched on 18 to 19 November 2026. This dataset follows the next 13 days on Kick, where the "
            "sampler records every live channel, and on Twitch's top streams. It has the daily watch time of Kick and of "
            "GTA VI and GTA V on Kick, the number of channels mainly streaming GTA VI, weekly averages against the four "
            "weeks before the launch, how many of 8,002 Kick channels that mainly streamed GTA V switched to GTA VI "
            "(against the same test a month earlier), and the same weekly view of Twitch's top 30 streams per "
            "category. GTA VI took 66.4% of Kick watch time on 19 November and 13.2% on 30 November."
        ),
        "measured": "Daily watch time per channel from 15-minute samples of Kick and Twitch, 16 September to 30 November 2026 (UTC); daily table 17 to 30 November 2026",
        "temporal_coverage": "2026-09-16/2026-11-30",
        "method_urls": [
            ("GTA VI Fell From 66% to 13% of Kick Watch Time in 11 Days", SITE + "/learn/how-long-did-the-gta-vi-streaming-boom-last-kick-twitch-measured"),
        ],
        "keywords": ["GTA VI", "GTA 6", "Kick", "Twitch", "livestreaming", "watch time", "GTA V"],
        "files": [
            {
                "name": "kick_daily.csv",
                "description": "Kick watch time by day, 17 to 30 November 2026: all channels, GTA VI, GTA V, and the number of channels whose main category was GTA VI.",
                "columns": [
                    ("day_utc", "date", "Day (UTC)"),
                    ("kick_watch_time_million_hours", "number", "Watch time of all Kick channels, million hours"),
                    ("gta_vi_million_hours", "number", "Watch time counted under GTA VI, million hours"),
                    ("gta_vi_share_pct", "number", "GTA VI as a share of all Kick watch time, percent"),
                    ("channels_mainly_streaming_gta_vi", "integer", "Kick channels whose main category that day was GTA VI"),
                    ("gta_v_million_hours", "number", "Watch time counted under GTA V, million hours"),
                ],
            },
            {
                "name": "kick_periods.csv",
                "description": "Daily averages on Kick for the four weeks before the launch, launch week and week two, with changes against the four weeks before.",
                "columns": [
                    ("period", "string", "before (21 October to 17 November), launch_week (18 to 24 November) or week_two (25 to 30 November)"),
                    ("start_day_utc", "date", "First day of the period (UTC)"),
                    ("end_day_utc", "date", "Last day of the period (UTC)"),
                    ("days", "integer", "Days in the period"),
                    ("kick_million_hours_per_day", "number", "Watch time of all Kick channels, million hours a day"),
                    ("kick_change_vs_before_pct", "number", "Change against the four weeks before, percent (empty for the baseline)"),
                    ("gta_vi_million_hours_per_day", "number", "GTA VI watch time, million hours a day"),
                    ("gta_v_million_hours_per_day", "number", "GTA V watch time, million hours a day"),
                    ("gta_v_change_vs_before_pct", "number", "Change in GTA V against the four weeks before, percent (empty for the baseline)"),
                    ("everything_else_million_hours_per_day", "number", "Watch time of every other category, million hours a day"),
                    ("everything_else_change_vs_before_pct", "number", "Change in every other category against the four weeks before, percent (empty for the baseline)"),
                    ("gta_vi_share_pct", "number", "GTA VI as a share of Kick watch time in the period, percent"),
                ],
            },
            {
                "name": "kick_gta5_regulars.csv",
                "description": "What the Kick channels that mainly streamed GTA V did in the two weeks after the launch, against the same test run one month earlier.",
                "columns": [
                    ("comparison", "string", "launch (selected on the 28 days before the launch) or one_month_earlier (selected on 16 September to 13 October)"),
                    ("week", "integer", "1 or 2"),
                    ("start_day_utc", "date", "First day of the week (UTC)"),
                    ("end_day_utc", "date", "Last day of the week (UTC)"),
                    ("still_streamed_pct", "number", "Share of the channels that were live at all, percent"),
                    ("streamed_gta_v_any_day_pct", "number", "Share with GTA V as main category on at least one day, percent"),
                    ("streamed_gta_vi_any_day_pct", "number", "Share with GTA VI as main category on at least one day, percent"),
                    ("gta_v_watch_time_change_pct", "number", "Change in the group's GTA V watch time against its own 28 days, percent"),
                    ("gta_v_streaming_days_change_pct", "number", "Change in the group's GTA V streaming days, percent"),
                    ("all_watch_time_change_pct", "number", "Change in the group's total watch time, percent"),
                ],
            },
            {
                "name": "twitch_top_streams_periods.csv",
                "description": "Daily averages of GTA VI and GTA V watch time on Twitch streams that were among the 30 most watched of their category when sampled.",
                "columns": [
                    ("period", "string", "before (21 October to 17 November), launch_week (18 to 24 November) or week_two (25 to 30 November)"),
                    ("start_day_utc", "date", "First day of the period (UTC)"),
                    ("end_day_utc", "date", "Last day of the period (UTC)"),
                    ("days", "integer", "Days in the period"),
                    ("gta_vi_million_hours_per_day", "number", "GTA VI watch time, million hours a day"),
                    ("gta_v_million_hours_per_day", "number", "GTA V watch time, million hours a day"),
                    ("gta_v_change_vs_before_pct", "number", "Change in GTA V against the four weeks before, percent (empty for the baseline)"),
                ],
            },
        ],
        "method": [
            "Samplers: the Kick sampler reads Kick's full live directory every 15 minutes and stores each channel's viewer "
            "count and category. The Twitch sampler reads the 30 most watched live streams of each category every 15 "
            "minutes, because Twitch's directory stops paging deeper.",
            "Watch time: each reading counts as a quarter hour of watch time per viewer. A daily roll-up adds the readings "
            "per channel and day (UTC) and records the category the channel streamed most. Every channel-day is counted "
            "under its main category, so a channel that opened in GTA V and then switched to GTA VI counts as GTA VI if it "
            "spent most of the day there.",
            "Periods: the four weeks before the launch (21 October to 17 November, 28 days), launch week (18 to 24 "
            "November) and week two (25 to 30 November). The daily table runs from 17 to 30 November.",
            "GTA V regulars: Kick channels whose main category was GTA V on at least 7 of the 28 days before the period "
            "(8,002 channels before the launch, 7,893 channels selected on 16 September to 13 October for the test a month "
            "earlier). Changes are daily averages against those 28 days.",
            "Check: the raw 15-minute readings are kept for about eight days, so for 24 to 30 November the roll-up was "
            "compared with them. Total watch time matches exactly on both platforms. Counting by main category gives GTA VI "
            "6.3% more watch time on Kick and 4.7% more on Twitch than counting every reading under its own category.",
            "Aggregates only; the files hold totals, shares and changes and no channel is named.",
        ],
        "limits": [
            "Watch time is counted under the category a channel streamed most on a given day, not minute by minute. The check is close for GTA VI and for Twitch, and looser for GTA V on Kick, where the gap is 24.2%.",
            "Twitch figures cover only streams in the top 30 of their category at each reading, so they show trends and not platform totals.",
            "Category labels are set by streamers. Some GTA VI streams stayed in the GTA V category all day and are counted as GTA V.",
            "Viewer counts are the numbers the platforms show. They are not adjusted for bots or for people watching on more than one platform at once. YouTube is not measured.",
            "The four weeks before the launch include one unusually large day on Kick, 15 November, and week two includes the US Thanksgiving holiday on 26 November.",
            "Thirteen days is early. GTA VI's share may settle above or below where it was on 30 November.",
        ],
    },
    {
        "slug": "game-awards-2026-nominees-kick-twitch",
        "title": "Game Awards 2026 nominees on Kick and Twitch: watch time of the six Game of the Year and five indie nominees",
        "kaggle_title": "Game Awards 2026 Nominees Kick and Twitch",
        "subtitle": "How much Kick and Twitch viewers watched each Game of the Year 2026 nominee, 1 December to 7 December and over 14 weeks from 1 September 2026",
        "summary": (
            "The Game Awards 2026 take place on 10 December 2026. This dataset has the watch time of the six Game of the "
            "Year nominees on Kick, where the sampler records every live channel, and on Twitch's top streams: reading "
            "by reading for 1 to 7 December, and by each channel's main category of the day for the 14 weeks from 1 "
            "September to 7 December. It also has Twitch's biggest day per nominee, the number of Kick channels that "
            "made each nominee their main game, and the Kick and Twitch watch time of the five Best Independent Game "
            "nominees. GTA VI drew 98.3% of the six nominees' Kick watch time and 90.6% of their Twitch top-stream "
            "watch time in the week of 1 to 7 December."
        ),
        "measured": "Watch time from 15-minute samples of Kick and Twitch, 1 September to 7 December 2026 (UTC); week table 1 to 7 December 2026",
        "temporal_coverage": "2026-09-01/2026-12-07",
        "method_urls": [
            ("GTA VI Drew 98% of Kick's GOTY Nominee Watch Time", SITE + "/learn/which-game-awards-2026-nominees-do-streamers-watch-kick-twitch-measured"),
        ],
        "keywords": ["The Game Awards 2026", "Game of the Year", "GTA VI", "Kick", "Twitch", "livestreaming", "watch time"],
        "files": [
            {
                "name": "nominees_week_dec1_7.csv",
                "description": "Kick and Twitch watch time of the six Game of the Year 2026 nominees, 1 to 7 December 2026, counted reading by reading, with ranks and each nominee's share of the six.",
                "columns": [
                    ("nominee", "string", "Game of the Year 2026 nominee"),
                    ("kick_watch_hours", "integer", "Watch time on Kick, hours, 1 to 7 December 2026 (every live channel)"),
                    ("kick_rank", "integer", "Rank among the six on Kick"),
                    ("kick_share_of_six_pct", "number", "Share of the six nominees' Kick watch time, percent (computed from the hours)"),
                    ("twitch_top_streams_hours", "integer", "Watch time on Twitch's top streams, hours, 1 to 7 December 2026"),
                    ("twitch_rank", "integer", "Rank among the six on Twitch's top streams"),
                    ("twitch_share_of_six_pct", "number", "Share of the six nominees' Twitch top-stream watch time, percent (computed from the hours)"),
                ],
            },
            {
                "name": "nominees_14_weeks.csv",
                "description": "Twitch top-stream watch time of the six Game of the Year 2026 nominees over the 14 weeks from 1 September to 7 December 2026, the biggest Twitch day of each, and how many Kick channels made each their main game on at least one day.",
                "columns": [
                    ("nominee", "string", "Game of the Year 2026 nominee"),
                    ("twitch_top_streams_million_hours", "number", "Watch time on Twitch's top streams, million hours, 1 September to 7 December 2026"),
                    ("twitch_share_of_six_pct", "number", "Share of the six nominees' Twitch top-stream watch time, percent"),
                    ("twitch_biggest_day_utc", "date", "Day (UTC) with the most Twitch top-stream watch time for the nominee"),
                    ("twitch_biggest_day_hours", "integer", "Twitch top-stream watch time on that day, hours"),
                    ("kick_channels_main_game_on_any_day", "integer", "Kick channels whose main category was the nominee on at least one day, 1 September to 7 December 2026"),
                ],
            },
            {
                "name": "best_independent_game_nominees.csv",
                "description": "Kick and Twitch watch time of the five Best Independent Game 2026 nominees, 1 September to 7 December 2026, by each channel's main category of the day.",
                "columns": [
                    ("nominee", "string", "Best Independent Game 2026 nominee"),
                    ("kick_hours", "integer", "Watch time on Kick, hours"),
                    ("kick_channels", "integer", "Kick channels that made the nominee their main category on at least one day"),
                    ("twitch_top_streams_hours", "integer", "Watch time on Twitch's top streams, hours (empty if the game never appeared in the Twitch sample)"),
                ],
            },
        ],
        "method": [
            "Samplers: the Kick sampler reads Kick's full live directory every 15 minutes and stores each channel's viewer "
            "count and category. The Twitch sampler reads the 30 most watched live streams of each category it tracks every "
            "15 minutes, because Twitch's directory stops paging deeper. Each reading counts as 15 minutes of watch time "
            "per viewer.",
            "Week table (nominees_week_dec1_7.csv): the raw readings are kept for about eight days, so 1 to 7 December is "
            "counted reading by reading, every reading under its own category. The two share columns are computed from the "
            "hours of the six nominees.",
            "14-week tables (nominees_14_weeks.csv, best_independent_game_nominees.csv): the readings are rolled up into one "
            "record per channel and UTC day, which keeps the category the channel streamed most that day, so every "
            "channel-day is counted under its main category. The window is 1 September to 7 December 2026 (98 days).",
            "Check: for 1 to 7 December, total watch time is identical by both methods (152.20 million hours on Kick, "
            "213.08 million on Twitch's top streams). For GTA VI, The Legend of Zelda: Ocarina of Time and 007 First Light "
            "on Kick, and for every nominee on Twitch, the daily record was within 0.99 to 1.33 times the reading-by-reading "
            "count. For Resident Evil Requiem, Control Resonant and Phantom Blade Zero on Kick it undercounted (0.06, 0.25 "
            "and 0.41 times).",
            "Nominee categories are matched by name. Aggregates only; the files hold hours, shares and channel counts and "
            "no channel is named.",
        ],
        "limits": [
            "Kick 14-week hours use each channel's main category of the day. For Resident Evil Requiem, Control Resonant and Phantom Blade Zero they are lower bounds, because many Kick streamers played them for part of a day and spent the rest in another category. This applies to the Kick figures of those games in the 14-week tables; the 1 to 7 December table is counted reading by reading.",
            "Twitch figures cover only the 30 most watched streams of each category at each reading, so they are lower than Twitch's platform totals for big games like GTA VI. Categories the sampler does not track do not appear at all: the empty Twitch cells for three Best Independent Game nominees mean the game never appeared in the sample, not that nobody streamed it.",
            "The window starts on 1 September 2026. Nominees released earlier in the year, such as Resident Evil Requiem and 007 First Light, had their launch weeks outside it, so the 14-week figures measure what streamers played in the run-up to the show, not over each game's whole life.",
            "Category labels are set by streamers. On Twitch the Ocarina of Time remake shares a category with the 1998 original; Kick has a separate category for the remake, and only that one is counted. Some GTA VI streams sit in other categories.",
            "Viewer counts are the numbers the platforms show. They are not adjusted for bots or for people watching on more than one platform at once. YouTube is not measured.",
            "Watch time is not quality and is not a prediction of who wins. One big channel can move a nominee's Kick total.",
        ],
    },
    {
        "slug": "vevo-share-of-artist-youtube-channels-2026-12",
        "title": "Vevo share of artist YouTube channels: how much of 126 artists' channel views sit on Vevo-hosted videos (December 2026)",
        "kaggle_title": "Vevo Share of Artist YouTube Channels 2026",
        "subtitle": "How much of 126 artists' YouTube channel views are on Vevo-hosted videos, by channel size and year",
        "summary": (
            "Vevo announced its closure on 8 December 2026. This dataset has how much of the lifetime views of 126 "
            "artists' official YouTube channels is on videos hosted by the artist's Vevo channel, by the size of the "
            "artist channel, and how the share of videos added to those channels that were hosted on a Vevo channel "
            "changed by year of publication. Across the 126 artists, Vevo-hosted videos hold 68.0% of the artist "
            "channels' views and the artists' own uploads 8.4%. The Vevo share of videos added fell from 59.8% in 2019 "
            "to 9.6% in 2026. Counters and upload lists were read from YouTube's public API on 11 December 2026."
        ),
        "measured": "Public YouTube view counters and upload lists read on 11 December 2026; videos published 1 January 2014 to 11 December 2026",
        "temporal_coverage": "2014-01-01/2026-12-11",
        "method_urls": [
            ("Vevo Hosts 68% of Views on Artists' YouTube Channels", SITE + "/learn/how-much-of-an-artists-youtube-channel-is-vevo-126-artists-measured"),
        ],
        "keywords": ["Vevo", "YouTube", "music videos", "official artist channel", "view counts", "music industry"],
        "files": [
            {
                "name": "vevo_share_by_artist_channel_size.csv",
                "description": "Where the lifetime views of 126 artists' YouTube channels sit, in four groups by the size of the artist channel: on Vevo-hosted videos, on the artist's own uploads, or not in the upload list.",
                "columns": [
                    ("artist_channel_size", "string", "Group by the artist channel's lifetime view counter: 5 billion views or more, 1 to 5 billion, 100 million to 1 billion, under 100 million"),
                    ("artists", "integer", "Artist channels in the group"),
                    ("channel_views_billion", "number", "Combined lifetime views of the group's artist channels, billions"),
                    ("vevo_hosted_pct", "number", "Share of those views that is on videos hosted by the artists' Vevo channels (Vevo channel counter divided by artist channel counter), percent"),
                    ("own_uploads_pct", "number", "Share on videos the artist channels host themselves (summed views of their own uploads), percent"),
                    ("not_in_upload_list_pct", "number", "Remainder: views that are in neither upload list, percent (not measured directly)"),
                    ("median_artist_vevo_share_pct", "number", "Vevo-hosted share of the median artist in the group, percent"),
                ],
            },
            {
                "name": "vevo_share_of_uploads_by_year.csv",
                "description": "Videos in the upload lists of the 126 artist channels by year of publication and by the channel that hosts them, for 2014, 2017 and 2019 to 2026.",
                "columns": [
                    ("year_published", "integer", "Year the video was published (2026 covers 1 January to 11 December)"),
                    ("videos_added", "integer", "Videos published that year that are still public in the upload lists of the artist channels"),
                    ("hosted_on_vevo_channel", "integer", "Of those, videos hosted on the artist's Vevo channel"),
                    ("uploaded_by_artist_channel", "integer", "Of those, videos uploaded by the artist channel itself"),
                    ("vevo_share_pct", "number", "Vevo-hosted videos as a share of videos added, percent"),
                    ("artists_with_vevo_hosted_upload", "integer", "Artists with at least one Vevo-hosted video published that year"),
                ],
            },
        ],
        "method": [
            "Sample: every channel in the PlayerSells YouTube directory whose name ends in VEVO, 195 channels. For each "
            "one, the public counters and the upload list were read through the YouTube Data API on 11 December 2026.",
            "Pairs: a Vevo channel counts as attached to an artist channel when the artist channel's upload list contains "
            "the Vevo channel's videos. This attached 128 Vevo channels to an artist channel. 2 artist channels with "
            "upload lists too long to read in full were left out, which leaves 126 artist and Vevo channel pairs.",
            "Shares (vevo_share_by_artist_channel_size.csv): the Vevo-hosted share is the Vevo channel's lifetime view "
            "counter divided by the artist channel's lifetime view counter. The own-uploads share is the summed views of "
            "the videos the artist channel hosts itself, divided by the artist channel's counter. The remainder is the "
            "views of videos that are not in the upload list. The artists are grouped by the artist channel's lifetime "
            "views, and the shares are of each group's combined views. The last column is the median of the individual "
            "artists' Vevo-hosted shares.",
            "Videos by year (vevo_share_of_uploads_by_year.csv): the videos in the upload lists of these 126 artist "
            "channels, by year of publication and by the channel that hosts them. The table has 10 selected years, not "
            "every year. A few videos in the lists are hosted by neither channel, so the two counts can add to slightly "
            "less than videos_added.",
            "Check: on 14 pairs, a Vevo channel's counter equalled the sum of its own videos (ratio 0.9997 to 1.0000), "
            "while an artist channel's counter was larger than every video in its upload list combined (median ratio "
            "1.31, range 1.05 to 4.68). Aggregates only; the files hold counts and shares and no channel is named.",
        ],
        "limits": [
            "This is a sample, not a census of Vevo. The directory holds 195 channels with a VEVO name, and Vevo's network is larger. The 126 artists are those whose Vevo channel is in the directory and could be matched, so they are not a random sample of Vevo's artists.",
            "The VEVO name is a convention and not a verified badge, so a few small channels that use it without belonging to Vevo's network may be included.",
            "All figures are public counters. YouTube updates the counters of some artist channels in batches, sometimes weeks apart, so lifetime shares can be off by a fraction of a point.",
            "The share of views that is not in the upload lists was not measured directly. It is consistent with audio tracks from topic channels, but that was not confirmed.",
            "Upload counts by year reflect videos that are still public today. Videos that were removed or made private are not counted.",
        ],
    },
    {
        "slug": "kick-slots-viewer-counts-2026-09-to-12",
        "title": "Kick slots viewer counts, September to December 2026: watch time, hours streamed and the four days the counts fell",
        "kaggle_title": "Kick Slots Viewer Counts 2026",
        "subtitle": "Slots watch time, hours streamed and channels by viewer band on Kick, 2 September to 10 December 2026",
        "summary": (
            "Slots took 12.4% of Kick watch time on September 2 to 21, 2026 and 4.8% on October 11 to December 10, "
            "a fall of 64.5% in slots watch time, while slots hours streamed fell 12.4%, in line with the 11.0% fall "
            "across the rest of Kick. This dataset has slots watch time, its share of Kick watch time, hours streamed "
            "and viewers per stream by period and by week, the four days (September 16, September 22, September 28 and "
            "October 11) on which hundreds of slots channels lost half or more of their displayed viewers, and how many "
            "channels a day sat in each average viewer band before and after. The viewer counts are the ones Kick "
            "displays, read from its public live directory every 15 minutes."
        ),
        "measured": "Kick's public live directory read every 15 minutes, one record per channel per UTC day, 2 September to 10 December 2026",
        "temporal_coverage": "2026-09-02/2026-12-10",
        "method_urls": [
            ("Kick Slots Watch Time Fell 64.5% While Streams Stayed Live", SITE + "/learn/kick-slots-viewer-counts-fell-in-four-steps-while-streams-stayed-live"),
        ],
        "keywords": ["Kick", "slots", "gambling streams", "viewer counts", "live streaming", "watch time", "Stake.us"],
        "files": [
            {
                "name": "slots_by_period.csv",
                "description": "Daily averages for Slots on Kick in five periods from 2 September to 10 December 2026: watch hours, share of all Kick watch time, hours streamed and viewers per stream, with the same viewers per stream figure for every other category.",
                "columns": [
                    ("period", "string", "Period label as published, for example September 2 to 9 (UTC days, both ends included)"),
                    ("period_from", "date", "First day of the period, ISO date (2026)"),
                    ("period_to", "date", "Last day of the period, ISO date (2026)"),
                    ("slots_watch_hours_per_day_million", "number", "Watch hours of Slots channel-days per day, millions (average viewers multiplied by time live)"),
                    ("share_of_kick_watch_time_pct", "number", "Slots watch hours as a share of all Kick watch hours, percent"),
                    ("slots_hours_streamed_per_day", "integer", "Hours that Slots channels were live per day, counted from the 15-minute readings"),
                    ("viewers_per_slots_stream", "integer", "Slots watch hours divided by Slots hours streamed, average viewers per hour live"),
                    ("viewers_per_stream_other_categories_per_hour", "integer", "The same figure for all other Kick categories combined"),
                ],
            },
            {
                "name": "slots_drop_days.csv",
                "description": "The four days on which the viewer counts of slots channels fell: how many channels were compared, what share lost half or more of their average viewers from the day before, and the median change.",
                "columns": [
                    ("day", "date", "The UTC day on which the counts fell, ISO date (2026)"),
                    ("channels_compared", "integer", "Kick channels that streamed Slots on both that day and the day before, with at least 100 average viewers on the day before"),
                    ("lost_half_or_more_pct", "number", "Share of those channels whose average viewers were half or less of the day before, percent. On a normal day the figure is 6.7% (median across 99 pairs of consecutive days)"),
                    ("median_change_pct", "number", "Median change in average viewers from the day before, percent; negative means lower"),
                ],
            },
            {
                "name": "channels_by_viewer_band.csv",
                "description": "Channels live on Kick per day by the average viewer count of that day, for Slots and for all other categories, before the drops (2 to 21 September) and after them (11 October to 10 December).",
                "columns": [
                    ("average_viewers_band", "string", "Band of the channel's average viewers that day: 1,000 or more, 100 to 999, 10 to 99, under 10"),
                    ("slots_channels_per_day_sep_2_to_21", "integer", "Slots channels a day in the band, 2 to 21 September 2026"),
                    ("slots_channels_per_day_oct_11_to_dec_10", "integer", "Slots channels a day in the band, 11 October to 10 December 2026"),
                    ("other_channels_per_day_sep_2_to_21", "integer", "Channels a day in the band in all other Kick categories combined, 2 to 21 September 2026"),
                    ("other_channels_per_day_oct_11_to_dec_10", "integer", "Channels a day in the band in all other Kick categories combined, 11 October to 10 December 2026"),
                ],
            },
            {
                "name": "slots_share_by_week.csv",
                "description": "Slots watch hours, its share of Kick watch time and viewers per stream for each of 14 weeks from 2 September to 7 December 2026.",
                "columns": [
                    ("week", "string", "Week label as published, for example September 2 to 7. Weeks run Tuesday to Monday (UTC); the first row has six days because September 1, a partial day, is left out"),
                    ("week_from", "date", "First day of the week, ISO date (2026)"),
                    ("week_to", "date", "Last day of the week, ISO date (2026)"),
                    ("slots_watch_hours_million", "number", "Watch hours of Slots channel-days in the week, millions"),
                    ("share_of_kick_watch_time_pct", "number", "Slots watch hours as a share of all Kick watch hours in the week, percent"),
                    ("viewers_per_slots_stream", "integer", "Slots watch hours divided by Slots hours streamed, average viewers per hour live"),
                    ("viewers_per_stream_other_categories_per_hour", "integer", "The same figure for all other Kick categories combined"),
                ],
            },
        ],
        "method": [
            "Source: PlayerSells runs a sampler that reads Kick's public live directory every 15 minutes: every live "
            "channel, its category and the viewer count Kick displays. From those readings it keeps one record per "
            "channel per UTC day with minutes live, average viewers, watch hours and the category the channel spent "
            "most of that day in. The daily records used here run from 2 September to 10 December 2026. 1 September, "
            "the first day of the record, is partial and left out.",
            "Slots: a channel-day counts as Slots when Slots was the channel's main category that day. Watch hours are "
            "average viewers multiplied by time live. Hours streamed are counted from the readings in which a channel "
            "was live. Viewers per stream is watch hours divided by hours streamed. Other categories are everything "
            "else on Kick.",
            "Periods: the comparison periods are 2 to 21 September, before the second drop, and 11 October to 10 "
            "December, after the last drop and before the Stake.us registration cut-off. The periods in "
            "slots_by_period.csv are chosen around the four days on which the counts fell.",
            "Drop days (slots_drop_days.csv): for each day, the channels that streamed Slots both that day and the day "
            "before, with at least 100 average viewers on the day before, and the share of them whose average "
            "viewers were half or less of the day before.",
            "Check: the daily records were compared with the raw 15-minute readings for 8 to 10 December. The records "
            "hold 88.7% of the Slots watch hours in the raw readings, because a channel that streams Slots for a "
            "minor part of its day is counted under its main category. Aggregates only; the files hold totals, "
            "shares and channel counts and no channel is named.",
        ],
        "limits": [
            "These are the viewer counts Kick displays. PlayerSells cannot tell a real viewer from an artificial one, so the cause of the drops is an inference from their shape and not an observation, and no channel is labelled.",
            "The records begin on 1 September 2026, so September cannot be compared with August. A monthly figure from Streams Charts suggests September was itself unusually high.",
            "The periods are chosen around the drops found, so the size of the fall depends on the starting point: 70.8% from the six peak days (10 to 15 September), 64.5% from 2 to 21 September and 59.3% from the first eight days of September.",
            "Main-category attribution undercounts Slots watch time by about a tenth (11.3% on 8 to 10 December). Hours streamed are built from 15-minute readings and are an approximation.",
            "Language is the channel's language setting and not the streamer's country.",
        ],
    },
    {
        "slug": "iraq-telegram-block-2026-one-month",
        "title": "Iraq's Telegram block, one month on: views per post and subscribers of Iraqi channels, 17 November to 17 December 2026",
        "kaggle_title": "Iraq Telegram Block One Month Later",
        "subtitle": "Views per post and subscribers of Iraqi Telegram channels in the three ten-day windows of the block's 30-day deadline, with the days up to 17 December, the day after the extension",
        "summary": (
            "A month after Iraq's Communications and Media Commission blocked Telegram on 16 November 2026, the median "
            "Iraqi channel in the PlayerSells panel showed 17.6% fewer views per post in days 21 to 30 (7 to 16 December) "
            "than in the ten days before the order, while 1,344 comparison channels moved -1.6%. That is a partial "
            "recovery from -23.7% in days 1 to 10. This dataset is the one-month follow-up to "
            "iraq-telegram-block-2026-channel-views. It has the median change in views per post in three ten-day "
            "windows, the weekly average of the daily index up to 17 December, the day after the commission said the block "
            "would stay in place indefinitely, combined subscriber counts on four dates, and the change by how often "
            "a channel posts. The median Iraqi channel lost 0.52% of its subscribers over the month."
        ),
        "measured": "Daily readings of public channel previews (last reading of each day, UTC), each channel compared with its own 6 to 15 November 2026 median, 17 November to 17 December 2026; subscriber counts on 15 November, 26 November, 6 December and 16 December 2026",
        "temporal_coverage": "2026-10-27/2026-12-17",
        "method_urls": [
            ("A Month Into Iraq's Telegram Block, Views Are Still Down 18%", SITE + "/learn/iraq-telegram-block-one-month-later-channel-views-measured"),
        ],
        "keywords": ["telegram", "iraq", "internet censorship", "platform block", "channel views", "messaging apps", "middle east"],
        "files": [
            {
                "name": "window_comparison.csv",
                "description": "Median change in views per post in three ten-day windows of the block, 17 November to 16 December 2026, against each channel's own median of 6 to 15 November, for Iraqi channels and the comparison groups.",
                "columns": [
                    ("group", "string", "Iraqi channels, Arabic channels naming another country, Arabic channels naming no country, or both comparison groups together"),
                    ("median_change_days_1_to_10_pct", "number", "Median across channels of the change in views per post, days 1 to 10 (17 to 26 November), percent"),
                    ("median_change_days_11_to_20_pct", "number", "The same for days 11 to 20 (27 November to 6 December), percent"),
                    ("median_change_days_21_to_30_pct", "number", "The same for days 21 to 30 (7 to 16 December), percent"),
                    ("share_lost_more_than_20_pct_days_21_to_30", "number", "Share of channels whose views per post were more than 20% below their 6 to 15 November level in days 21 to 30, percent"),
                    ("channels_days_21_to_30", "integer", "Channels with at least 3 daily readings in both the baseline and the days 21 to 30 window"),
                ],
            },
            {
                "name": "weekly_index.csv",
                "description": "Median across channels of views per post as a percentage of each channel's own 6 to 15 November 2026 median (100 = no change), averaged over the days of each week of the block, up to 17 December 2026.",
                "columns": [
                    ("week_of_the_block", "string", "Week label as published, for example Week 1: November 17 to November 23; the last two rows are the last two days before the deadline and the day of the extension announcement"),
                    ("week_from", "date", "First day of the period, ISO date (2026)"),
                    ("week_to", "date", "Last day of the period, ISO date (2026)"),
                    ("days", "integer", "Days in the period (UTC)"),
                    ("iraqi_channels_average_daily_index", "number", "Average over the days of the daily index of Iraqi channels"),
                    ("comparison_channels_average_daily_index", "number", "Average over the days of the daily index of the comparison channels"),
                ],
            },
            {
                "name": "subscribers.csv",
                "description": "Combined subscriber counts on 15 November, 26 November, 6 December and 16 December 2026 for channels with a count on every checkpoint.",
                "columns": [
                    ("group", "string", "Channel group"),
                    ("channels", "integer", "Channels with a subscriber count on every checkpoint (a missing day falls back up to three days)"),
                    ("subscribers_nov_15", "integer", "Combined subscribers on 15 November 2026"),
                    ("subscribers_nov_26", "integer", "Combined subscribers on 26 November 2026"),
                    ("subscribers_dec_6", "integer", "Combined subscribers on 6 December 2026"),
                    ("subscribers_dec_16", "integer", "Combined subscribers on 16 December 2026"),
                    ("total_change_nov_15_to_dec_16_pct", "number", "Change of the combined count from 15 November to 16 December, percent"),
                    ("median_channel_change_pct", "number", "Median across channels of each channel's own change from 15 November to 16 December, percent"),
                ],
            },
            {
                "name": "by_posting_frequency.csv",
                "description": "Median change in views per post by how often a channel posts: Iraqi channels in days 1 to 10 and days 21 to 30, and the comparison channels in days 21 to 30.",
                "columns": [
                    ("posts_per_day", "string", "Posting frequency band (rate over the posts on the preview page at the latest reading)"),
                    ("iraqi_median_change_days_1_to_10_pct", "number", "Median change in views per post, Iraqi channels, days 1 to 10, percent"),
                    ("iraqi_median_change_days_21_to_30_pct", "number", "Median change in views per post, Iraqi channels, days 21 to 30, percent"),
                    ("iraqi_channels", "integer", "Iraqi channels in the band"),
                    ("comparison_median_change_days_21_to_30_pct", "number", "Median change in views per post, comparison channels, days 21 to 30, percent"),
                    ("comparison_channels", "integer", "Comparison channels in the band"),
                ],
            },
        ],
        "method": [
            "Follow-up: this is the one-month follow-up to iraq-telegram-block-2026-channel-views (https://github.com/playersells/open-data/tree/master/datasets/iraq-telegram-block-2026-channel-views), with the same panel, "
            "the same country keywords and the same baseline (6 to 15 November 2026), extended to 17 December 2026. "
            "Iraq's Communications and Media Commission had given Telegram 30 days to comply with Iraqi rules and said "
            "when the deadline ran out on 16 December that the block would stay in place indefinitely.",
            "Panel: every public channel the PlayerSells Telegram directory engine labels as Arabic-language and read on at "
            "least 15 days between 1 and 26 November 2026 (2,163 channels, 2,145 after removing 18 flagged as adult). "
            "The engine fetches the public preview page of each channel about once a day, takes the view counter of every "
            "post shown (about the latest 20) and stores the average with the subscriber count. The last reading of each "
            "day is used: 124,030 daily rows from 12 October to 17 December 2026. 18 December was incomplete when the "
            "queries ran and is left out.",
            "Groups: the engine has no country field for Telegram. A channel counts as Iraqi when its title, description "
            "or username contains Iraq, the Iraqi flag or an Iraqi city or governorate, in Arabic or English, and no other "
            "Arab country (165 channels). 215 channels name another Arab country and 1,763 name none; 2 that name more "
            "than one were left out.",
            "Windows: three ten-day windows (17 to 26 November, 27 November to 6 December, 7 to 16 December), each "
            "compared with the channel's own median of 6 to 15 November; channels need at least 3 readings in both and a "
            "starting level of at least 50 views. The same test run on 6 to 15 November against 27 October to 5 November "
            "gave +2.4% for Iraqi channels and +1.1% for the comparison channels, so there was no gap before the order.",
            "Index: the median across channels of views per post as a percentage of each channel's own 6 to 15 November "
            "median (100 = no change), averaged over the days of each week. Days are UTC.",
            "Difference from the first report: the first ten days read -23.7% here and -21.0% in the first report because "
            "the engine's rows for 25 and 26 November were updated after the first extract was taken. The Iraqi group is 165 "
            "channels instead of 169 because 5 channels no longer name Iraq and 1 now does. The files here hold the "
            "more complete figure.",
            "Stricter versions of the panel agree: keeping only channels read on at least 8 of the 10 days in both the "
            "baseline and the last window gives -16.7% for Iraqi channels (114 channels) and -1.7% for the comparison "
            "(1,220); keeping only channels matched on the country name or flag gives -20.9% (88 channels). Aggregates only; "
            "the files hold group medians, shares, index values, subscriber totals and channel counts, and no channel is named.",
        ],
        "limits": [
            "Channels that name another Arab country drifted down over the month (-2.1%, -5.6%, -9.0%) while channels that name no country stayed flat. Against that group alone the Iraqi gap in days 21 to 30 is 8.5 points with an interval from 15.7 points below to 0.8 above, so it is not clear on that comparison by itself. What moved that group is not known.",
            "Country comes from keywords, not from where a channel's readers are; Iraqi channels that never name the country sit in the comparison groups, and channels that name Iraq can have readers abroad.",
            "A public view counter does not show the viewer's location or connection, so views through a VPN, from the Kurdistan Region and from abroad cannot be separated. IntelliNews reported that the Kurdistan Regional Government told providers in the Region to block Telegram on 22 November, at Baghdad's request.",
            "The engine does not read every channel every day: 120 of the 165 Iraqi channels (72.7%) and 1,392 of 1,978 comparison channels (70.4%) had a reading on 16 December. The gaps hit both groups alike.",
            "Channels that post less than once a day show little change because their preview pages still hold posts from before the block, so the average barely moves.",
            "This is a before and after comparison with comparison groups, not an experiment; other events in Iraq over a month can add to or offset the effect of the block.",
            "The panel covers public channels of some size, not private groups or one-to-one messaging. Jordan blocked Telegram on the same day as Iraq, but no channel in the panel can be identified as Jordanian.",
        ],
    },
    {'slug': 'gta-v-vs-gta-vi-kick-twitch-2026-12',
  'title': 'GTA V against GTA VI on Kick and Twitch, one month after the GTA VI launch, 21 October to 21 December 2026',
  'kaggle_title': 'GTA V vs GTA VI on Kick and Twitch',
  'subtitle': "Hours watched of the two games on Kick by period, language and streamer group, and on Twitch's top streams by day",
  'summary': 'One month after GTA VI came out, GTA V streams on Kick drew 2.99 million hours of watch time a day and GTA VI streams 1.37 million (17 to 21 December '
             "2026). GTA V has led on Kick every day since 2 December. Among Twitch's top streams GTA VI led until a Japanese GTA V streamer event opened on 13 December "
             "and was ahead again on 21 December. This dataset holds the two games' hours by period and share on Kick, daily hours on Twitch around the event, Kick "
             'hours by channel language, and what launch-week GTA VI streamers and GTA V regulars streamed a month later.',
  'measured': "15-minute readings of Kick's live directory and of up to 30 streams per Twitch category, stored as one record per channel per UTC day, 21 October to 21 "
              'December 2026',
  'temporal_coverage': '2026-10-21/2026-12-21',
  'method_urls': [("GTA V Has Twice GTA VI's Kick Audience a Month After Launch", SITE + "/learn/is-gta-v-more-watched-than-gta-vi-on-kick-and-twitch-one-month-later")],
  'keywords': ['gta v', 'gta vi', 'gta 6', 'kick', 'twitch', 'live streaming', 'watch time'],
  'files': [{'name': 'kick_periods.csv',
             'description': 'Average hours watched a day and share of all Kick watch time for GTA V and GTA VI in five periods.',
             'columns': [('period', 'string', 'Period label as published'),
                         ('date_from', 'date', 'First day, UTC'),
                         ('date_to', 'date', 'Last day, UTC'),
                         ('gta_v_million_hours_per_day', 'number', 'GTA V, million hours watched a day'),
                         ('gta_vi_million_hours_per_day', 'number', 'GTA VI, million hours watched a day'),
                         ('gta_v_share_of_kick_pct', 'number', 'GTA V share of all Kick hours watched, percent'),
                         ('gta_vi_share_of_kick_pct', 'number', 'GTA VI share of all Kick hours watched, percent')]},
            {'name': 'twitch_top_streams_daily.csv',
             'description': "Hours watched of the two games among Twitch's top streams (up to 30 per category at each reading) on eight days around the VCR STORY event.",
             'columns': [('date', 'date', 'Day, UTC'),
                         ('gta_v_million_hours', 'number', 'GTA V, million hours watched'),
                         ('gta_vi_million_hours', 'number', 'GTA VI, million hours watched'),
                         ('note', 'string', 'Event note as published, empty on other days')]},
            {'name': 'kick_languages.csv',
             'description': 'Thousands of hours watched a day on Kick by the language set on the channel, in two periods.',
             'columns': [('channel_language', 'string', 'Language set on the channel'),
                         ('gta_v_thousand_hours_per_day_dec_1_to_10', 'integer', 'GTA V, 1 to 10 December'),
                         ('gta_vi_thousand_hours_per_day_dec_1_to_10', 'integer', 'GTA VI, 1 to 10 December'),
                         ('gta_v_thousand_hours_per_day_dec_17_to_21', 'integer', 'GTA V, 17 to 21 December'),
                         ('gta_vi_thousand_hours_per_day_dec_17_to_21', 'integer', 'GTA VI, 17 to 21 December')]},
            {'name': 'kick_streamer_groups.csv',
             'description': 'What three groups of Kick channels streamed on 17 to 21 December 2026.',
             'columns': [('group', 'string', 'Channel group'),
                         ('channels', 'integer', 'Channels in the group'),
                         ('live_dec_17_to_21_pct', 'number', 'Share live at least once on 17 to 21 December, percent'),
                         ('had_gta_v_day_pct', 'number', 'Share with at least one day with GTA V as the main game, percent'),
                         ('had_gta_vi_day_pct', 'number', 'Share with at least one day with GTA VI as the main game, percent')]}],
  'method': ['Kick: every channel in the live directory is read every 15 minutes. One record per channel per UTC day holds average viewers, minutes live and the main '
             'category; hours watched are viewers multiplied by time live.',
             'Twitch: up to 30 streams per category are read at each pass, so totals describe the top streams of each game and not all of Twitch.',
             'Check against the raw readings of 17 to 21 December, counting categories directly: the GTA V to GTA VI ratio on Kick is 2.34 to 1, against 2.18 to 1 in '
             'the daily records used here.',
             'GTA V regulars are channels with GTA V as their main game on at least 7 of the 28 days from 21 October to 17 November. Launch week is 18 to 24 November in '
             'UTC days. Aggregates only; no channel is named.'],
  'limits': ['Readings were missed from 11 to 16 December. Both games were read in the same passes, so which one led is unaffected, but hour totals for those days are '
             'too low.',
             'Kick readings appear to have been more complete since 17 December: recorded time per live channel rose from 2.12 to 2.55 hours a day while the number of '
             'live channels hardly changed. Compare the two games within a period, or shares between periods, not hours across that date.',
             'Viewer counts are the numbers the platforms display; artificial viewers cannot be removed.',
             'Kick has one category for GTA V, so roleplay servers and ordinary play cannot be separated.',
             'The last window is five days long. Occasional streamers are easier to miss in it.']},
    {'slug': 'christmas-2026-streaming-kick-twitch',
  'title': 'Live streaming on Christmas 2026: watch time, live channels and audiences on Kick and Twitch, 17 to 28 December 2026',
  'kaggle_title': 'Streaming on Christmas 2026, Kick and Twitch',
  'subtitle': 'Watch time by day, audience change of channels that went live, live channels by language and the emptiest hours',
  'summary': "On 25 December 2026 watch time was 19.6% lower on Kick and 22.0% lower among Twitch's top streams than on the median day of the week before. Channels that "
             'went live kept their audience: the median change against their own week before was +1.4% on Kick and +5.9% on Twitch. The fall came mostly from regular '
             'streamers who did not go live. This dataset holds watch time by day, audience change by channel size, the share of regular channels that were live by '
             'language, and the hour at which Polish, German, French and Italian channels were most absent.',
  'measured': "15-minute readings of Kick's live directory and of up to 30 streams per Twitch category, stored as one record per channel per UTC day, 17 to 28 December "
              '2026, with four ordinary weeks from 15 October to 13 November 2026 for comparison',
  'temporal_coverage': '2026-12-17/2026-12-28',
  'method_urls': [('Streamers Who Went Live on Christmas Kept Their Viewers', SITE + "/learn/do-streamers-lose-viewers-on-christmas-day-kick-twitch-measured")],
  'keywords': ['christmas', 'holidays', 'kick', 'twitch', 'live streaming', 'watch time', 'streamers'],
  'files': [{'name': 'watch_time_by_day.csv',
             'description': 'Hours watched on 24 to 28 December 2026 and the change against the median day of 17 to 23 December.',
             'columns': [('date', 'date', 'Day, UTC'),
                         ('kick_million_hours', 'number', 'Kick, million hours watched'),
                         ('kick_change_vs_week_before_pct', 'number', 'Kick, change against the median day of 17 to 23 December, percent'),
                         ('twitch_top_streams_million_hours', 'number', 'Twitch top streams, million hours watched'),
                         ('twitch_change_vs_week_before_pct', 'number', 'Twitch top streams, change against the median day of 17 to 23 December, percent')]},
            {'name': 'audience_of_live_channels.csv',
             'description': "Regular channels that streamed on 25 December: average viewers against the channel's own median in the week before, by usual audience, with "
                            'the same figure for ordinary Fridays.',
             'columns': [('platform', 'string', 'Kick or Twitch'),
                         ('usual_audience', 'string', 'Median average viewers in the base week'),
                         ('channels_live_dec_25', 'integer', 'Channels in the group that streamed on 25 December'),
                         ('median_change_in_viewers_pct', 'number', 'Median change in average viewers, percent'),
                         ('ordinary_friday_median_change_pct', 'number', 'Same measure, average of four ordinary Fridays, percent'),
                         ('lost_more_than_a_fifth_pct', 'number', 'Share of channels that lost more than a fifth of their viewers, percent'),
                         ('ordinary_friday_lost_more_than_a_fifth_pct', 'number', 'Same measure, average of four ordinary Fridays, percent')]},
            {'name': 'live_channels_by_language.csv',
             'description': 'Share of regular channels (Kick and Twitch together) that were live on 24 and 25 December, by the language set on the channel.',
             'columns': [('channel_language', 'string', 'Language set on the channel'),
                         ('regular_channels', 'integer', 'Channels live on at least five of the seven days from 17 to 23 December'),
                         ('live_dec_24_pct', 'number', 'Live on Thursday 24 December, percent'),
                         ('live_ordinary_thursday_pct', 'number', 'Live on the Thursday after an ordinary base week, average of four, percent'),
                         ('live_dec_25_pct', 'number', 'Live on Friday 25 December, percent'),
                         ('live_ordinary_friday_pct', 'number', 'Live on the Friday after an ordinary base week, average of four, percent')]},
            {'name': 'emptiest_hours_twitch.csv',
             'description': "The hour with the largest shortfall of live channels among Twitch's top streams, by channel language, against the same hour on 22, 23 and "
                            '28 December.',
             'columns': [('channel_language', 'string', 'Language set on the channel'),
                         ('emptiest_hour_dec_24_cet', 'string', 'Start of the hour on 24 December, Central European Time'),
                         ('live_channels_change_dec_24_pct', 'number', 'Live channels in that hour against the usual number, percent'),
                         ('emptiest_hour_dec_25_10_to_18_cet', 'string', 'Start of the emptiest hour between 10:00 and 17:59 on 25 December, Central European Time'),
                         ('live_channels_change_dec_25_pct', 'number', 'Live channels in that hour against the usual number, percent')]}],
  'method': ['Kick: every channel in the live directory is read every 15 minutes. One record per channel per UTC day holds average viewers and minutes live; hours '
             'watched are viewers multiplied by time live.',
             'Twitch: up to 30 streams per category are read at each pass, so totals describe the top streams and not all of Twitch.',
             'Base week: 17 to 23 December. Regular channels were live on at least five of its seven days. Audience change covers regular channels with a usual audience '
             'of 10 or more viewers.',
             'Ordinary weeks: the same steps with base weeks starting 15, 22 and 29 October and 5 November 2026, followed by the Thursday and Friday after each. '
             'Aggregates only; no channel is named.'],
  'limits': ['Streamers who chose to go live on Christmas may differ from those who did not. The figures describe the channels that streamed.',
             'On Twitch a regular channel that streamed outside the top 30 of its category looks absent.',
             'One Christmas, on a Friday. Days are UTC, so 25 December includes the evening of 24 December in the Americas.',
             'A streamer who uses both platforms counts twice in the language table.',
             'Viewer counts are the numbers the platforms display; artificial viewers cannot be removed.']},
]

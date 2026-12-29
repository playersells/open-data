#!/usr/bin/env python3
"""
Rebuild the PlayerSells open datasets.

    python build.py              # CSVs and docs from the snapshots in sources/
    python build.py --refresh    # first re-read the sources, then build
    python build.py --stage      # also assemble dist/hf/<slug> and dist/kaggle/<slug>

Every CSV is written from a file in sources/. --refresh re-creates those files
from where the numbers are published:

  * live pages on playersells.com (article tables, the X benchmark page and
    its JSON), so the open data cannot disagree with what the site shows;
  * the PlayerSells repository (rank ladders and the Telegram benchmark, which
    are checked-in constants there), when PLAYERSELLS_REPO points at it;
  * the analysis exports behind the Kick and Twitch reports, when
    PLAYERSELLS_OUTREACH points at them. Absolute viewer totals are dropped on
    the way in: the reports publish shares, not totals.

A source that cannot be reached keeps its existing snapshot. After building,
a set of checks compares headline numbers with the published pages and the
build fails if any of them moved.

Standard library only.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import os
import re
import shutil
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import spec  # noqa: E402

SRC = ROOT / "sources"
OUT = ROOT / "datasets"
HF = ROOT / "hf"
DIST = ROOT / "dist"
SITE = spec.SITE

# Private inputs for --refresh, not part of the published repo: point these at
# the site checkout and the research folder, or link them under _local/.
REPO = Path(os.environ.get("PLAYERSELLS_REPO", ROOT / "_local" / "repo"))
OUTREACH = Path(os.environ.get("PLAYERSELLS_OUTREACH", ROOT / "_local" / "outreach"))

PAGES = {
    "kick-gambling": "/learn/how-much-of-kick-is-gambling-one-week-measured-against-twitch",
    "crypto-telegram": "/learn/crypto-telegram-channels-are-losing-subscribers-measured",
    "x-premium": "/learn/does-x-premium-increase-reach-60000-accounts-compared",
    "simulcast": "/learn/kick-and-twitch-simulcasting-measured-where-viewers-watch",
    "x-engagement-benchmarks": "/insights/engagement-rate-benchmarks",
    "x-links": "/learn/does-x-still-penalize-links-we-measured-6-million-posts",
    "x-prices": "/learn/what-x-accounts-actually-sell-for-2026-escrow-data",
    "youtube-view-count": "/learn/did-youtubes-new-view-count-inflate-views-3565-channels-measured",
    "simulcast-persistence": "/learn/do-streamers-keep-simulcasting-kick-and-twitch-four-weeks-measured",
    "streamer-awards-2026": "/learn/where-do-streamer-awards-2026-nominees-stream-kick-and-twitch-measured",
    "bluesky-election-night-2026": "/learn/how-long-did-blueskys-election-night-spike-last-34033-accounts-measured",
    "streamer-awards-2026-winners": "/learn/did-the-most-watched-nominee-win-streamer-awards-2026-measured",
    "iraq-telegram-block-2026": "/learn/how-much-did-iraqs-telegram-block-cut-channel-views-measured",
    "gta-vi-launch-2026": "/learn/how-long-did-the-gta-vi-streaming-boom-last-kick-twitch-measured",
    "game-awards-2026-nominees": "/learn/which-game-awards-2026-nominees-do-streamers-watch-kick-twitch-measured",
    "vevo-share-artist-channels-2026-12": "/learn/how-much-of-an-artists-youtube-channel-is-vevo-126-artists-measured",
    "kick-slots-viewer-counts-2026-09-to-12": "/learn/kick-slots-viewer-counts-fell-in-four-steps-while-streams-stayed-live",
    "iraq-telegram-block-2026-one-month": "/learn/iraq-telegram-block-one-month-later-channel-views-measured",
    "gta-v-vs-gta-vi-kick-twitch-2026-12": "/learn/is-gta-v-more-watched-than-gta-vi-on-kick-and-twitch-one-month-later",
    "christmas-2026-streaming-kick-twitch": "/learn/do-streamers-lose-viewers-on-christmas-day-kick-twitch-measured",
}
X_INSIGHTS_JSON = "/insights/data.json"
# Kaggle dataset ids are <owner>/<slug>; the owner is the Kaggle username or organisation.
KAGGLE_OWNER = os.environ.get("KAGGLE_OWNER", "playersells")

# Platform facts the rank tools print. framing and path are re-read from the
# repository on --refresh; the rest is wording.
RANK_META = {
    "x": ("X (Twitter)", "account", "followers"),
    "bluesky": ("Bluesky", "account", "followers"),
    "telegram": ("Telegram", "channel", "subscribers"),
    "tiktok": ("TikTok", "creator", "followers"),
    "youtube": ("YouTube", "channel", "subscribers"),
    "kick": ("Kick", "channel", "followers"),
    "twitch": ("Twitch", "channel", "followers"),
}
RANK_COVERAGE = {
    "x": "A sample of the X accounts in the PlayerSells index. The index has a long tail of small accounts but is not a census of X.",
    "bluesky": "A sample of the Bluesky accounts in the PlayerSells index, which is built from Bluesky's public firehose and follow graph.",
    "telegram": "A sample of the public Telegram channels in the PlayerSells index. Private channels are missing.",
    "tiktok": "Every creator in the PlayerSells TikTok catalog, which was seeded from creators that other creators reference. Not representative of TikTok as a whole.",
    "youtube": "Every channel in the PlayerSells YouTube catalog, which was seeded from larger channels. Not representative of YouTube as a whole.",
    "kick": "Kick channels PlayerSells has recorded going live whose follower count has been read. Not every registered account.",
    "twitch": "Twitch channels PlayerSells has recorded going live. Not every registered account.",
}

KICK_GAMBLING = {"slots", "poker", "sports-betting"}
TWITCH_GAMBLING = {"Slots", "Poker", "Virtual Casino"}
MIN_CHANNELS = 5


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------

def log(msg: str) -> None:
    print(msg, flush=True)


def fetch(path: str) -> str | None:
    url = SITE + path
    req = urllib.request.Request(url, headers={"User-Agent": "playersells-open-data/1.0 (+https://playersells.com)"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8")
    except Exception as e:  # network down, 5xx, timeout: keep the old snapshot
        log(f"  ! could not fetch {url}: {e}")
        return None


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_csv(path: Path, header: list[str], rows: list[list]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        for r in rows:
            w.writerow(["" if v is None else v for v in r])
    return len(rows)


def num(text: str):
    """'11,403' -> 11403, '85.6%' -> 85.6, '-6.50%' -> -6.5, '1.58x' -> 1.58, '' -> None."""
    t = text.strip().replace(",", "").replace("%", "").replace("x", "").replace("+", "")
    if t == "":
        return None
    try:
        v = float(t)
    except ValueError:
        return None
    return int(v) if re.fullmatch(r"-?\d+", t) else v


def ts_object(src: str, marker: str) -> dict:
    """Turn the object literal that follows `marker` in a TypeScript file into a dict."""
    start = src.index(marker)
    start = src.index("{", start + len(marker) - 1)
    depth, i = 0, start
    while True:
        c = src[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    body = src[start:i + 1]
    body = re.sub(r"/\*.*?\*/", "", body, flags=re.S)
    body = re.sub(r"(?m)^\s*//.*$", "", body)
    body = re.sub(r"(?<=\d)_(?=\d)", "", body)
    body = re.sub(r"(?m)(^|[{,\s])([A-Za-z_]\w*)\s*:", r'\1"\2":', body)
    body = re.sub(r",(\s*[}\]])", r"\1", body)
    return json.loads(body)


class TableParser(HTMLParser):
    """Collects every <table> on a page as {header: [...], rows: [[...]]}."""

    def __init__(self):
        super().__init__()
        self.tables: list[dict] = []
        self._t = None
        self._row = None
        self._cell = None
        self._in_head = False

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self._t = {"header": [], "rows": []}
        elif self._t is not None:
            if tag == "thead":
                self._in_head = True
            elif tag == "tr":
                self._row = []
            elif tag in ("td", "th"):
                self._cell = []

    def handle_endtag(self, tag):
        if self._t is None:
            return
        if tag in ("td", "th") and self._cell is not None:
            self._row.append(re.sub(r"\s+", " ", "".join(self._cell)).strip())
            self._cell = None
        elif tag == "tr" and self._row is not None:
            if self._in_head:
                self._t["header"] = self._row
            else:
                self._t["rows"].append(self._row)
            self._row = None
        elif tag == "thead":
            self._in_head = False
        elif tag == "table":
            self.tables.append(self._t)
            self._t = None

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)


def page_tables(html: str) -> list[dict]:
    p = TableParser()
    p.feed(html)
    return p.tables


def table(key: str, first_header: str) -> dict:
    """The table on a snapshotted page whose first column is `first_header`."""
    snap = read_json(SRC / "pages" / f"{key}.json")
    for t in snap["tables"]:
        if t["header"] and t["header"][0] == first_header:
            return t
    raise SystemExit(f"table '{first_header}' not found on {key}: has "
                     + ", ".join(repr(t['header'][:1]) for t in snap['tables']))


# --------------------------------------------------------------------------
# refresh: re-read the sources into sources/
# --------------------------------------------------------------------------

def refresh() -> None:
    log("refresh: pages on playersells.com")
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for key, path in PAGES.items():
        html = fetch(path)
        if html is None:
            continue
        # Tables that name individual accounts or channels stay on the site only.
        tables = [t for t in page_tables(html) if not (t["header"] and t["header"][0] in ("Account", "Channel"))]
        extra = {}
        if key == "x-engagement-benchmarks":
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html))
            m = re.search(r"measured over the 30 days to (\d{1,2} \w+ \d{4})", text)
            extra["window_end_text"] = m.group(1) if m else None
            m = re.search(r"Across ([\d,]+) measured X accounts \(([^)]+)\)", text)
            extra["population_text"] = m.group(0).replace(" )", ")") if m else None
        write_json(SRC / "pages" / f"{key}.json",
                   {"url": SITE + path, "retrieved_at": now, **extra, "tables": tables})
        log(f"  {key}: {len(tables)} tables")

    raw = fetch(X_INSIGHTS_JSON)
    if raw is not None:
        d = json.loads(raw)
        keep = {k: d.get(k) for k in ("object", "url", "computedAt", "windowDays", "license",
                                      "citation", "methodology", "uncertainty", "findings", "notes")}
        write_json(SRC / "x_insights_data.json", keep)
        log(f"  x insights json: {len(d.get('findings', []))} findings")

    ar = REPO / "src" / "lib" / "audience-rank.ts"
    if ar.exists():
        src = ar.read_text(encoding="utf-8")
        baked = ts_object(src[src.index("const BAKED"):], "> = {")
        meta = {}
        for m in re.finditer(r'key:\s*"(\w+)".*?framing:\s*"(\w+)".*?path:\s*"([^"]+)"', src, re.S):
            meta[m.group(1)] = {"framing": m.group(2), "path": m.group(3)}
        write_json(SRC / "rank_ladders.json", {"source": "src/lib/audience-rank.ts", "ladders": baked, "meta": meta})
        log(f"  rank ladders: {', '.join(baked)}")
    else:
        log(f"  ! {ar} not found, keeping sources/rank_ladders.json")

    tb = REPO / "src" / "app" / "(en)" / "telegram-engagement-rate" / "_data" / "benchmark.ts"
    if tb.exists():
        bench = ts_object(tb.read_text(encoding="utf-8"), "TELEGRAM_REACH_BENCHMARK: ReachBenchmarkEdition = {")
        write_json(SRC / "telegram_reach_benchmark.json", bench)
        log(f"  telegram benchmark: {bench['edition']}")
    else:
        log(f"  ! {tb} not found, keeping sources/telegram_reach_benchmark.json")

    kt = OUTREACH / "research-2026-10-03" / "kick_twitch_week_2026-09-26"
    if kt.exists():
        rows = []
        for name in ("kick_category_share.csv", "twitch_category_share.csv"):
            lines = [l for l in (kt / name).read_text(encoding="utf-8").splitlines()
                     if l and not l.startswith("Output format")]
            for r in csv.DictReader(io.StringIO("\n".join(lines))):
                rows.append([r["platform"], r["period"], r["category"], r["share_pct"], r["channels"]])
        write_csv(SRC / "kick_twitch_category_share_2026-09-26.csv",
                  ["platform", "period", "category", "share_pct", "channels"], rows)
        log(f"  kick/twitch category shares: {len(rows)} rows (viewer totals dropped)")
    else:
        log(f"  ! {kt} not found, keeping the snapshot")

    sr = OUTREACH / "research-2026-10-05" / "report2" / "results.json"
    if sr.exists():
        d = read_json(sr)
        drop_keys = {"top_simulcasters"}
        keep = {}
        for k, v in d.items():
            if k in drop_keys or "viewer_hours" in k:
                continue
            if isinstance(v, list):
                v = [{kk: vv for kk, vv in row.items() if "viewer_hours" not in kk} for row in v]
            keep[k] = v
        # Rank order is kept; the absolute viewing it was ranked by is not.
        keep["by_category"] = [dict(row, rank=i + 1) for i, row in enumerate(keep["by_category"])]
        keep["kick_category_simulcast_share"] = [
            dict(row, rank=i + 1) for i, row in enumerate(keep["kick_category_simulcast_share"])]
        write_json(SRC / "simulcast_2026-09-28.json", keep)
        log("  simulcast results (names and viewer-hour totals dropped)")
    else:
        log(f"  ! {sr} not found, keeping the snapshot")


# --------------------------------------------------------------------------
# build: one function per dataset, each returns {file: row count}
# --------------------------------------------------------------------------

def build_follower_percentiles(d: Path) -> dict:
    src = read_json(SRC / "rank_ladders.json")
    rows, plat = [], []
    for p, (label, unit, metric) in RANK_META.items():
        L = src["ladders"][p]
        meta = src["meta"].get(p, {})
        when = L.get("computedAt")
        q = L["quantiles"]
        assert len(q) == 101, p
        for i in range(100):          # p100 left out on purpose, see README
            rows.append([p, i, q[i], metric, when])
        for pct, val in L.get("tail") or []:
            rows.append([p, pct, val, metric, when])
        plat.append([p, label, unit, metric, meta.get("framing"), L["sampleSize"], L["indexedTotal"],
                     when, RANK_COVERAGE[p], SITE + meta.get("path", "")])
    return {
        "follower_percentiles.csv": write_csv(d / "follower_percentiles.csv",
                                              ["platform", "percentile", "value", "metric", "measured_on"], rows),
        "platforms.csv": write_csv(d / "platforms.csv",
                                   ["platform", "label", "unit", "metric", "framing", "sample_size",
                                    "indexed_total", "measured_on", "coverage_note", "method_url"], plat),
    }


def build_kick_twitch_viewing(d: Path) -> dict:
    src = list(csv.DictReader((SRC / "kick_twitch_category_share_2026-09-26.csv").open(encoding="utf-8")))
    groups: dict[tuple, list] = {}
    for r in src:
        groups.setdefault((r["platform"], r["period"]), []).append(r)
    rows = []
    for (platform, period) in sorted(groups, key=lambda k: (k[0], k[1] != "week", k[1])):
        g = groups[(platform, period)]
        gamb = KICK_GAMBLING if platform == "kick" else TWITCH_GAMBLING
        small_share, small_n = 0.0, 0
        for r in sorted(g, key=lambda r: -float(r["share_pct"])):
            ch = int(r["channels"])
            cat = r["category"].replace("\ufffd", "'")
            if ch < MIN_CHANNELS or not cat:
                small_share += float(r["share_pct"])
                small_n += 1
                continue
            rows.append([platform, period, cat, r["share_pct"], ch, str(cat in gamb).lower()])
        if small_n:
            rows.append([platform, period, f"(other: {small_n} categories with fewer than {MIN_CHANNELS} channels)",
                         f"{small_share:.3f}", "", "false"])
    out = {"category_viewing_share.csv": write_csv(
        d / "category_viewing_share.csv",
        ["platform", "period", "category", "share_of_viewing_pct", "channels", "is_gambling"], rows)}

    t = table("kick-gambling", "Category")
    g_rows = []
    for r in t["rows"]:
        g_rows.append([r[0], num(r[1]), num(r[2])])
    g_rows = [r for r in g_rows if not r[0].startswith("Channels live")]
    out["gambling_share_week.csv"] = write_csv(
        d / "gambling_share_week.csv",
        ["category", "kick_share_of_viewing_pct", "twitch_share_of_viewing_pct"], g_rows)

    t = table("kick-gambling", "Measure (30 days to October 3, 2026)")
    out["rank_comparison_30d.csv"] = write_csv(
        d / "rank_comparison_30d.csv", ["measure", "twitch", "kick"],
        [[r[0], num(r[1]), num(r[2])] for r in t["rows"]])
    return out


def build_simulcast(d: Path) -> dict:
    s = read_json(SRC / "simulcast_2026-09-28.json")
    summary = [
        ["names_live_on_both_platforms", s["handles_on_both_platforms"], "count", "Same name live on Kick and on Twitch at some point in the week"],
        ["names_overlapping_one_hour_or_more", s["handles_overlap_ge_4_slots"], "count", "Live in the same 15-minute block for at least four blocks"],
        ["simulcasters", s["simulcasters"], "count", "Of those, in matching categories in at least half of the blocks"],
        ["hours_live_on_both_all_simulcasters", s["overlap_hours_total"], "hours", ""],
        ["median_hours_live_on_both_per_simulcaster", s["overlap_hours_median"], "hours", ""],
        ["median_share_of_twitch_time_also_live_on_kick", s["overlap_share_of_twitch_time_median_pct"], "percent", "Per streamer"],
        ["kick_share_of_combined_viewers", s["split_kick_share_of_combined_pct"], "percent", "All simulcasters pooled"],
        ["median_streamer_kick_share", s["split_median_kick_share_pct"], "percent", "Per streamer"],
        ["simulcasters_with_most_viewers_on_twitch", s["split_majority_on_twitch"], "count", ""],
        ["simulcasters_with_most_viewers_on_kick", s["split_majority_on_kick"], "count", ""],
        ["twitch_channels_observed", s["twitch_channels_observed"], "count", "Streams that reached the top 30 of their category"],
        ["twitch_channels_observed_2h_or_more", s["twitch_channels_observed_ge_2h"], "count", ""],
        ["twitch_channels_2h_or_more_that_simulcast", s["twitch_ge_2h_simulcasters"], "count", ""],
        ["share_of_observed_twitch_viewing_that_was_simulcast", s["twitch_viewing_share_simulcast_pct"], "percent", ""],
        ["kick_channels_observed", s["kick_channels_observed"], "count", ""],
        ["kick_channels_live_2h_or_more", s["kick_channels_ge_2h"], "count", ""],
        ["kick_channels_2h_or_more_that_simulcast_min", s["kick_ge_2h_simulcasters"], "count", "Minimum"],
        ["share_of_kick_viewing_that_was_simulcast_min", s["kick_viewing_share_simulcast_pct"], "percent", "Minimum"],
        ["check_full_read_blocks_share_of_simulcast_blocks", s["unc_share_of_simulcast_slots_uncapped_pct"], "percent", "Blocks where the Twitch category had under 30 live streams"],
        ["check_full_read_simulcasters", s["unc_simulcasters_with_ge4_uncapped_slots"], "count", ""],
        ["check_full_read_kick_share_of_combined_viewers", s["unc_split_kick_share_of_combined_pct"], "percent", ""],
        ["check_full_read_median_streamer_kick_share", s["unc_split_median_kick_share_pct"], "percent", ""],
        ["check_loose_rules_simulcasters", s["sens_ov_pm1_ge4_any_category"], "count", "15-minute timing tolerance, any category"],
        ["check_strict_rules_simulcasters", s["sens_strict_ov_ge8_agree_ge75"], "count", "Two hours of overlap, categories matching in three quarters"],
    ]
    out = {"summary.csv": write_csv(d / "summary.csv", ["measure", "value", "unit", "note"], summary)}
    out["kick_share_distribution.csv"] = write_csv(
        d / "kick_share_distribution.csv", ["kick_share_band", "simulcasters"],
        [[r["kick_share"], r["simulcasters"]] for r in s["kick_share_distribution"]])
    out["split_by_audience_size.csv"] = write_csv(
        d / "split_by_audience_size.csv",
        ["avg_combined_viewers_band", "simulcasters", "kick_share_of_combined_viewers_pct"],
        [[r["avg_combined_viewers"], r["simulcasters"], r["kick_share_pct"]] for r in s["split_by_size"]])
    tops = []
    for n in (10, 50, 100, 500, 1000):
        tops.append([n, s[f"twitch_top{n}_simulcasters"], s[f"kick_top{n}_simulcasters_lower_bound"]])
    out["top_channels_simulcasting.csv"] = write_csv(
        d / "top_channels_simulcasting.csv",
        ["top_n", "twitch_channels_simulcasting_on_kick", "kick_channels_simulcasting_on_twitch_min"], tops)
    out["twitch_category_split.csv"] = write_csv(
        d / "twitch_category_split.csv",
        ["rank_by_simulcast_viewing", "twitch_category", "simulcasters", "kick_share_of_combined_viewers_pct"],
        [[r["rank"], r["category"], r["simulcasters"], r["kick_share_pct"]]
         for r in s["by_category"] if r["simulcasters"] >= 10])
    out["kick_category_simulcast_share.csv"] = write_csv(
        d / "kick_category_simulcast_share.csv",
        ["rank_by_kick_viewing", "kick_category", "simulcast_share_of_category_viewing_min_pct"],
        [[r["rank"], r["kick_category"], r["simulcast_share_pct"]] for r in s["kick_category_simulcast_share"]])
    return out


def build_telegram_change(d: Path) -> dict:
    t = table("crypto-telegram", "Category")
    rows = [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4])] for r in t["rows"]]
    out = {"subscriber_change_by_category.csv": write_csv(
        d / "subscriber_change_by_category.csv",
        ["category", "channels", "lost_subscribers_pct", "gained_subscribers_pct", "median_change_pct"], rows)}
    t = table("crypto-telegram", "Starting size")
    cats = [h.split(":")[0].strip() for h in t["header"][1:]]
    rows = []
    for r in t["rows"]:
        for cat, cell in zip(cats, r[1:]):
            m = re.match(r"([\d.]+)% \(n=([\d,]+)\)", cell)
            if m:
                rows.append([r[0], cat, num(m.group(2)), float(m.group(1))])
            else:
                rows.append([r[0], cat, None, None])
    out["shrink_rate_by_size.csv"] = write_csv(
        d / "shrink_rate_by_size.csv", ["starting_size_band", "category", "channels", "lost_subscribers_pct"], rows)
    return out


def build_telegram_reach(d: Path) -> dict:
    b = read_json(SRC / "telegram_reach_benchmark.json")
    pct = lambda v: round(v * 100, 3)  # noqa: E731
    rows = []
    for band in b["bands"]:
        rows.append([band["key"], band["minSubs"], band["maxSubs"], band["n"], pct(band["p10"]), pct(band["p25"]),
                     pct(band["p50"]), pct(band["p75"]), pct(band["p90"]), band["medianViews"]])
    rows.append(["all", b["minSubs"], None, b["total"]["n"], None, None, pct(b["total"]["p50"]), None, None, None])
    out = {"reach_by_size.csv": write_csv(
        d / "reach_by_size.csv",
        ["band", "min_subscribers", "max_subscribers", "channels", "p10_reach_pct", "p25_reach_pct",
         "median_reach_pct", "p75_reach_pct", "p90_reach_pct", "median_views_per_post"], rows)}
    out["reach_by_niche.csv"] = write_csv(
        d / "reach_by_niche.csv", ["niche", "channels", "median_reach_pct"],
        [[r["category"], r["n"], pct(r["p50"])] for r in b["niches"]["rows"]])
    return out


def build_x_premium(d: Path) -> dict:
    t = table("x-premium", "Follower band")
    out = {}
    rows = []
    for r in t["rows"]:
        lo, hi = [num(x) for x in r[5].split(" to ")]
        rows.append([r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), lo, hi, num(r[6])])
    out["reach_by_follower_band.csv"] = write_csv(
        d / "reach_by_follower_band.csv",
        ["follower_band", "accounts", "median_followers", "median_views_per_post", "views_per_follower_pct",
         "views_per_follower_p25_pct", "views_per_follower_p75_pct", "engagement_per_follower_pct"], rows)

    snap = read_json(SRC / "pages" / "x-premium.json")
    t = next(t for t in snap["tables"] if t["header"][:2] == ["Follower band", "Premium accounts"])
    rows = []
    for r in t["rows"]:
        m = re.match(r"(.*?)\s*\((.*)\)$", r[0])
        band, note = (m.group(1), m.group(2)) if m else (r[0], "")
        rows.append([band, note, num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5])])
    out["premium_vs_no_badge.csv"] = write_csv(
        d / "premium_vs_no_badge.csv",
        ["follower_band", "band_note", "premium_accounts", "no_badge_accounts",
         "premium_views_per_follower_pct", "no_badge_views_per_follower_pct", "ratio"], rows)

    t = next(t for t in snap["tables"] if t["header"][:2] == ["Follower band", "Posts per day"])
    out["premium_by_posting_rate.csv"] = write_csv(
        d / "premium_by_posting_rate.csv",
        ["follower_band", "posts_per_day", "premium_accounts", "no_badge_accounts",
         "premium_views_per_follower_pct", "no_badge_views_per_follower_pct"],
        [[r[0], r[1], num(r[2]), num(r[3]), num(r[4]), num(r[5])] for r in t["rows"]])
    return out


def build_x_engagement(d: Path) -> dict:
    snap = read_json(SRC / "pages" / "x-engagement-benchmarks.json")
    end = dt.datetime.strptime(snap["window_end_text"], "%d %B %Y").date().isoformat()
    accounts = num(re.search(r"Across ([\d,]+)", snap["population_text"]).group(1))
    key = {"10th percentile": "p10", "25th percentile": "p25", "50th percentile (median)": "p50",
           "75th percentile": "p75", "90th percentile": "p90", "Mean": "mean"}
    t = table("x-engagement-benchmarks", "Percentile")
    out = {"engagement_rate_percentiles.csv": write_csv(
        d / "engagement_rate_percentiles.csv", ["statistic", "engagement_rate_pct", "accounts", "window_end"],
        [[key[r[0]], num(r[1]), accounts, end] for r in t["rows"]])}
    t = table("x-engagement-benchmarks", "Follower band")
    out["engagement_rate_by_follower_band.csv"] = write_csv(
        d / "engagement_rate_by_follower_band.csv",
        ["follower_band", "accounts", "p25_engagement_rate_pct", "median_engagement_rate_pct",
         "p75_engagement_rate_pct", "window_end"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), end] for r in t["rows"]])
    j = read_json(SRC / "x_insights_data.json")
    jend = j["computedAt"][:10]
    rows = [[f["dimension"], f["bucket"], f["label"], f["effectPct"], f["effectLoPct"], f["effectHiPct"],
             str(f["significant"]).lower(), f["accounts"], f["accountsAgreeing"], f["n"],
             f["medianMultiple"], f["p90Multiple"], jend] for f in j["findings"]]
    out["posting_pattern_effects.csv"] = write_csv(
        d / "posting_pattern_effects.csv",
        ["dimension", "bucket", "label", "effect_pct", "effect_lo_pct", "effect_hi_pct", "significant",
         "accounts", "accounts_agreeing", "posts", "median_multiple", "p90_multiple", "window_end"], rows)
    return out


def build_x_links(d: Path) -> dict:
    """Views on X posts with a link against the same account's posts without one (published 10 Oct 2026)."""
    out = {}
    t = table("x-links", "Post type")
    out["link_gap_overall.csv"] = write_csv(
        d / "link_gap_overall.csv",
        ["post_type", "accounts", "views_change_pct", "accounts_with_fewer_views_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    for key, name, first in (("Followers", "link_gap_by_follower_band.csv", "follower_band"),
                             ("Account category", "link_gap_by_category.csv", "account_category"),
                             ("Period (2026)", "link_gap_by_period.csv", "period_2026")):
        t = table("x-links", key)
        out[name] = write_csv(
            d / name,
            [first, "text_accounts", "text_views_change_pct", "media_accounts", "media_views_change_pct"],
            [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4])] for r in t["rows"]])
    t = table("x-links", "Measure per view")
    out["engagement_per_view_change.csv"] = write_csv(
        d / "engagement_per_view_change.csv", ["measure", "text_change_pct", "media_change_pct"],
        [[r[0], num(r[1]), num(r[2])] for r in t["rows"]])
    t = table("x-links", "Where the link was")
    out["link_placement.csv"] = write_csv(
        d / "link_placement.csv", ["link_location", "post_type", "accounts", "views_change_vs_no_link_pct"],
        [[r[0], r[1], num(r[2]), num(r[3])] for r in t["rows"]])
    return out


def usd(text: str):
    """'$1,175' -> 1175, '$9.50' -> 9.5, '' -> None."""
    return num(text.replace("$", ""))


def usd_range(text: str):
    """'$9.50 to $22.50' -> (9.5, 22.5)."""
    lo, hi = text.split(" to ")
    return usd(lo), usd(hi)


def table_by_header(key: str, header: list[str]) -> dict:
    """The table on a snapshotted page with exactly this header row."""
    snap = read_json(SRC / "pages" / f"{key}.json")
    for t in snap["tables"]:
        if t["header"] == header:
            return t
    raise SystemExit(f"table {header} not found on {key}")


def build_x_prices(d: Path) -> dict:
    """What X accounts sold for in completed PlayerSells escrow deals (published 20 Oct 2026)."""
    out = {}
    t = table_by_header("x-prices", ["Followers", "Sales", "Median sale", "Middle 50%", "Median followers",
                                     "Median per 1,000 followers"])
    out["sale_prices_by_follower_band.csv"] = write_csv(
        d / "sale_prices_by_follower_band.csv",
        ["follower_band", "sales", "median_usd", "p25_usd", "p75_usd", "median_followers",
         "median_usd_per_1000_followers"],
        [[r[0], num(r[1]), usd(r[2]), *usd_range(r[3]), num(r[4]), usd(r[5])] for r in t["rows"]])
    t = table_by_header("x-prices", ["Followers", "Sales", "Closed below the ask", "Median discount when below"])
    out["discount_vs_asking_price.csv"] = write_csv(
        d / "discount_vs_asking_price.csv",
        ["follower_band", "sales", "closed_below_ask_pct", "median_discount_when_below_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table_by_header("x-prices", ["Followers", "Live listings", "Median asking price", "Median sale price",
                                     "Ask divided by sale"])
    out["asking_vs_sale_price.csv"] = write_csv(
        d / "asking_vs_sale_price.csv",
        ["follower_band", "live_listings", "median_ask_usd", "median_sale_usd", "ask_divided_by_sale"],
        [[r[0], num(r[1]), usd(r[2]), usd(r[3]), num(r[4])] for r in t["rows"]])
    t = table_by_header("x-prices", ["Asking price", "Listings", "Sold", "Share sold"])
    out["sell_through_by_asking_price.csv"] = write_csv(
        d / "sell_through_by_asking_price.csv", ["asking_price", "listings", "sold", "sold_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table_by_header("x-prices", ["Sale price", "Sales", "Share of sales"])
    out["sales_by_price_bracket.csv"] = write_csv(
        d / "sales_by_price_bracket.csv", ["sale_price", "sales", "share_pct"],
        [[r[0], num(r[1]), num(r[2])] for r in t["rows"]])
    t = table_by_header("x-prices", ["Followers", "Verified sales", "Verified median", "Unverified sales",
                                     "Unverified median"])
    out["blue_check_by_follower_band.csv"] = write_csv(
        d / "blue_check_by_follower_band.csv",
        ["follower_band", "verified_sales", "verified_median_usd", "unverified_sales", "unverified_median_usd"],
        [[r[0], num(r[1]), usd(r[2]), num(r[3]), usd(r[4])] for r in t["rows"]])
    t = table_by_header("x-prices", ["Account age", "Sales", "Price against the typical sale for its size",
                                     "Median sale"])
    out["price_by_account_age.csv"] = write_csv(
        d / "price_by_account_age.csv", ["account_age", "sales", "price_vs_band_median", "median_usd"],
        [[r[0], num(r[1]), num(r[2]), usd(r[3])] for r in t["rows"]])
    return out


def pct_range(text: str):
    """'-9.5% to +46.8%' -> (-9.5, 46.8)."""
    lo, hi = text.split(" to ")
    return num(lo), num(hi)


def build_youtube_views(d: Path) -> dict:
    """Public YouTube view gains before and after first-frame counting began on 24 Aug 2026 (published 23 Oct 2026)."""
    out = {}
    t = table("youtube-view-count", "Comparison")
    out["comparisons.csv"] = write_csv(
        d / "comparisons.csv",
        ["comparison", "windows_2026", "channels", "median_change_pct", "p25_change_pct", "p75_change_pct",
         "channels_faster_pct", "total_change_pct"],
        [[r[0], r[1], num(r[2]), num(r[3]), *pct_range(r[4]), num(r[5]), num(r[6])] for r in t["rows"]])
    t = table("youtube-view-count", "Week starting (2026)")
    out["weekly_index.csv"] = write_csv(
        d / "weekly_index.csv",
        ["week_start", "median_change_vs_pre_change_week_pct", "channels_above_pre_change_pace_pct",
         "total_views_gained_billion"],
        [[dt.datetime.strptime(r[0] + " 2026", "%B %d %Y").date().isoformat(), num(r[1]), num(r[2]), num(r[3])]
         for r in t["rows"]])
    t = table("youtube-view-count", "Subscribers on August 24, 2026")
    out["change_by_subscribers.csv"] = write_csv(
        d / "change_by_subscribers.csv",
        ["subscribers_on_2026_08_24", "channels", "median_change_pct", "channels_faster_pct",
         "channels_30pct_faster_pct", "total_change_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5])] for r in t["rows"]])
    t = table("youtube-view-count", "Channel topic or language")
    out["change_by_topic_and_language.csv"] = write_csv(
        d / "change_by_topic_and_language.csv",
        ["group", "channels", "median_change_pct", "channels_faster_pct", "total_change_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4])] for r in t["rows"]])
    return out


def num_and_paren(text: str):
    """'2,159 (43.2%)' -> (2159, 43.2); '+6.5% (1,619 channels)' -> (6.5, 1619)."""
    head, tail = text.split(" (", 1)
    return num(head), num(tail.rstrip(")").replace(" channels", ""))


def build_simulcast_persistence(d: Path) -> dict:
    """The same Kick and Twitch simulcasters followed for four weeks, 28 Sep to 26 Oct 2026 (published 27 Oct 2026)."""
    out = {}
    k = "simulcast-persistence"
    t = table(k, "Week (2026)")
    out["weekly_series.csv"] = write_csv(
        d / "weekly_series.csv",
        ["week_2026", "simulcasters", "kick_share_of_combined_viewers_pct", "median_streamer_kick_share_pct",
         "hours_live_on_both", "kick_channels_live_2h_that_simulcast_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5])] for r in t["rows"]])
    t = table(k, "Weeks (2026)")
    out["week_to_week.csv"] = write_csv(
        d / "week_to_week.csv",
        ["weeks_2026", "simulcasters_first_week", "simulcast_again_pct", "stopped_pct", "new_in_second_week",
         "new_share_of_second_week_pct", "first_week_viewing_that_continued_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), *num_and_paren(r[4]), num(r[5])] for r in t["rows"]])
    t = table(k, "Group (in the first week)")
    out["persistence_by_group.csv"] = write_csv(
        d / "persistence_by_group.csv",
        ["group", "simulcaster_weeks", "simulcast_again_next_week_pct", "fully_read_check_streamers",
         "fully_read_check_seen_simulcasting_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4])] for r in t["rows"]])
    t = table(k, "Kick share of combined viewers")
    out["persistence_by_kick_share.csv"] = write_csv(
        d / "persistence_by_kick_share.csv",
        ["kick_share_of_combined_viewers", "simulcaster_weeks", "simulcast_again_all_pct",
         "simulcast_again_under_2h_pct", "simulcast_again_2_to_10h_pct", "simulcast_again_10_to_30h_pct",
         "simulcast_again_30h_plus_pct", "fully_read_check_seen_simulcasting_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5]), num(r[6]), num(r[7])] for r in t["rows"]])
    t = table(k, "Weeks simulcasting")
    out["weeks_simulcasting.csv"] = write_csv(
        d / "weeks_simulcasting.csv",
        ["weeks_simulcasting_of_4", "streamers", "share_of_streamers_pct", "share_of_simulcast_viewing_pct",
         "median_hours_simulcast_per_week", "median_kick_share_pct"],
        [[num(r[0].split(" of ")[0]), num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5])] for r in t["rows"]])
    t = table(k, "The following week")
    out["after_stopping.csv"] = write_csv(
        d / "after_stopping.csv",
        ["following_week", "times", "share_pct", "share_of_their_earlier_simulcast_viewing_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table(k, "Same streamer, simulcast hours against single-platform hours")
    out["same_streamer_test.csv"] = write_csv(
        d / "same_streamer_test.csv",
        ["comparison", "median_change_oct13_19_pct", "channels_oct13_19", "median_change_oct20_26_pct", "channels_oct20_26"],
        [[r[0], *num_and_paren(r[1]), *num_and_paren(r[2])] for r in t["rows"]])
    return out


def build_streamer_awards(d: Path) -> dict:
    """Where the 2026 Streamer Awards nominees stream: Kick and Twitch, 28 Sep to 2 Nov 2026 (published 3 Nov 2026)."""
    out = {}
    k = "streamer-awards-2026"
    t = table(k, "Where the nominee streamed")
    out["nominees_by_platform.csv"] = write_csv(
        d / "nominees_by_platform.csv", ["where_streamed", "nominees", "share_pct"],
        [[r[0], num(r[1]), num(r[2])] for r in t["rows"]])
    t = table(k, "Group, September 28 to November 2, 2026")
    out["kick_share_benchmark.csv"] = write_csv(
        d / "kick_share_benchmark.csv",
        ["group", "kick_channels", "kick_share_of_watch_time_english_pct", "kick_share_of_watch_time_all_languages_pct"],
        [[r[0], r[1], num(r[2]), num(r[3])] for r in t["rows"]])
    t = table(k, "Category")
    out["categories.csv"] = write_csv(
        d / "categories.csv",
        ["category", "nominees", "active_on_kick", "mainly_on_kick", "kick_share_of_watch_time_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4])] for r in t["rows"]])
    t = table(k, "Week (2026)")
    out["weekly.csv"] = write_csv(
        d / "weekly.csv", ["week_2026", "nominees_live_on_kick_1h_plus", "kick_share_of_watch_time_pct"],
        [[r[0], num(r[1]), num(r[2])] for r in t["rows"]])
    return out


def build_bluesky_election_night(d: Path) -> dict:
    """Bluesky's 2026 US midterm election night spike among accounts with 10,000+ followers (published 13 Nov 2026)."""
    out = {}
    k = "bluesky-election-night-2026"
    mon = {"Oct": 10, "Nov": 11}

    def iso(label):
        m, day = label.split(", ")[1].split(" ")
        return f"2026-{mon[m]:02d}-{int(day):02d}"

    t = table(k, "Day (UTC)")
    out["daily_posts.csv"] = write_csv(
        d / "daily_posts.csv", ["day_utc", "weekday", "posts", "baseline_same_weekday", "difference_pct"],
        [[iso(r[0]), r[0].split(",")[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table(k, "Account group")
    out["by_topic_group.csv"] = write_csv(
        d / "by_topic_group.csv",
        ["account_group", "accounts", "baseline_posts_per_account_per_day", "peak_day_pct", "election_week_pct",
         "nov_10_11_pct", "share_of_extra_posts_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5]), num(r[6])] for r in t["rows"]])
    t = table(k, "Topic label")
    out["by_topic_label.csv"] = write_csv(
        d / "by_topic_label.csv", ["topic_label", "accounts", "peak_day_pct", "election_week_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table(k, "Profile language")
    out["by_language.csv"] = write_csv(
        d / "by_language.csv", ["profile_language", "accounts", "peak_day_pct", "election_week_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table(k, "Followers on October 6")
    out["by_follower_band.csv"] = write_csv(
        d / "by_follower_band.csv",
        ["followers_on_oct_6", "accounts", "baseline_posts_per_account_per_day", "peak_day_pct", "election_week_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4])] for r in t["rows"]])
    t = table(k, "Account created")
    out["by_join_date.csv"] = write_csv(
        d / "by_join_date.csv",
        ["account_created", "accounts", "silent_28_days_before_pct", "peak_day_pct", "election_week_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4])] for r in t["rows"]])
    t = table(k, "Week")
    out["weekly_net_new_followers.csv"] = write_csv(
        d / "weekly_net_new_followers.csv", ["week_2026", "net_new_followers", "change_on_previous_week_pct"],
        [[r[0], num(r[1]), num(r[2])] for r in t["rows"]])
    t = table(k, "X accounts")
    out["x_very_large_accounts.csv"] = write_csv(
        d / "x_very_large_accounts.csv", ["x_account_group", "accounts", "peak_day_pct", "election_week_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    return out


def build_streamer_awards_winners(d: Path) -> dict:
    """Streamer Awards 2026 winners against Kick and Twitch watch time and follower growth (published 17 Nov 2026)."""
    out = {}
    k = "streamer-awards-2026-winners"
    t = table(k, "Category")
    h = t["header"]
    ix = {name: h.index(name) for name in ("Category", "Winner's hours watched", "Winner's rank", "Their hours watched",
                                             "Most-watched won?")}
    rows = []
    for r in t["rows"]:
        rank, _, n = r[ix["Winner's rank"]].partition(" of ")
        rows.append([r[ix["Category"]], int(n), int(rank), num(r[ix["Winner's hours watched"]]),
                     num(r[ix["Their hours watched"]]), r[ix["Most-watched won?"]]])
    out["category_results.csv"] = write_csv(
        d / "category_results.csv",
        ["category", "nominees", "winner_rank_by_hours_watched", "winner_hours_watched", "most_watched_nominee_hours_watched",
         "most_watched_nominee_won"], rows)
    t = table(k, "Ranking nominees by")
    out["ranking_measures.csv"] = write_csv(
        d / "ranking_measures.csv",
        ["ranking_measure", "categories_won_by_top_ranked", "categories", "categories_won_by_lowest_ranked",
         "winner_average_percentile"],
        [[r[0], int(r[1].split(" of ")[0]), int(r[1].split(" of ")[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table(k, "Group")
    out["follower_growth.csv"] = write_csv(
        d / "follower_growth.csv",
        ["group", "twitch_channels", "median_growth_nov_4_to_8_pct", "median_growth_nov_8_to_12_pct",
         "median_growth_nov_12_to_16_pct", "channels_faster_after_ceremony"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), int(r[5].split(" of ")[0])] for r in t["rows"]])
    return out


def build_iraq_telegram_block(d: Path) -> dict:
    """Views per post and subscribers of Iraqi Telegram channels around the block order of 16 Nov 2026 (published 27 Nov 2026)."""
    out = {}
    k = "iraq-telegram-block-2026"
    mon = {"Oct": 10, "Nov": 11}

    def iso(label):
        _, m, day = label.split(" ")
        return f"2026-{mon[m]:02d}-{int(day):02d}"

    t = table_by_header(k, ['Group', 'Channels', 'Median change in views per post', 'Middle half of channels', 'Lost more than 20%', 'Lost more than 50%', 'Same test ten days earlier'])
    rows = []
    for r in t["rows"]:
        lo, hi = pct_range(r[3])
        rows.append([r[0], num(r[1]), num(r[2]), lo, hi, num(r[4]), num(r[5]), num(r[6])])
    out["group_comparison.csv"] = write_csv(
        d / "group_comparison.csv",
        ["group", "channels", "median_change_views_per_post_pct", "middle_half_low_pct", "middle_half_high_pct",
         "share_lost_more_than_20_pct", "share_lost_more_than_50_pct", "same_test_ten_days_earlier_pct"], rows)
    t = table_by_header(k, ['Day (UTC)', 'Iraqi channels', 'Arabic, another country named', 'Arabic, no country named'])
    out["daily_index.csv"] = write_csv(
        d / "daily_index.csv",
        ["day_utc", "weekday", "iraqi_channels_index", "another_country_named_index", "no_country_named_index"],
        [[iso(r[0]), r[0].split(" ")[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table_by_header(k, ['Group', 'Channels', 'Subscribers, Nov 5', 'Subscribers, Nov 15', 'Subscribers, Nov 26', 'Change, Nov 5 to 15', 'Change, Nov 15 to 26'])
    out["subscribers.csv"] = write_csv(
        d / "subscribers.csv",
        ["group", "channels", "subscribers_nov_5", "subscribers_nov_15", "subscribers_nov_26", "change_nov_5_to_15_pct",
         "change_nov_15_to_26_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5]), num(r[6])] for r in t["rows"]])
    t = table_by_header(k, ['Posts per day', 'Iraqi channels', 'Median change, Iraqi', 'Comparison channels', 'Median change, comparison'])
    out["by_posting_frequency.csv"] = write_csv(
        d / "by_posting_frequency.csv",
        ["posts_per_day", "iraqi_channels", "iraqi_median_change_pct", "comparison_channels", "comparison_median_change_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4])] for r in t["rows"]])
    t = table_by_header(k, ['Iraqi channels by subject', 'Channels', 'Median change in views per post', 'Lost more than 20%'])
    out["iraqi_channels_by_subject.csv"] = write_csv(
        d / "iraqi_channels_by_subject.csv",
        ["subject", "channels", "median_change_views_per_post_pct", "share_lost_more_than_20_pct"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    t = table_by_header(k, ['Posts published on (UTC)', 'Iraqi channels', 'Arabic, another country named'])
    out["posts_by_publication_day.csv"] = write_csv(
        d / "posts_by_publication_day.csv",
        ["published_day_utc", "weekday", "iraqi_channels_index", "another_country_named_index"],
        [[iso(r[0]), r[0].split(" ")[0], num(r[1]), num(r[2])] for r in t["rows"]])
    return out


def build_gta_vi_launch(d: Path) -> dict:
    """GTA VI and GTA V watch time on Kick and Twitch around the GTA VI launch of 18 to 19 Nov 2026 (published 1 Dec 2026)."""
    out = {}
    k = "gta-vi-launch-2026"
    mon = {"Sep": 9, "Oct": 10, "Nov": 11}

    def iso(label):
        m, day = label.split(" ")
        return f"2026-{mon[m]:02d}-{int(day):02d}"

    def span(label):
        """'Nov 18 to 24 (launch week)' -> ('2026-11-18', '2026-11-24'); 'Oct 21 to Nov 17 (before)' -> ('2026-10-21', '2026-11-17')."""
        m = re.match(r"^(\w{3}) (\d+) to (?:(\w{3}) )?(\d+)", label)
        m1, d1, m2, d2 = m.group(1), int(m.group(2)), m.group(3) or m.group(1), int(m.group(4))
        return f"2026-{mon[m1]:02d}-{d1:02d}", f"2026-{mon[m2]:02d}-{d2:02d}"

    def val_change(text):
        """'24.90 (+35.3%)' -> (24.9, 35.3); '18.41' -> (18.41, None)."""
        if " (" in text:
            return num_and_paren(text)
        return num(text), None

    t = table_by_header(k, ['Day (UTC)', 'Kick watch time, all channels (million hours)', 'GTA VI (million hours)', 'GTA VI share', 'Channels mainly streaming GTA VI', 'GTA V (million hours)'])
    out["kick_daily.csv"] = write_csv(
        d / "kick_daily.csv",
        ["day_utc", "kick_watch_time_million_hours", "gta_vi_million_hours", "gta_vi_share_pct",
         "channels_mainly_streaming_gta_vi", "gta_v_million_hours"],
        [[iso(r[0]), num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5])] for r in t["rows"]])
    t = table_by_header(k, ['Period', 'Days', 'All Kick (million hours a day)', 'GTA VI', 'GTA V', 'Everything else', 'GTA VI share'])
    rows = []
    for r in t["rows"]:
        start, end = span(r[0])
        total, total_chg = val_change(r[2])
        g5, g5_chg = val_change(r[4])
        rest, rest_chg = val_change(r[5])
        rows.append([r[0].split(" (")[1].rstrip(")").replace(" ", "_"), start, end, num(r[1]), total, total_chg,
                     num(r[3]), g5, g5_chg, rest, rest_chg, num(r[6])])
    out["kick_periods.csv"] = write_csv(
        d / "kick_periods.csv",
        ["period", "start_day_utc", "end_day_utc", "days", "kick_million_hours_per_day", "kick_change_vs_before_pct",
         "gta_vi_million_hours_per_day", "gta_v_million_hours_per_day", "gta_v_change_vs_before_pct",
         "everything_else_million_hours_per_day", "everything_else_change_vs_before_pct", "gta_vi_share_pct"], rows)
    t = table_by_header(k, ['GTA V regulars on Kick', 'Still streamed', 'Streamed GTA V on any day', 'Streamed GTA VI on any day', 'GTA V watch time', 'GTA V streaming days', 'All their watch time'])
    rows = []
    for r in t["rows"]:
        name, _, rest = r[0].partition(" (")
        start, end = span(rest.rstrip(")"))
        group = "launch" if name.startswith("GTA VI launch") else "one_month_earlier"
        week = 1 if "week 1" in name else 2
        rows.append([group, week, start, end, num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5]), num(r[6])])
    out["kick_gta5_regulars.csv"] = write_csv(
        d / "kick_gta5_regulars.csv",
        ["comparison", "week", "start_day_utc", "end_day_utc", "still_streamed_pct", "streamed_gta_v_any_day_pct",
         "streamed_gta_vi_any_day_pct", "gta_v_watch_time_change_pct", "gta_v_streaming_days_change_pct",
         "all_watch_time_change_pct"], rows)
    t = table_by_header(k, ['Twitch, top 30 streams per category', 'Days', 'GTA VI (million hours a day)', 'GTA V (million hours a day)', 'GTA V change'])
    rows = []
    for r in t["rows"]:
        start, end = span(r[0])
        rows.append([r[0].split(" (")[1].rstrip(")").replace(" ", "_"), start, end, num(r[1]), num(r[2]), num(r[3]), num(r[4])])
    out["twitch_top_streams_periods.csv"] = write_csv(
        d / "twitch_top_streams_periods.csv",
        ["period", "start_day_utc", "end_day_utc", "days", "gta_vi_million_hours_per_day", "gta_v_million_hours_per_day",
         "gta_v_change_vs_before_pct"], rows)
    return out


def build_game_awards_nominees(d: Path) -> dict:
    """Streaming of the Game of the Year 2026 nominees and the Best Independent Game nominees on Kick and Twitch (published 8 Dec 2026)."""
    out = {}
    k = "game-awards-2026-nominees"
    mon = {"Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12}

    t = table_by_header(k, ['Nominee', 'Kick watch time, Dec 1 to 7 (hours)', 'Kick rank', 'Twitch top streams, Dec 1 to 7 (hours)', 'Twitch rank'])
    share_row = [r for r in t["rows"] if r[0] == "GTA VI share of the six"]
    assert len(share_row) == 1
    noms = [r for r in t["rows"] if r[0] != "GTA VI share of the six"]
    kick_total = sum(num(r[1]) for r in noms)
    twitch_total = sum(num(r[3]) for r in noms)
    assert round(100 * num(noms[0][1]) / kick_total, 1) == num(share_row[0][1])
    assert round(100 * num(noms[0][3]) / twitch_total, 1) == num(share_row[0][3])
    out["nominees_week_dec1_7.csv"] = write_csv(
        d / "nominees_week_dec1_7.csv",
        ["nominee", "kick_watch_hours", "kick_rank", "kick_share_of_six_pct", "twitch_top_streams_hours", "twitch_rank",
         "twitch_share_of_six_pct"],
        [[r[0], num(r[1]), num(r[2]), round(100 * num(r[1]) / kick_total, 2), num(r[3]), num(r[4]),
          round(100 * num(r[3]) / twitch_total, 2)] for r in noms])

    t = table_by_header(k, ['Nominee', 'Twitch top streams, Sep 1 to Dec 7 (million hours)', 'Share of the six', 'Biggest day on Twitch top streams', 'Kick channels that made it their main game on at least one day'])
    rows = []
    for r in t["rows"]:
        day, _, hours = r[3].partition(": ")
        m, dd = day.split(" ")
        rows.append([r[0], num(r[1]), num(r[2]), f"2026-{mon[m]:02d}-{int(dd):02d}", num(hours.replace(" hours", "")), num(r[4])])
    out["nominees_14_weeks.csv"] = write_csv(
        d / "nominees_14_weeks.csv",
        ["nominee", "twitch_top_streams_million_hours", "twitch_share_of_six_pct", "twitch_biggest_day_utc",
         "twitch_biggest_day_hours", "kick_channels_main_game_on_any_day"], rows)

    t = table_by_header(k, ['Best Independent Game nominee', 'Kick (hours)', 'Kick channels', 'Twitch top streams (hours)'])
    out["best_independent_game_nominees.csv"] = write_csv(
        d / "best_independent_game_nominees.csv",
        ["nominee", "kick_hours", "kick_channels", "twitch_top_streams_hours"],
        [[r[0], num(r[1]), num(r[2]), num(r[3])] for r in t["rows"]])
    return out


def build_vevo_share(d: Path) -> dict:
    """Share of 126 artists' YouTube channel views on Vevo-hosted videos, by channel size, and Vevo-hosted share of uploads by year (published 11 Dec 2026)."""
    out = {}
    k = "vevo-share-artist-channels-2026-12"

    t = table_by_header(k, ['Artist channel size (lifetime views)', 'Artists', 'Channel views', 'On Vevo-hosted videos', "On the artist's own uploads", 'Not in the upload list', 'Median artist, Vevo share'])
    rows = []
    for r in t["rows"]:
        views_bn = num(r[2].replace(" billion", ""))
        vevo, own, rest = num(r[3]), num(r[4]), num(r[5])
        assert abs(vevo + own + rest - 100) <= 0.15, r
        rows.append([r[0], num(r[1]), views_bn, vevo, own, rest, num(r[6])])
    out["vevo_share_by_artist_channel_size.csv"] = write_csv(
        d / "vevo_share_by_artist_channel_size.csv",
        ["artist_channel_size", "artists", "channel_views_billion", "vevo_hosted_pct", "own_uploads_pct",
         "not_in_upload_list_pct", "median_artist_vevo_share_pct"], rows)

    t = table_by_header(k, ['Year published', 'Videos added to the artist channels', 'Hosted on the Vevo channel', 'Uploaded by the artist channel', 'Vevo share', 'Artists with a Vevo-hosted upload'])
    rows = []
    for r in t["rows"]:
        videos, vevo, own = num(r[1]), num(r[2]), num(r[3])
        assert vevo + own <= videos, r
        assert abs(100 * vevo / videos - num(r[4])) <= 0.06, r
        rows.append([num(r[0]), videos, vevo, own, num(r[4]), num(r[5])])
    out["vevo_share_of_uploads_by_year.csv"] = write_csv(
        d / "vevo_share_of_uploads_by_year.csv",
        ["year_published", "videos_added", "hosted_on_vevo_channel", "uploaded_by_artist_channel", "vevo_share_pct",
         "artists_with_vevo_hosted_upload"], rows)
    return out


_MONTHS = {m: i for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
     "December"], 1)}


def date_span(text: str, year: int = 2026) -> tuple[str, str]:
    """'September 2 to 9' -> ('2026-09-02', '2026-09-09'); 'September 22 to October 10' -> ('2026-09-22', '2026-10-10')."""
    lo, hi = text.split(" to ")
    m1, d1 = lo.split()
    parts = hi.split()
    m2, d2 = (m1, parts[0]) if len(parts) == 1 else (parts[0], parts[1])
    a = dt.date(year, _MONTHS[m1], int(d1))
    z = dt.date(year, _MONTHS[m2], int(d2))
    assert a <= z, text
    return a.isoformat(), z.isoformat()


def build_kick_slots(d: Path) -> dict:
    """Kick slots watch time, hours streamed and viewer counts, 2 Sep to 10 Dec 2026 (published 15 Dec 2026)."""
    out = {}
    k = "kick-slots-viewer-counts-2026-09-to-12"

    t = table_by_header(k, ['Period', 'Slots watch hours per day', 'Share of Kick watch time', 'Slots hours streamed per day', 'Viewers per slots stream', 'Viewers per stream, other categories'])
    assert len(t["rows"]) == 5
    rows, prev_to = [], None
    for r in t["rows"]:
        lo, hi = date_span(r[0])
        if prev_to is not None:
            assert dt.date.fromisoformat(lo) == dt.date.fromisoformat(prev_to) + dt.timedelta(days=1), r
        prev_to = hi
        wh = num(r[1].replace(" million", ""))
        share = num(r[2])
        assert 0 < share < 100 and wh > 0, r
        rows.append([r[0], lo, hi, wh, share, num(r[3]), num(r[4]), num(r[5])])
    assert rows[0][1] == "2026-09-02" and rows[-1][2] == "2026-12-10"
    out["slots_by_period.csv"] = write_csv(
        d / "slots_by_period.csv",
        ["period", "period_from", "period_to", "slots_watch_hours_per_day_million", "share_of_kick_watch_time_pct",
         "slots_hours_streamed_per_day", "viewers_per_slots_stream", "viewers_per_stream_other_categories_per_hour"],
        rows)

    t = table_by_header(k, ['Day', 'Channels compared', 'Lost half or more of their viewers in one day', 'Median change in average viewers'])
    assert len(t["rows"]) == 4
    rows = []
    for r in t["rows"]:
        month, day = r[0].split()
        iso = dt.date(2026, _MONTHS[month], int(day)).isoformat()
        compared, lost = num(r[1]), num(r[2])
        mm = re.fullmatch(r"([\d.]+)% (lower|higher)", r[3])
        assert mm, r
        change = -num(mm.group(1)) if mm.group(2) == "lower" else num(mm.group(1))
        assert compared > 0 and 0 < lost < 100 and -100 < change < 100, r
        rows.append([iso, compared, lost, change])
    assert [r[0] for r in rows] == sorted(r[0] for r in rows)
    out["slots_drop_days.csv"] = write_csv(
        d / "slots_drop_days.csv",
        ["day", "channels_compared", "lost_half_or_more_pct", "median_change_pct"], rows)

    t = table_by_header(k, ['Average viewers that day', 'Slots channels per day, September 2 to 21', 'Slots channels per day, October 11 to December 10', 'Other categories, September 2 to 21', 'Other categories, October 11 to December 10'])
    assert len(t["rows"]) == 4
    rows = [[r[0]] + [num(c) for c in r[1:]] for r in t["rows"]]
    assert all(isinstance(v, int) and v > 0 for r in rows for v in r[1:]), rows
    # the published totals are 2,367 and 2,273 slots channels a day; bands are rounded one by one
    assert abs(sum(r[1] for r in rows) - 2367) <= 2 and abs(sum(r[2] for r in rows) - 2273) <= 2, rows
    out["channels_by_viewer_band.csv"] = write_csv(
        d / "channels_by_viewer_band.csv",
        ["average_viewers_band", "slots_channels_per_day_sep_2_to_21", "slots_channels_per_day_oct_11_to_dec_10",
         "other_channels_per_day_sep_2_to_21", "other_channels_per_day_oct_11_to_dec_10"], rows)

    t = table_by_header(k, ['Week', 'Slots watch hours', 'Share of Kick watch time', 'Viewers per slots stream', 'Viewers per stream, other categories'])
    assert len(t["rows"]) == 14
    rows, prev_to = [], None
    for r in t["rows"]:
        lo, hi = date_span(r[0])
        span = (dt.date.fromisoformat(hi) - dt.date.fromisoformat(lo)).days + 1
        assert span == (6 if prev_to is None else 7), r
        if prev_to is not None:
            assert dt.date.fromisoformat(lo) == dt.date.fromisoformat(prev_to) + dt.timedelta(days=1), r
        prev_to = hi
        share = num(r[2])
        assert 0 < share < 100, r
        rows.append([r[0], lo, hi, num(r[1].replace(" million", "")), share, num(r[3]), num(r[4])])
    assert rows[0][1] == "2026-09-02" and rows[-1][2] == "2026-12-07"
    out["slots_share_by_week.csv"] = write_csv(
        d / "slots_share_by_week.csv",
        ["week", "week_from", "week_to", "slots_watch_hours_million", "share_of_kick_watch_time_pct",
         "viewers_per_slots_stream", "viewers_per_stream_other_categories_per_hour"], rows)
    return out


def build_iraq_telegram_one_month(d: Path) -> dict:
    """Views per post and subscribers of Iraqi Telegram channels a month into the block, 17 Nov to 17 Dec 2026 (published 18 Dec 2026)."""
    out = {}
    k = "iraq-telegram-block-2026-one-month"

    t = table_by_header(k, ['Group', 'Days 1 to 10 (Nov 17 to 26)', 'Days 11 to 20 (Nov 27 to Dec 6)', 'Days 21 to 30 (Dec 7 to 16)', 'Lost more than 20%, days 21 to 30', 'Channels, days 21 to 30'])
    assert len(t["rows"]) == 4
    rows = []
    for r in t["rows"]:
        d1, d2, d3, lost, n = num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5])
        assert all(-100 < v < 100 for v in (d1, d2, d3)) and 0 < lost < 100 and isinstance(n, int) and n > 0, r
        rows.append([r[0], d1, d2, d3, lost, n])
    out["window_comparison.csv"] = write_csv(
        d / "window_comparison.csv",
        ["group", "median_change_days_1_to_10_pct", "median_change_days_11_to_20_pct", "median_change_days_21_to_30_pct",
         "share_lost_more_than_20_pct_days_21_to_30", "channels_days_21_to_30"], rows)

    t = table_by_header(k, ['Week of the block', 'Days', 'Iraqi channels (average daily index)', 'Comparison channels (average daily index)'])
    assert len(t["rows"]) == 6
    rows, prev_to = [], None
    for r in t["rows"]:
        if ": " in r[0]:
            lo, hi = date_span(r[0].split(": ", 1)[1])
        else:
            mm = re.fullmatch(r"(\w+) (\d+) \(day after the extension\)", r[0])
            assert mm, r
            lo = hi = dt.date(2026, _MONTHS[mm.group(1)], int(mm.group(2))).isoformat()
        days = num(r[1])
        assert (dt.date.fromisoformat(hi) - dt.date.fromisoformat(lo)).days + 1 == days, r
        if prev_to is not None:
            assert dt.date.fromisoformat(lo) == dt.date.fromisoformat(prev_to) + dt.timedelta(days=1), r
        prev_to = hi
        iq, cmp_ = num(r[2]), num(r[3])
        assert 50 < iq < 120 and 50 < cmp_ < 120, r
        rows.append([r[0], lo, hi, days, iq, cmp_])
    assert rows[0][1] == "2026-11-17" and rows[-1][2] == "2026-12-17" and sum(r[3] for r in rows) == 31
    out["weekly_index.csv"] = write_csv(
        d / "weekly_index.csv",
        ["week_of_the_block", "week_from", "week_to", "days", "iraqi_channels_average_daily_index",
         "comparison_channels_average_daily_index"], rows)

    t = table_by_header(k, ['Group', 'Channels', 'Subscribers, Nov 15', 'Nov 26', 'Dec 6', 'Dec 16', 'Total change, Nov 15 to Dec 16', 'Median channel change'])
    assert len(t["rows"]) == 3
    rows = []
    for r in t["rows"]:
        n, s1, s2, s3, s4, tot, med = num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5]), num(r[6]), num(r[7])
        assert all(isinstance(v, int) and v > 0 for v in (n, s1, s2, s3, s4)), r
        assert abs((s4 - s1) / s1 * 100 - tot) <= 0.006, r
        rows.append([r[0], n, s1, s2, s3, s4, tot, med])
    out["subscribers.csv"] = write_csv(
        d / "subscribers.csv",
        ["group", "channels", "subscribers_nov_15", "subscribers_nov_26", "subscribers_dec_6", "subscribers_dec_16",
         "total_change_nov_15_to_dec_16_pct", "median_channel_change_pct"], rows)

    t = table_by_header(k, ['Posts per day', 'Iraqi, days 1 to 10', 'Iraqi, days 21 to 30', 'Iraqi channels', 'Comparison, days 21 to 30', 'Comparison channels'])
    assert len(t["rows"]) == 4
    rows = []
    for r in t["rows"]:
        a1, a2, n1, c2, n2 = num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5])
        assert isinstance(n1, int) and isinstance(n2, int) and n1 > 0 and n2 > 0, r
        rows.append([r[0], a1, a2, n1, c2, n2])
    out["by_posting_frequency.csv"] = write_csv(
        d / "by_posting_frequency.csv",
        ["posts_per_day", "iraqi_median_change_days_1_to_10_pct", "iraqi_median_change_days_21_to_30_pct", "iraqi_channels",
         "comparison_median_change_days_21_to_30_pct", "comparison_channels"], rows)
    return out


def build_gta_v_vs_vi(d: Path) -> dict:
    """GTA V against GTA VI on Kick and Twitch, 21 Oct to 21 Dec 2026 (published 22 Dec 2026)."""
    out = {}
    k = "gta-v-vs-gta-vi-kick-twitch-2026-12"
    mil = lambda s: float(re.fullmatch(r"(\d+\.\d+) million", s).group(1))
    spans = [("2026-10-21", "2026-11-17"), ("2026-11-18", "2026-11-24"), ("2026-11-25", "2026-11-30"), ("2026-12-01", "2026-12-10"), ("2026-12-17", "2026-12-21")]

    t = table_by_header(k, ['Period (2026)', 'GTA V, hours watched a day', 'GTA VI, hours watched a day', 'GTA V share of Kick', 'GTA VI share of Kick'])
    assert len(t["rows"]) == len(spans)
    rows = [[r[0], lo, hi, mil(r[1]), mil(r[2]), num(r[3]), num(r[4])] for r, (lo, hi) in zip(t["rows"], spans)]
    for r in rows:
        assert r[0].startswith(dt.date.fromisoformat(r[1]).strftime("%B ") + str(int(r[1][8:]))), r
    out["kick_periods.csv"] = write_csv(
        d / "kick_periods.csv",
        ["period", "date_from", "date_to", "gta_v_million_hours_per_day", "gta_vi_million_hours_per_day", "gta_v_share_of_kick_pct", "gta_vi_share_of_kick_pct"], rows)

    t = table_by_header(k, ['Day (2026)', 'GTA V, hours watched', 'GTA VI, hours watched'])
    rows = []
    for r in t["rows"]:
        mm = re.fullmatch(r"December (\d+)(?: \((.+)\))?", r[0])
        rows.append([f"2026-12-{int(mm.group(1)):02d}", mil(r[1]), mil(r[2]), mm.group(2) or ""])
    assert len(rows) == 8
    out["twitch_top_streams_daily.csv"] = write_csv(
        d / "twitch_top_streams_daily.csv", ["date", "gta_v_million_hours", "gta_vi_million_hours", "note"], rows)

    t = table_by_header(k, ['Channel language', 'GTA V a day, December 1 to 10', 'GTA VI a day, December 1 to 10', 'GTA V a day, December 17 to 21', 'GTA VI a day, December 17 to 21'])
    rows = [[r[0]] + [num(x) for x in r[1:]] for r in t["rows"]]
    assert len(rows) == 7 and all(isinstance(x, int) for r in rows for x in r[1:])
    out["kick_languages.csv"] = write_csv(
        d / "kick_languages.csv",
        ["channel_language", "gta_v_thousand_hours_per_day_dec_1_to_10", "gta_vi_thousand_hours_per_day_dec_1_to_10",
         "gta_v_thousand_hours_per_day_dec_17_to_21", "gta_vi_thousand_hours_per_day_dec_17_to_21"], rows)

    t = table_by_header(k, ['Kick channels', 'Channels', 'Live December 17 to 21', 'Had a GTA V day', 'Had a GTA VI day'])
    rows = [[r[0]] + [num(x) for x in r[1:]] for r in t["rows"]]
    assert len(rows) == 3
    out["kick_streamer_groups.csv"] = write_csv(
        d / "kick_streamer_groups.csv",
        ["group", "channels", "live_dec_17_to_21_pct", "had_gta_v_day_pct", "had_gta_vi_day_pct"], rows)
    return out


def build_christmas_2026(d: Path) -> dict:
    """Streaming on Christmas 2026 on Kick and Twitch, 17 to 28 Dec 2026 (published 29 Dec 2026)."""
    out = {}
    k = "christmas-2026-streaming-kick-twitch"
    mil = lambda s: float(re.fullmatch(r"(\d+\.\d+) million", s).group(1))
    pct = lambda s: float(re.fullmatch(r"([+-]?\d+\.\d)%", s).group(1))
    cnt = lambda s: int(s.replace(",", ""))

    t = table_by_header(k, ['Day (2026)', 'Kick, hours watched', 'Kick, against the week before', 'Twitch top streams, hours watched', 'Twitch, against the week before'])
    rows = [[f"2026-12-{int(r[0].split()[1]):02d}", mil(r[1]), pct(r[2]), mil(r[3]), pct(r[4])] for r in t["rows"]]
    assert len(rows) == 5
    out["watch_time_by_day.csv"] = write_csv(
        d / "watch_time_by_day.csv",
        ["date", "kick_million_hours", "kick_change_vs_week_before_pct", "twitch_top_streams_million_hours", "twitch_change_vs_week_before_pct"], rows)

    t = table_by_header(k, ['Platform and usual audience', 'Channels live on December 25', 'Median change in viewers', 'Ordinary Friday', 'Lost more than a fifth', 'Ordinary Friday'])
    rows = [r[0].split(", ", 1) + [cnt(r[1])] + [pct(x) for x in r[2:]] for r in t["rows"]]
    assert len(rows) == 6 and all(len(r) == 7 for r in rows)
    out["audience_of_live_channels.csv"] = write_csv(
        d / "audience_of_live_channels.csv",
        ["platform", "usual_audience", "channels_live_dec_25", "median_change_in_viewers_pct", "ordinary_friday_median_change_pct", "lost_more_than_a_fifth_pct", "ordinary_friday_lost_more_than_a_fifth_pct"], rows)

    t = table_by_header(k, ['Channel language', 'Regular channels', 'Live on December 24', 'Ordinary Thursday', 'Live on December 25', 'Ordinary Friday'])
    rows = [[r[0], cnt(r[1])] + [pct(x) for x in r[2:]] for r in t["rows"]]
    assert len(rows) == 11
    out["live_channels_by_language.csv"] = write_csv(
        d / "live_channels_by_language.csv",
        ["channel_language", "regular_channels", "live_dec_24_pct", "live_ordinary_thursday_pct", "live_dec_25_pct", "live_ordinary_friday_pct"], rows)

    t = table_by_header(k, ['Channel language', 'Emptiest hour on December 24', 'Live channels then', 'Emptiest hour from 10:00 to 17:59 on December 25', 'Live channels then'])
    rows = [[r[0], r[1], pct(r[2]), r[3], pct(r[4])] for r in t["rows"]]
    assert len(rows) == 4
    out["emptiest_hours_twitch.csv"] = write_csv(
        d / "emptiest_hours_twitch.csv",
        ["channel_language", "emptiest_hour_dec_24_cet", "live_channels_change_dec_24_pct", "emptiest_hour_dec_25_10_to_18_cet", "live_channels_change_dec_25_pct"], rows)
    return out


BUILDERS = {
    "social-follower-percentiles-2026-10": build_follower_percentiles,
    "kick-twitch-category-viewing-2026-09-26": build_kick_twitch_viewing,
    "kick-twitch-simulcasting-2026-09-28": build_simulcast,
    "telegram-subscriber-change-2026-08-to-10": build_telegram_change,
    "telegram-reach-benchmarks-2026-10": build_telegram_reach,
    "x-reach-per-follower-premium-2026": build_x_premium,
    "x-engagement-benchmarks-2026-10": build_x_engagement,
    "x-link-post-reach-2026-10": build_x_links,
    "x-account-sale-prices-2026-10": build_x_prices,
    "youtube-view-count-change-2026-10": build_youtube_views,
    "kick-twitch-simulcast-persistence-2026-10": build_simulcast_persistence,
    "streamer-awards-2026-nominees-kick-twitch": build_streamer_awards,
    "bluesky-election-night-2026-large-accounts": build_bluesky_election_night,
    "streamer-awards-2026-winners-watch-time": build_streamer_awards_winners,
    "iraq-telegram-block-2026-channel-views": build_iraq_telegram_block,
    "gta-vi-launch-kick-twitch-2026": build_gta_vi_launch,
    "game-awards-2026-nominees-kick-twitch": build_game_awards_nominees,
    "vevo-share-of-artist-youtube-channels-2026-12": build_vevo_share,
    "kick-slots-viewer-counts-2026-09-to-12": build_kick_slots,
    "iraq-telegram-block-2026-one-month": build_iraq_telegram_one_month,
    "gta-v-vs-gta-vi-kick-twitch-2026-12": build_gta_v_vs_vi,
    "christmas-2026-streaming-kick-twitch": build_christmas_2026,
}


# --------------------------------------------------------------------------
# checks against published numbers
# --------------------------------------------------------------------------

def rows_of(path: Path) -> list[dict]:
    return list(csv.DictReader(path.open(encoding="utf-8")))


def checks() -> list[str]:
    bad = []

    def expect(name, got, want, tol=0.0):
        ok = abs(float(got) - float(want)) <= tol if isinstance(want, (int, float)) else got == want
        if not ok:
            bad.append(f"{name}: got {got}, published {want}")

    fp = {(r["platform"], r["percentile"]): int(r["value"])
          for r in rows_of(OUT / "social-follower-percentiles-2026-10" / "follower_percentiles.csv")}
    expect("X median followers", fp[("x", "50")], 490)
    expect("X top 5% starts", fp[("x", "95")], 14177)
    expect("X top 1% starts", fp[("x", "99")], 76100)
    expect("Bluesky median", fp[("bluesky", "50")], 133)
    expect("Bluesky p99", fp[("bluesky", "99")], 9405)
    expect("Telegram median", fp[("telegram", "50")], 51)
    expect("TikTok median", fp[("tiktok", "50")], 5738)
    expect("YouTube median", fp[("youtube", "50")], 63500)
    expect("Kick median", fp[("kick", "50")], 8)

    cv = rows_of(OUT / "kick-twitch-category-viewing-2026-09-26" / "category_viewing_share.csv")
    def gsum(platform, period):
        return round(sum(float(r["share_of_viewing_pct"]) for r in cv
                         if r["platform"] == platform and r["period"] == period and r["is_gambling"] == "true"), 2)
    expect("Kick gambling share, week", gsum("kick", "week"), 7.20, 0.01)
    expect("Twitch gambling share, week", gsum("twitch", "week"), 1.70, 0.01)
    expect("Kick gambling share, Oct 1", round(gsum("kick", "2026-10-01"), 1), 8.7, 0.01)
    expect("Kick gambling share, Oct 2", round(gsum("kick", "2026-10-02"), 1), 5.9, 0.01)
    jc = next(r for r in cv if r["platform"] == "kick" and r["period"] == "week" and r["category"] == "just-chatting")
    expect("Kick Just Chatting channels", int(jc["channels"]), 64561)
    for platform in ("kick", "twitch"):
        tot = sum(float(r["share_of_viewing_pct"]) for r in cv if r["platform"] == platform and r["period"] == "week")
        expect(f"{platform} week shares add up", round(tot, 0), 100, 1)

    sm = {r["measure"]: r["value"] for r in rows_of(OUT / "kick-twitch-simulcasting-2026-09-28" / "summary.csv")}
    expect("simulcasters", int(sm["simulcasters"]), 5063)
    expect("Kick share of combined viewers", round(float(sm["kick_share_of_combined_viewers"]), 1), 16.7, 0.01)
    expect("median Kick share", float(sm["median_streamer_kick_share"]), 21.7, 0.01)

    tc = {r["category"]: r for r in rows_of(OUT / "telegram-subscriber-change-2026-08-to-10" / "subscriber_change_by_category.csv")}
    expect("crypto channels", int(tc["Crypto"]["channels"]), 814)
    expect("crypto lost share", float(tc["Crypto"]["lost_subscribers_pct"]), 85.6, 0.01)
    expect("all channels", int(tc["All channels"]["channels"]), 14874)

    # The crypto article quotes the Telegram benchmark; both must agree.
    tr = {r["band"]: r for r in rows_of(OUT / "telegram-reach-benchmarks-2026-10" / "reach_by_size.csv")}
    expect("Telegram 1k-5k median reach", round(float(tr["1k-5k"]["median_reach_pct"]), 1), 27.5, 0.01)
    expect("Telegram 500k+ median reach", round(float(tr["500k+"]["median_reach_pct"]), 1), 3.1, 0.01)
    expect("Telegram channels measured", int(tr["all"]["channels"]), 139115)
    art = table("crypto-telegram", "Subscribers")
    band_by_label = {"1,000 to 5,000": "1k-5k", "5,000 to 20,000": "5k-20k", "20,000 to 100,000": "20k-100k",
                     "100,000 to 500,000": "100k-500k", "500,000 and up": "500k+"}
    for r in art["rows"]:
        if r[0] in band_by_label:
            k = band_by_label[r[0]]
            expect(f"article vs benchmark channels {k}", int(tr[k]["channels"]), num(r[1]))
            expect(f"article vs benchmark median {k}", round(float(tr[k]["median_reach_pct"]), 1), num(r[2]), 0.01)
    niche = {r["niche"]: r for r in rows_of(OUT / "telegram-reach-benchmarks-2026-10" / "reach_by_niche.csv")}
    for r in table("crypto-telegram", "Category (5k to 100k subscribers)")["rows"]:
        k = r[0].lower()
        expect(f"article vs benchmark niche {k}", round(float(niche[k]["median_reach_pct"]), 1), num(r[2]), 0.01)

    xb = {r["follower_band"]: r for r in rows_of(OUT / "x-reach-per-follower-premium-2026" / "reach_by_follower_band.csv")}
    expect("X 1M+ views per follower", float(xb["Over 1 million"]["views_per_follower_pct"]), 1.20, 0.001)
    expect("X sample", sum(int(r["accounts"]) for r in xb.values()), 60892)

    xl = {r["post_type"]: r for r in rows_of(OUT / "x-link-post-reach-2026-10" / "link_gap_overall.csv")}
    expect("X link gap, text posts", float(xl["Text only"]["views_change_pct"]), -10.4, 0.001)
    expect("X link gap, text accounts", int(xl["Text only"]["accounts"]), 18341)
    expect("X link gap, media posts", float(xl["With image or video"]["views_change_pct"]), -7.3, 0.001)
    xlb = {r["follower_band"]: r for r in rows_of(OUT / "x-link-post-reach-2026-10" / "link_gap_by_follower_band.csv")}
    expect("X link gap, 1M+ text", float(xlb["1 million and over"]["text_views_change_pct"]), -30.4, 0.001)
    expect("X link gap, under 1K text", float(xlb["Under 1,000"]["text_views_change_pct"]), 16.6, 0.001)
    xlc = {r["account_category"]: r for r in rows_of(OUT / "x-link-post-reach-2026-10" / "link_gap_by_category.csv")}
    expect("X link gap, news text", float(xlc["News"]["text_views_change_pct"]), -29.7, 0.001)
    xle = {r["measure"]: r for r in rows_of(OUT / "x-link-post-reach-2026-10" / "engagement_per_view_change.csv")}
    expect("X link likes per view, text", float(xle["Likes per view"]["text_change_pct"]), -47.8, 0.001)

    xs = {r["follower_band"]: r for r in rows_of(OUT / "x-account-sale-prices-2026-10" / "sale_prices_by_follower_band.csv")}
    expect("X sales, total", sum(int(r["sales"]) for r in xs.values()), 187)
    expect("X sales, 1K to 2.5K median", float(xs["1K to 2.5K"]["median_usd"]), 60, 0.001)
    expect("X sales, 10K to 20K median", float(xs["10K to 20K"]["median_usd"]), 120, 0.001)
    expect("X sales, per 1K at 20K and up", float(xs["20K and up"]["median_usd_per_1000_followers"]), 6.93, 0.001)
    xd = {r["follower_band"]: r for r in rows_of(OUT / "x-account-sale-prices-2026-10" / "discount_vs_asking_price.csv")}
    expect("X sales below ask, 10K to 20K", float(xd["10K to 20K"]["closed_below_ask_pct"]), 60.9, 0.001)
    xb2 = {r["sale_price"]: r for r in rows_of(OUT / "x-account-sale-prices-2026-10" / "sales_by_price_bracket.csv")}
    expect("X sales $500 and up", int(xb2["$500 and up"]["sales"]), 5)

    yc = {r["comparison"]: r for r in rows_of(OUT / "youtube-view-count-change-2026-10" / "comparisons.csv")}
    expect("YouTube views, channels", int(yc["Across the change"]["channels"]), 3565)
    expect("YouTube views, median across the change", float(yc["Across the change"]["median_change_pct"]), 12.5, 0.001)
    expect("YouTube views, total across the change", float(yc["Across the change"]["total_change_pct"]), -8.3, 0.001)
    expect("YouTube views, before the change 14 days", float(yc["Before the change, 14 days"]["median_change_pct"]), -3.5, 0.001)
    expect("YouTube views, before the change longer", float(yc["Before the change, longer"]["median_change_pct"]), 2.1, 0.001)
    ys = {r["subscribers_on_2026_08_24"]: r for r in rows_of(OUT / "youtube-view-count-change-2026-10" / "change_by_subscribers.csv")}
    expect("YouTube views, 10M and up", float(ys["10 million and up"]["median_change_pct"]), 6.7, 0.001)
    expect("YouTube views, under 3M", float(ys["under 3 million"]["median_change_pct"]), 16.8, 0.001)

    sp_w = {r["weeks_simulcasting_of_4"]: r for r in rows_of(OUT / "kick-twitch-simulcast-persistence-2026-10" / "weeks_simulcasting.csv")}
    expect("Simulcast persistence, one week only", float(sp_w["1"]["share_of_streamers_pct"]), 49.3, 0.001)
    expect("Simulcast persistence, all four weeks", float(sp_w["4"]["share_of_streamers_pct"]), 15.4, 0.001)
    expect("Simulcast persistence, all four weeks viewing", float(sp_w["4"]["share_of_simulcast_viewing_pct"]), 71.8, 0.001)
    sp_s = rows_of(OUT / "kick-twitch-simulcast-persistence-2026-10" / "weekly_series.csv")
    expect("Simulcast persistence, simulcasters Oct 20 to 26", int(sp_s[-1]["simulcasters"]), 5055)
    sp_g = {r["group"]: r for r in rows_of(OUT / "kick-twitch-simulcast-persistence-2026-10" / "persistence_by_group.csv")}
    expect("Simulcast persistence, under 2 hours", float(sp_g["Simulcast under 2 hours in the week"]["simulcast_again_next_week_pct"]), 35.2, 0.001)

    sa_p = {r["where_streamed"]: r for r in rows_of(OUT / "streamer-awards-2026-nominees-kick-twitch" / "nominees_by_platform.csv")}
    expect("Streamer Awards, Twitch only nominees", int(sa_p["Twitch only"]["nominees"]), 88)
    sa_b = rows_of(OUT / "streamer-awards-2026-nominees-kick-twitch" / "kick_share_benchmark.csv")
    expect("Streamer Awards, nominees Kick share", float(sa_b[-1]["kick_share_of_watch_time_english_pct"]), 4.5, 0.001)
    expect("Streamer Awards, top 1,000 English Kick share", float(sa_b[2]["kick_share_of_watch_time_english_pct"]), 21.9, 0.001)

    be_d = {r["day_utc"]: r for r in rows_of(OUT / "bluesky-election-night-2026-large-accounts" / "daily_posts.csv")}
    expect("Bluesky election night, peak day posts", int(be_d["2026-11-04"]["posts"]), 266963)
    expect("Bluesky election night, peak day rise", float(be_d["2026-11-04"]["difference_pct"]), 59.5, 0.001)
    expect("Bluesky election night, Nov 8 rise", float(be_d["2026-11-08"]["difference_pct"]), 5.4, 0.001)
    be_l = {r["profile_language"]: r for r in rows_of(OUT / "bluesky-election-night-2026-large-accounts" / "by_language.csv")}
    expect("Bluesky election night, English peak day rise", float(be_l["English"]["peak_day_pct"]), 63.6, 0.001)

    sw_r = rows_of(OUT / "streamer-awards-2026-winners-watch-time" / "ranking_measures.csv")
    expect("Streamer Awards winners, top-watched nominee won", int(sw_r[0]["categories_won_by_top_ranked"]), 6)
    expect("Streamer Awards winners, categories", int(sw_r[0]["categories"]), 28)
    sw_f = {r["group"]: r for r in rows_of(OUT / "streamer-awards-2026-winners-watch-time" / "follower_growth.csv")}
    expect("Streamer Awards winners, winners' follower growth after", float(sw_f["Won an award"]["median_growth_nov_12_to_16_pct"]), 0.24, 0.001)
    expect("Streamer Awards winners, category rows", len(rows_of(OUT / "streamer-awards-2026-winners-watch-time" / "category_results.csv")), 28)

    iq_g = {r["group"]: r for r in rows_of(OUT / "iraq-telegram-block-2026-channel-views" / "group_comparison.csv")}
    expect("Iraq Telegram block, Iraqi median change", float(iq_g["Iraqi channels"]["median_change_views_per_post_pct"]), -21.0, 0.001)
    expect("Iraq Telegram block, comparison median change", float(iq_g["Both comparison groups"]["median_change_views_per_post_pct"]), 0.9, 0.001)
    expect("Iraq Telegram block, Iraqi channels compared", int(iq_g["Iraqi channels"]["channels"]), 129)
    iq_d = {r["day_utc"]: r for r in rows_of(OUT / "iraq-telegram-block-2026-channel-views" / "daily_index.csv")}
    expect("Iraq Telegram block, index on 20 Nov", float(iq_d["2026-11-20"]["iraqi_channels_index"]), 74.6, 0.001)
    expect("Iraq Telegram block, daily rows", len(iq_d), 14)
    expect("Iraq Telegram block, publication-day rows", len(rows_of(OUT / "iraq-telegram-block-2026-channel-views" / "posts_by_publication_day.csv")), 13)

    gv_d = {r["day_utc"]: r for r in rows_of(OUT / "gta-vi-launch-kick-twitch-2026" / "kick_daily.csv")}
    expect("GTA VI launch, daily rows", len(gv_d), 14)
    expect("GTA VI launch, Kick share on 19 Nov", float(gv_d["2026-11-19"]["gta_vi_share_pct"]), 66.4, 0.001)
    expect("GTA VI launch, channels on 19 Nov", int(gv_d["2026-11-19"]["channels_mainly_streaming_gta_vi"]), 30434)
    expect("GTA VI launch, Kick share on 30 Nov", float(gv_d["2026-11-30"]["gta_vi_share_pct"]), 13.2, 0.001)
    gv_p = {r["period"]: r for r in rows_of(OUT / "gta-vi-launch-kick-twitch-2026" / "kick_periods.csv")}
    expect("GTA VI launch, launch week share", float(gv_p["launch_week"]["gta_vi_share_pct"]), 46.4, 0.001)
    expect("GTA VI launch, Kick launch week change", float(gv_p["launch_week"]["kick_change_vs_before_pct"]), 35.3, 0.001)
    expect("GTA VI launch, Kick week two change", float(gv_p["week_two"]["kick_change_vs_before_pct"]), 7.6, 0.001)
    expect("GTA VI launch, GTA V launch week change", float(gv_p["launch_week"]["gta_v_change_vs_before_pct"]), -31.3, 0.001)
    gv_r = rows_of(OUT / "gta-vi-launch-kick-twitch-2026" / "kick_gta5_regulars.csv")
    expect("GTA VI launch, regulars rows", len(gv_r), 4)
    expect("GTA VI launch, regulars tried GTA VI in week 1", float(gv_r[0]["streamed_gta_vi_any_day_pct"]), 24.9, 0.001)
    expect("GTA VI launch, regulars tried GTA VI in week 2", float(gv_r[1]["streamed_gta_vi_any_day_pct"]), 17.2, 0.001)
    gv_t = {r["period"]: r for r in rows_of(OUT / "gta-vi-launch-kick-twitch-2026" / "twitch_top_streams_periods.csv")}
    expect("GTA VI launch, Twitch GTA V week two change", float(gv_t["week_two"]["gta_v_change_vs_before_pct"]), -67.2, 0.001)

    ga_w = {r["nominee"]: r for r in rows_of(OUT / "game-awards-2026-nominees-kick-twitch" / "nominees_week_dec1_7.csv")}
    expect("Game Awards nominees, week rows", len(ga_w), 6)
    expect("Game Awards nominees, GTA VI Kick hours", int(ga_w["Grand Theft Auto VI"]["kick_watch_hours"]), 13304504)
    expect("Game Awards nominees, GTA VI Kick share", float(ga_w["Grand Theft Auto VI"]["kick_share_of_six_pct"]), 98.3, 0.05)
    expect("Game Awards nominees, GTA VI Twitch share", float(ga_w["Grand Theft Auto VI"]["twitch_share_of_six_pct"]), 90.6, 0.05)
    expect("Game Awards nominees, Control Resonant Kick hours", int(ga_w["Control Resonant"]["kick_watch_hours"]), 1126)
    ga_l = {r["nominee"]: r for r in rows_of(OUT / "game-awards-2026-nominees-kick-twitch" / "nominees_14_weeks.csv")}
    expect("Game Awards nominees, 14-week rows", len(ga_l), 6)
    expect("Game Awards nominees, GTA VI 14-week Twitch share", float(ga_l["Grand Theft Auto VI"]["twitch_share_of_six_pct"]), 83.9, 0.001)
    expect("Game Awards nominees, GTA VI Kick channels", int(ga_l["Grand Theft Auto VI"]["kick_channels_main_game_on_any_day"]), 64275)
    expect("Game Awards nominees, GTA VI biggest Twitch day", ga_l["Grand Theft Auto VI"]["twitch_biggest_day_utc"], "2026-11-18")
    ga_i = {r["nominee"]: r for r in rows_of(OUT / "game-awards-2026-nominees-kick-twitch" / "best_independent_game_nominees.csv")}
    expect("Game Awards nominees, indie rows", len(ga_i), 5)
    expect("Game Awards nominees, Big Walk Kick hours", int(ga_i["Big Walk"]["kick_hours"]), 47224)
    expect("Game Awards nominees, Mewgenics not in Twitch sample", ga_i["Mewgenics"]["twitch_top_streams_hours"], "")

    vs = {r["artist_channel_size"]: r for r in rows_of(OUT / "vevo-share-of-artist-youtube-channels-2026-12" / "vevo_share_by_artist_channel_size.csv")}
    expect("Vevo share, size rows", len(vs), 4)
    expect("Vevo share, artists in the four groups", sum(int(r["artists"]) for r in vs.values()), 126)
    expect("Vevo share, 5 billion+ channel views", float(vs["5 billion views or more"]["channel_views_billion"]), 241.5, 0.001)
    expect("Vevo share, 5 billion+ Vevo-hosted share", float(vs["5 billion views or more"]["vevo_hosted_pct"]), 69.4, 0.001)
    expect("Vevo share, under 100 million own uploads share", float(vs["Under 100 million"]["own_uploads_pct"]), 25.8, 0.001)
    expect("Vevo share, 1 to 5 billion median artist", float(vs["1 to 5 billion"]["median_artist_vevo_share_pct"]), 72.0, 0.001)
    vy = {int(r["year_published"]): r for r in rows_of(OUT / "vevo-share-of-artist-youtube-channels-2026-12" / "vevo_share_of_uploads_by_year.csv")}
    expect("Vevo share, year rows", len(vy), 10)
    expect("Vevo share, 2017 peak share", float(vy[2017]["vevo_share_pct"]), 63.9, 0.001)
    expect("Vevo share, 2017 artists with a Vevo-hosted upload", int(vy[2017]["artists_with_vevo_hosted_upload"]), 119)
    expect("Vevo share, 2019 Vevo-hosted videos", int(vy[2019]["hosted_on_vevo_channel"]), 760)
    expect("Vevo share, 2026 videos added", int(vy[2026]["videos_added"]), 4113)
    expect("Vevo share, 2026 Vevo share", float(vy[2026]["vevo_share_pct"]), 9.6, 0.001)

    sp = rows_of(OUT / "kick-slots-viewer-counts-2026-09-to-12" / "slots_by_period.csv")
    expect("Kick slots, period rows", len(sp), 5)
    expect("Kick slots, share Sep 10 to 15", float(sp[1]["share_of_kick_watch_time_pct"]), 14.9, 0.001)
    expect("Kick slots, share Oct 11 to Dec 10", float(sp[4]["share_of_kick_watch_time_pct"]), 4.8, 0.001)
    expect("Kick slots, watch hours a day Oct 11 to Dec 10", float(sp[4]["slots_watch_hours_per_day_million"]), 0.94, 0.001)
    expect("Kick slots, viewers per slots stream Oct 11 to Dec 10", int(sp[4]["viewers_per_slots_stream"]), 229)
    # Sep 2 to 21 is 8 + 6 + 6 days: published 2.66 million hours a day
    sep = (8 * float(sp[0]["slots_watch_hours_per_day_million"]) + 6 * float(sp[1]["slots_watch_hours_per_day_million"])
           + 6 * float(sp[2]["slots_watch_hours_per_day_million"])) / 20
    expect("Kick slots, Sep 2 to 21 watch hours a day (weighted)", round(sep, 2), 2.66, 0.011)
    sd = {r["day"]: r for r in rows_of(OUT / "kick-slots-viewer-counts-2026-09-to-12" / "slots_drop_days.csv")}
    expect("Kick slots, drop day rows", len(sd), 4)
    expect("Kick slots, Sep 28 lost half or more", float(sd["2026-09-28"]["lost_half_or_more_pct"]), 49.6, 0.001)
    expect("Kick slots, Oct 11 median change", float(sd["2026-10-11"]["median_change_pct"]), -35.7, 0.001)
    expect("Kick slots, Sep 16 channels compared", int(sd["2026-09-16"]["channels_compared"]), 1431)
    sb = {r["average_viewers_band"]: r for r in rows_of(OUT / "kick-slots-viewer-counts-2026-09-to-12" / "channels_by_viewer_band.csv")}
    expect("Kick slots, band rows", len(sb), 4)
    expect("Kick slots, 1,000+ channels before", int(sb["1,000 or more"]["slots_channels_per_day_sep_2_to_21"]), 334)
    expect("Kick slots, 1,000+ channels after", int(sb["1,000 or more"]["slots_channels_per_day_oct_11_to_dec_10"]), 81)
    expect("Kick slots, other categories 1,000+ after", int(sb["1,000 or more"]["other_channels_per_day_oct_11_to_dec_10"]), 524)
    sw = rows_of(OUT / "kick-slots-viewer-counts-2026-09-to-12" / "slots_share_by_week.csv")
    expect("Kick slots, week rows", len(sw), 14)
    expect("Kick slots, highest week share", max(float(r["share_of_kick_watch_time_pct"]) for r in sw), 13.8, 0.001)
    expect("Kick slots, lowest week share", min(float(r["share_of_kick_watch_time_pct"]) for r in sw), 3.2, 0.001)
    expect("Kick slots, last week watch hours", float(sw[-1]["slots_watch_hours_million"]), 9.99, 0.001)

    iw = {r["group"]: r for r in rows_of(OUT / "iraq-telegram-block-2026-one-month" / "window_comparison.csv")}
    expect("Iraq Telegram one month, window rows", len(iw), 4)
    expect("Iraq Telegram one month, Iraqi days 1 to 10", float(iw["Iraqi channels"]["median_change_days_1_to_10_pct"]), -23.7, 0.001)
    expect("Iraq Telegram one month, Iraqi days 21 to 30", float(iw["Iraqi channels"]["median_change_days_21_to_30_pct"]), -17.6, 0.001)
    expect("Iraq Telegram one month, comparison days 21 to 30", float(iw["Both comparison groups"]["median_change_days_21_to_30_pct"]), -1.6, 0.001)
    expect("Iraq Telegram one month, Iraqi lost more than 20%", float(iw["Iraqi channels"]["share_lost_more_than_20_pct_days_21_to_30"]), 44.9, 0.001)
    expect("Iraq Telegram one month, comparison channels", int(iw["Both comparison groups"]["channels_days_21_to_30"]), 1344)
    iwk = rows_of(OUT / "iraq-telegram-block-2026-one-month" / "weekly_index.csv")
    expect("Iraq Telegram one month, weekly rows", len(iwk), 6)
    expect("Iraq Telegram one month, days covered", sum(int(r["days"]) for r in iwk), 31)
    expect("Iraq Telegram one month, index on 17 Dec", float(iwk[-1]["iraqi_channels_average_daily_index"]), 78.8, 0.001)
    isb = {r["group"]: r for r in rows_of(OUT / "iraq-telegram-block-2026-one-month" / "subscribers.csv")}
    expect("Iraq Telegram one month, subscriber rows", len(isb), 3)
    expect("Iraq Telegram one month, Iraqi channels with subscriber counts", int(isb["Iraqi channels"]["channels"]), 106)
    expect("Iraq Telegram one month, Iraqi subscribers Nov 15", int(isb["Iraqi channels"]["subscribers_nov_15"]), 32651467)
    expect("Iraq Telegram one month, Iraqi subscribers Dec 16", int(isb["Iraqi channels"]["subscribers_dec_16"]), 32475245)
    expect("Iraq Telegram one month, Iraqi median channel change", float(isb["Iraqi channels"]["median_channel_change_pct"]), -0.52, 0.001)
    ifq = rows_of(OUT / "iraq-telegram-block-2026-one-month" / "by_posting_frequency.csv")
    expect("Iraq Telegram one month, posting frequency rows", len(ifq), 4)
    expect("Iraq Telegram one month, Iraqi channels in the bands", sum(int(r["iraqi_channels"]) for r in ifq), 125)
    expect("Iraq Telegram one month, rarely posting Iraqi days 21 to 30", float(ifq[0]["iraqi_median_change_days_21_to_30_pct"]), 4.3, 0.001)

    gv = rows_of(OUT / "gta-v-vs-gta-vi-kick-twitch-2026-12" / "kick_periods.csv")
    expect("GTA V vs GTA VI, period rows", len(gv), 5)
    expect("GTA V vs GTA VI, GTA V hours a day 17 to 21 Dec", float(gv[-1]["gta_v_million_hours_per_day"]), 2.99, 0.001)
    expect("GTA V vs GTA VI, GTA VI hours a day 17 to 21 Dec", float(gv[-1]["gta_vi_million_hours_per_day"]), 1.37, 0.001)
    expect("GTA V vs GTA VI, GTA V share 17 to 21 Dec", float(gv[-1]["gta_v_share_of_kick_pct"]), 11.7, 0.001)
    gt = {r["date"]: r for r in rows_of(OUT / "gta-v-vs-gta-vi-kick-twitch-2026-12" / "twitch_top_streams_daily.csv")}
    expect("GTA V vs GTA VI, Twitch days", len(gt), 8)
    expect("GTA V vs GTA VI, Twitch GTA V 13 Dec", float(gt["2026-12-13"]["gta_v_million_hours"]), 1.83, 0.001)
    gl = rows_of(OUT / "gta-v-vs-gta-vi-kick-twitch-2026-12" / "kick_languages.csv")
    expect("GTA V vs GTA VI, languages where GTA V leads 17 to 21 Dec", sum(int(r["gta_v_thousand_hours_per_day_dec_17_to_21"]) > int(r["gta_vi_thousand_hours_per_day_dec_17_to_21"]) for r in gl), 7)
    gs = rows_of(OUT / "gta-v-vs-gta-vi-kick-twitch-2026-12" / "kick_streamer_groups.csv")
    expect("GTA V vs GTA VI, launch week GTA VI channels", int(gs[0]["channels"]), 50987)
    expect("GTA V vs GTA VI, launch week channels with a GTA VI day", float(gs[0]["had_gta_vi_day_pct"]), 14.6, 0.001)

    cw = {r["date"]: r for r in rows_of(OUT / "christmas-2026-streaming-kick-twitch" / "watch_time_by_day.csv")}
    expect("Christmas 2026, days", len(cw), 5)
    expect("Christmas 2026, Kick change 25 Dec", float(cw["2026-12-25"]["kick_change_vs_week_before_pct"]), -19.6, 0.001)
    expect("Christmas 2026, Twitch change 25 Dec", float(cw["2026-12-25"]["twitch_change_vs_week_before_pct"]), -22.0, 0.001)
    ca = rows_of(OUT / "christmas-2026-streaming-kick-twitch" / "audience_of_live_channels.csv")
    expect("Christmas 2026, Twitch 1,000+ median change", float(ca[-1]["median_change_in_viewers_pct"]), 6.2, 0.001)
    cl = {r["channel_language"]: r for r in rows_of(OUT / "christmas-2026-streaming-kick-twitch" / "live_channels_by_language.csv")}
    expect("Christmas 2026, languages", len(cl), 11)
    expect("Christmas 2026, Italian channels live 25 Dec", float(cl["Italian"]["live_dec_25_pct"]), 40.1, 0.001)
    ch = {r["channel_language"]: r for r in rows_of(OUT / "christmas-2026-streaming-kick-twitch" / "emptiest_hours_twitch.csv")}
    expect("Christmas 2026, Polish low 24 Dec", float(ch["Polish"]["live_channels_change_dec_24_pct"]), -75.3, 0.001)

    xp = rows_of(OUT / "x-engagement-benchmarks-2026-10" / "engagement_rate_percentiles.csv")
    if int(xp[0]["accounts"]) != 152187:
        log(f"  note: the X benchmark page now measures {xp[0]['accounts']} accounts; "
            "update the X engagement summary in spec.py")
    return bad


# --------------------------------------------------------------------------
# documents
# --------------------------------------------------------------------------

def limits_of(ds: dict) -> list[str]:
    common = spec.COMMON_LIMITS if ds.get("crawler", True) else spec.COMMON_LIMITS[1:]
    return ds["limits"] + common


def size_category(n: int) -> str:
    return "n<1K" if n < 1000 else "1K<n<10K" if n < 10_000 else "10K<n<100K"


def readme_body(ds: dict, counts: dict) -> str:
    L = [f"# {ds['title']}", "", ds["summary"], "",
         f"**Measured:** {ds['measured']}  ",
         f"**Publisher:** PlayerSells ({SITE})  ",
         f"**License:** [{spec.LICENSE_NAME}]({spec.LICENSE_URL})  ",
         f"**Attribution:** {spec.ATTRIBUTION}", "",
         "## Where the numbers are published", ""]
    L += [f"- [{name}]({url})" for name, url in ds["method_urls"]]
    L += ["", "## Files", ""]
    for f in ds["files"]:
        L += [f"### `{f['name']}` ({counts[f['name']]:,} rows)", "", f["description"], "",
              "| Column | Type | Description |", "|---|---|---|"]
        L += [f"| `{c}` | {t} | {desc} |" for c, t, desc in f["columns"]]
        L.append("")
    L += ["## How it was measured", ""] + [f"{p}\n" for p in ds["method"]]
    L += ["## Limitations", ""] + [f"- {x}" for x in limits_of(ds)]
    L += ["", "## How to cite", "",
          f"PlayerSells (2026). *{ds['title']}*. {ds['method_urls'][0][1]}. Licensed under {spec.LICENSE_NAME}.", "",
          f"When you reuse these numbers, credit \"{spec.ATTRIBUTION}\" with a link.", "",
          "Rebuild from source: `python build.py --refresh` in the repository root.", ""]
    return "\n".join(L)


def hf_card(ds: dict, counts: dict) -> str:
    total = sum(counts.values())
    y = ["---", "license: cc-by-4.0", f"pretty_name: \"{ds['title']}\"", "language:", "- en", "tags:"]
    y += [f"- {k.replace(' ', '-')}" for k in ds["keywords"]]
    y += ["size_categories:", f"- {size_category(total)}", "configs:"]
    for i, f in enumerate(ds["files"]):
        y += [f"- config_name: {f['name'][:-4]}", f"  data_files: \"{f['name']}\""]
        if i == 0:
            y.append("  default: true")
    y += ["---", ""]
    return "\n".join(y) + readme_body(ds, counts)


def kaggle_meta(ds: dict) -> dict:
    type_map = {"string": "string", "integer": "integer", "number": "number", "boolean": "boolean", "date": "datetime"}
    desc = (ds["summary"] + "\n\n" + "\n\n".join(ds["method"]) + "\n\nLimitations:\n"
            + "\n".join(f"- {x}" for x in limits_of(ds))
            + "\n\nPublished at " + ", ".join(u for _, u in ds["method_urls"])
            + f"\n\n{spec.ATTRIBUTION}. License {spec.LICENSE_NAME}.")
    return {
        "title": ds["kaggle_title"],
        "subtitle": ds["subtitle"],
        "id": f"{KAGGLE_OWNER}/{ds['slug']}",
        "licenses": [{"name": "CC-BY-4.0"}],
        "keywords": ds["keywords"],
        "description": desc,
        "resources": [
            {"path": f["name"], "description": f["description"],
             "schema": {"fields": [{"name": c, "type": type_map[t], "description": dsc}
                                   for c, t, dsc in f["columns"]]}}
            for f in ds["files"]
        ],
    }


def check_text(ds: dict) -> list[str]:
    blob = json.dumps(ds, ensure_ascii=False)
    return [f"{ds['slug']}: contains a dash character {ch!r}" for ch in ("\u2014", "\u2013") if ch in blob]


def stage(slug: str, ds: dict) -> None:
    for target in ("hf", "kaggle"):
        dst = DIST / target / slug
        if dst.exists():
            shutil.rmtree(dst)
        dst.mkdir(parents=True)
        for f in ds["files"]:
            shutil.copy2(OUT / slug / f["name"], dst / f["name"])
        if target == "hf":
            shutil.copy2(HF / slug / "README.md", dst / "README.md")
        else:
            shutil.copy2(OUT / slug / "dataset-metadata.json", dst / "dataset-metadata.json")
            shutil.copy2(OUT / slug / "README.md", dst / "README.md")


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--refresh", action="store_true", help="re-read the sources before building")
    ap.add_argument("--stage", action="store_true", help="assemble dist/hf and dist/kaggle upload folders")
    args = ap.parse_args()

    if args.refresh:
        refresh()

    problems = []
    index = []
    for ds in spec.DATASETS:
        slug = ds["slug"]
        d = OUT / slug
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}(/\d{4}-\d{2}-\d{2})?", ds.get("temporal_coverage", "")):
            raise SystemExit(f"{slug}: spec needs temporal_coverage as an ISO date or date/date interval")
        counts = BUILDERS[slug](d)
        names = [f["name"] for f in ds["files"]]
        assert sorted(counts) == sorted(names), (slug, sorted(counts), names)
        (d / "README.md").write_text(readme_body(ds, counts), encoding="utf-8")
        (HF / slug).mkdir(parents=True, exist_ok=True)
        (HF / slug / "README.md").write_text(hf_card(ds, counts), encoding="utf-8")
        write_json(d / "dataset-metadata.json", kaggle_meta(ds))
        problems += check_text(ds)
        index.append((ds, counts))
        log(f"built {slug}: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
        if args.stage:
            stage(slug, ds)

    # datasets.json is also read by https://playersells.com/open-data, which turns
    # each entry into schema.org Dataset markup, so keep these fields filled.
    write_json(ROOT / "datasets.json", [
        {"slug": ds["slug"], "title": ds["title"], "summary": ds["summary"], "measured": ds["measured"],
         "temporal_coverage": ds["temporal_coverage"], "keywords": ds["keywords"],
         "files": {k: v for k, v in c.items()}, "published_at": [u for _, u in ds["method_urls"]],
         "cite": {"title": ds["title"], "url": ds["method_urls"][0][1]}}
        for ds, c in index])

    problems += checks()
    if problems:
        log("\nCHECKS FAILED:")
        for p in problems:
            log("  - " + p)
        return 1
    log("\nall checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

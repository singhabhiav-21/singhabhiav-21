#!/usr/bin/env python3
"""Collect daily visitor numbers into stats/ and draw docs/visitors.svg.

Sources
- GoatCounter: website visits (every path except PROFILE_PATH) and GitHub
  profile views (the tracking pixel in README.md reports PROFILE_PATH).
- GitHub traffic API (optional): views of this repository's pages. GitHub only
  keeps 14 days, so collecting it daily builds a longer history.

Environment
- GOATCOUNTER_CODE   site code, e.g. "singh-abhinav" (default below)
- GOATCOUNTER_TOKEN  GoatCounter API token with "Read statistics" permission
- TRAFFIC_TOKEN      optional GitHub token with Administration: read on this repo
- GITHUB_REPOSITORY  owner/repo (set automatically in GitHub Actions)

Missing tokens are skipped with a warning, so the script never fails a run
just because a source isn't configured yet. Standard library only.
"""
import csv
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "stats", "visitors.csv")
SUMMARY_PATH = os.path.join(ROOT, "stats", "summary.json")
SVG_PATH = os.path.join(ROOT, "docs", "visitors.svg")

GC_CODE = os.environ.get("GOATCOUNTER_CODE") or "singh-abhinav"
GC_TOKEN = os.environ.get("GOATCOUNTER_TOKEN") or ""
GH_TOKEN = os.environ.get("TRAFFIC_TOKEN") or ""
REPO = os.environ.get("GITHUB_REPOSITORY") or "singhabhiav-21/singhabhiav-21"

PROFILE_PATH = "/github-profile"
FIELDS = ["date", "site_visitors", "profile_visitors", "repo_views", "repo_uniques"]
BACKFILL_DAYS = 30   # how far back to fill on the first run
RECHECK_DAYS = 3     # recent days are fetched again, as late hits can arrive


def get_json(url, headers):
    req = urllib.request.Request(url, headers={"User-Agent": "visitor-stats-script", "Accept": "application/json", **headers})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read(300).decode("utf-8", "replace")
        raise ValueError(f"HTTP {e.code} from {url.split('?')[0]}: {body}") from None


def load_rows():
    rows = {}
    if os.path.exists(CSV_PATH):
        with open(CSV_PATH, newline="") as f:
            for row in csv.DictReader(f):
                rows[row["date"]] = {k: row.get(k, "") for k in FIELDS}
    return rows


def save_rows(rows):
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    with open(CSV_PATH, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for date in sorted(rows):
            w.writerow(rows[date])


def row_for(rows, date):
    return rows.setdefault(date, {k: (date if k == "date" else "") for k in FIELDS})


def split_hits(data):
    """Sum GoatCounter hits into (site, profile) visitor counts."""
    site = profile = 0
    for hit in data.get("hits") or []:
        n = int(hit.get("count") or 0)
        if hit.get("path") == PROFILE_PATH:
            profile += n
        else:
            site += n
    return site, profile


def goatcounter_day(day):
    params = urllib.parse.urlencode({
        "start": f"{day.isoformat()}T00:00:00Z",
        "end": f"{day.isoformat()}T23:59:59Z",
        "limit": 200,
    })
    # GoatCounter only routes a request to its API when Content-Type is JSON
    data = get_json(f"https://{GC_CODE}.goatcounter.com/api/v0/stats/hits?{params}",
                    {"Authorization": f"Bearer {GC_TOKEN}", "Content-Type": "application/json"})
    if "hits" not in data:
        raise ValueError(f"unexpected GoatCounter response: {json.dumps(data)[:300]}")
    return split_hits(data)


def collect_goatcounter(rows, today):
    if not GC_TOKEN:
        print("GOATCOUNTER_TOKEN not set: skipping website and profile counts")
        return
    yesterday = today - dt.timedelta(days=1)
    have = [d for d, r in rows.items() if r["site_visitors"] != ""]
    start = (yesterday - dt.timedelta(days=RECHECK_DAYS - 1)) if have else (yesterday - dt.timedelta(days=BACKFILL_DAYS - 1))
    day = start
    while day <= yesterday:
        site, profile = goatcounter_day(day)
        r = row_for(rows, day.isoformat())
        r["site_visitors"], r["profile_visitors"] = str(site), str(profile)
        print(f"{day}: site {site}, profile {profile}")
        day += dt.timedelta(days=1)
        time.sleep(0.3)  # GoatCounter allows a few requests per second


def collect_repo_traffic(rows):
    if not GH_TOKEN:
        print("TRAFFIC_TOKEN not set: skipping repository traffic")
        return
    data = get_json(f"https://api.github.com/repos/{REPO}/traffic/views",
                    {"Authorization": f"Bearer {GH_TOKEN}", "X-GitHub-Api-Version": "2022-11-28"})
    for v in data.get("views", []):
        r = row_for(rows, v["timestamp"][:10])
        r["repo_views"], r["repo_uniques"] = str(v["count"]), str(v["uniques"])
    print(f"repo traffic: {len(data.get('views', []))} days")


def total(rows, key):
    return sum(int(r[key]) for r in rows.values() if r.get(key, "").isdigit())


# ---- pixel badge -------------------------------------------------------------
FONT = {
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    " ": ["....."] * 7,
}
INK, PANEL, YELLOW, BLUE, PINK = "#0a0c18", "#1a1a29", "#ffec27", "#29adff", "#ff77a8"


def text_rects(text, ox, oy, color):
    out = []
    for i, ch in enumerate(text):
        for y, row in enumerate(FONT[ch]):
            for x, c in enumerate(row):
                if c == "#":
                    out.append(f'<rect x="{ox + i * 6 + x}" y="{oy + y}" width="1" height="1" fill="{color}"/>')
    return "".join(out)


def badge(label, value, ox, value_bg):
    pad, h = 3, 13
    lw = len(label) * 6 - 1 + pad * 2
    vw = len(value) * 6 - 1 + pad * 2
    parts = [
        f'<rect x="{ox}" y="0" width="{lw + vw + 2}" height="{h + 2}" fill="{INK}"/>',
        f'<rect x="{ox + 1}" y="1" width="{lw}" height="{h}" fill="{PANEL}"/>',
        f'<rect x="{ox + 1 + lw}" y="1" width="{vw}" height="{h}" fill="{value_bg}"/>',
        text_rects(label, ox + 1 + pad, 4, YELLOW),
        text_rects(value, ox + 1 + lw + pad, 4, INK),
    ]
    return "".join(parts), lw + vw + 2


def draw_svg(site, profile):
    b1, w1 = badge("SITE VISITS", str(site), 0, BLUE)
    b2, w2 = badge("PROFILE VIEWS", str(profile), w1 + 6, PINK)
    w, h, scale = w1 + 6 + w2, 15, 3
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * scale}" height="{h * scale}" '
           f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img" '
           f'aria-label="{site} website visits, {profile} profile views">'
           f'<title>{site} website visits, {profile} profile views</title>{b1}{b2}</svg>\n')
    with open(SVG_PATH, "w") as f:
        f.write(svg)


def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    rows = load_rows()
    errors = []
    for collect in (lambda: collect_goatcounter(rows, today), lambda: collect_repo_traffic(rows)):
        try:
            collect()
        except (urllib.error.URLError, ValueError, KeyError) as e:
            errors.append(str(e))
            print(f"warning: {e}", file=sys.stderr)

    save_rows(rows)
    summary = {
        "updated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "days_tracked": len(rows),
        "site_visitors_total": total(rows, "site_visitors"),
        "profile_visitors_total": total(rows, "profile_visitors"),
        "repo_views_total": total(rows, "repo_views"),
        "repo_uniques_total": total(rows, "repo_uniques"),
    }
    with open(SUMMARY_PATH, "w") as f:
        json.dump(summary, f, indent=2)
        f.write("\n")
    draw_svg(summary["site_visitors_total"], summary["profile_visitors_total"])
    print(json.dumps(summary, indent=2))
    return 1 if errors and len(errors) == 2 else 0


if __name__ == "__main__":
    sys.exit(main())

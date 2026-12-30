#!/usr/bin/env python3
"""Refresh the live parts of the profile: assets/numbers-*.svg, assets/leetcode-*.svg,
assets/achievement-*.svg, and the generated blocks of README.md (numbers alt text, logo row,
contributions table, selected-fixes stories (stories/*.md, top 3 by stars), achievements cards,
writing table from the Medium feed).
Standard library only. Needs GITHUB_TOKEN or GH_TOKEN (or `gh auth token`) for GitHub; LeetCode is public.
Run by .github/workflows/update-profile.yml every hour, or by hand from the repo root."""
import calendar
import json
import os
import re
import subprocess
import sys
import html
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path
from email.utils import parsedate_to_datetime
from xml.etree import ElementTree

ME = "A-RYAN-1"
LEETCODE = "DarKKKKKnight"
MEDIUM_FEED = "https://medium.com/feed/@aryan0deshmukh"
MAX_POSTS_LISTED = 10
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
README = ROOT / "README.md"
SKIP_OWNERS = {ME.lower()}
# One line per project (data/what.json: repo -> [name, what it does (main language)]), shared with the oss site.
# A merged repo missing there still counts: it shows its GitHub description until the line is written.
WHAT = json.loads((ROOT / "data" / "what.json").read_text(encoding="utf-8"))
# Merged PRs that are not contributions (data/exclude.json: "owner/repo#n" -> why), shared with the oss site.
EXCLUDE = json.loads((ROOT / "data" / "exclude.json").read_text(encoding="utf-8"))
# Merged outside GitHub's merge button (Gerrit closes the PR), so the merged search never returns them.
ELSEWHERE = json.loads((ROOT / "data" / "merged-elsewhere.json").read_text(encoding="utf-8"))
# The oss site's list is the source of truth, so the profile and the site never disagree.
OSS_SUMMARY = "https://a-ryan-1.github.io/oss/summary.json"
OSS_MAX_AGE = 24 * 3600
# One line per post for the Writing table; a post missing here uses the first sentence of its subtitle.
ONE_LINE = {
    "What Claude Code's Worktree Isolation Actually Isolates": "A lock that lasts as long as the session.",
    "A Worktree Is Not a Cheaper Clone": "One branch lives in one place.",
    "size-4 Is Not 16 Pixels": "Byte-identical CSS, yet the icon rendered 20px, not 16px.",
    "The Line git blame Can't See": "git blame has no answer for a line that is already deleted.",
    "The Fix That Only Reached Half the Server": "One feature recovered; the other stayed down a day and a half.",
    "The Restart Command That Only Worked When a Human Typed It": "The command was right; the shell it ran in was not.",
    "The Water That Flowed Backwards": "One line of Go made water meters report negative use.",
}
JOSH_BLOG = dict(url="https://blog.joshsoftware.com/2026/12/02/the-water-that-flowed-backwards/",
                 title="Josh Software blog", line="The Water That Flowed Backwards",
                 note="Selected for the company engineering blog, 2 Dec 2026")
THEMES = {
    "light": dict(bg1="#f6f8fa", bg2="#e6edf7", ink="#0d1117", mut="#57606a", acc="#0969da", acc2="#8250df", card="#ffffff", line="#d0d7de",
                  lv=["#ebedf0", "#b6d4fb", "#6aa7f0", "#2f7fe0", "#0a4fa8"], easy="#1a7f37", medium="#bf8700", hard="#cf222e"),
    "dark": dict(bg1="#0d1117", bg2="#161b22", ink="#f0f6fc", mut="#8b949e", acc="#58a6ff", acc2="#bc8cff", card="#161b22", line="#30363d",
                 lv=["#21262d", "#12335f", "#1f5fae", "#388bfd", "#79c0ff"], easy="#3fb950", medium="#d29922", hard="#f85149"),
}
F = 'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif"'


def token():
    t = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if t:
        return t
    env = {**os.environ, "GH_CONFIG_DIR": str(Path.home() / ".config" / "gh-aryan1")}
    return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True, env=env).stdout.strip()


def http(url, body=None, headers=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"User-Agent": "profile-updater", **(headers or {})})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (403, 429) or attempt == 3:
                raise
            time.sleep(60 * (attempt + 1))


def gh_get(path, tok):
    return http("https://api.github.com" + path, headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"})


def gh_graphql(query, tok, variables=None):
    d = http("https://api.github.com/graphql", {"query": query, "variables": variables or {}}, {"Authorization": f"Bearer {tok}"})
    if "errors" in d:
        raise RuntimeError(d["errors"])
    return d["data"]


def leetcode():
    q = "query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}} profile{ranking}}}"
    d = http("https://leetcode.com/graphql", {"query": q, "variables": {"u": LEETCODE}},
             {"Content-Type": "application/json", "Referer": "https://leetcode.com"})["data"]["matchedUser"]
    c = {x["difficulty"]: x["count"] for x in d["submitStatsGlobal"]["acSubmissionNum"]}
    return dict(total=c["All"], easy=c["Easy"], medium=c["Medium"], hard=c["Hard"], rank=d["profile"]["ranking"])


def site_prs():
    """{repo: [pr numbers]} from the oss site, or None when it cannot be read or has not been rebuilt for a day."""
    try:
        d = http(OSS_SUMMARY, headers={"Cache-Control": "no-cache"})
        age = time.time() - calendar.timegm(time.strptime(d["generatedAt"][:19], "%Y-%m-%dT%H:%M:%S"))
        if age > OSS_MAX_AGE or not d["all"]:
            raise ValueError(f"last built {age / 3600:.0f} h ago")
        out = defaultdict(list)
        for p in d["all"]:
            out[p["repo"]].append(p["number"])
        return out
    except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
        print(f"oss site unavailable ({e}); reading GitHub directly")
        return None


def search_prs(tok):
    """The same list straight from GitHub: merged PRs into other people's own repositories.
    A PR merged into somebody's fork (a fix handed to another contributor's branch) is not counted."""
    out = defaultdict(list)
    page = 1
    while True:
        d = gh_get(f"/search/issues?q=author:{ME}+is:pr+is:merged&per_page=100&page={page}", tok)
        for it in d["items"]:
            repo = it["repository_url"].split("/repos/")[1]
            if repo.split("/")[0].lower() not in SKIP_OWNERS:
                out[repo].append(it["number"])
        if len(d["items"]) < 100:
            break
        page += 1
    return {r: n for r, n in out.items() if not gh_get(f"/repos/{r}", tok).get("fork")}


def merged_prs(tok):
    """{repo: [pr numbers]}, without the PRs in data/exclude.json."""
    found = site_prs() or search_prs(tok)
    for key in ELSEWHERE:
        repo, number = key.split("#")
        found[repo] = list({*found.get(repo, []), int(number)})
    kept = {r: sorted(n for n in nums if f"{r}#{n}" not in EXCLUDE) for r, nums in found.items()}
    return {r: n for r, n in kept.items() if n}


def live_projects(tok):
    repos = gh_get(f"/users/{ME}/repos?per_page=100&type=owner", tok)
    return sum(1 for r in repos if not r["fork"] and r["name"] != ME and (r.get("homepage") or r.get("has_pages")))


def grad(c):
    return (f'<defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["acc"]}"/>'
            f'<stop offset="1" stop-color="{c["acc2"]}"/></linearGradient></defs>')


def numbers_svg(c, items):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="150" viewBox="0 0 1200 150" role="img" aria-label="Numbers">{grad(c)}'
    for i, (a, b, d) in enumerate(items):
        x = i * 300 + 6
        s += (f'<rect x="{x}" y="6" width="282" height="138" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>'
              f'<rect x="{x}" y="6" width="282" height="5" rx="2" fill="url(#a)"/>'
              f'<text x="{x+24}" y="68" {F} font-size="46" font-weight="800" fill="{c["ink"]}">{a}</text>'
              f'<text x="{x+24}" y="98" {F} font-size="17" font-weight="600" fill="{c["acc"]}">{b}</text>'
              f'<text x="{x+24}" y="122" {F} font-size="13" fill="{c["mut"]}">{d}</text>')
    return s + "</svg>"


def leetcode_svg(c, lc):
    x0, bw = 300, 860
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="150" viewBox="0 0 1200 150" role="img" '
         f'aria-label="LeetCode: {lc["total"]} solved, {lc["easy"]} easy, {lc["medium"]} medium, {lc["hard"]} hard">{grad(c)}'
         f'<rect x="6" y="6" width="1188" height="138" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>'
         f'<rect x="6" y="6" width="1188" height="5" rx="2" fill="url(#a)"/>'
         f'<text x="30" y="72" {F} font-size="50" font-weight="800" fill="{c["ink"]}">{lc["total"]}</text>'
         f'<text x="30" y="100" {F} font-size="17" font-weight="600" fill="{c["acc"]}">LeetCode solved</text>'
         f'<text x="30" y="124" {F} font-size="13" fill="{c["mut"]}">in C++, global rank {lc["rank"]:,}</text>')
    keys = (("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard"))
    s += f'<clipPath id="r"><rect x="{x0}" y="48" width="{bw}" height="16" rx="8"/></clipPath><g clip-path="url(#r)">'
    x = x0
    for key, _ in keys:
        seg = max(bw * lc[key] / lc["total"], 6)
        s += f'<rect x="{x:.1f}" y="48" width="{seg:.1f}" height="16" fill="{c[key]}"/>'
        x += seg
    s += "</g>"
    lx = x0
    for key, label in keys:
        s += (f'<circle cx="{lx+6}" cy="94" r="6" fill="{c[key]}"/>'
              f'<text x="{lx+20}" y="99" {F} font-size="15" font-weight="600" fill="{c["ink"]}">{lc[key]}</text>'
              f'<text x="{lx+20+len(str(lc[key]))*9+6}" y="99" {F} font-size="15" fill="{c["mut"]}">{label}</text>')
        lx += 190
    return s + "</svg>"


def ranked(prs, info):
    return sorted(prs.items(), key=lambda kv: (-info[kv[0]]["stargazers_count"], kv[0]))


def unwritten(prs):
    """Repos without a WHAT line yet. They are published all the same; this only asks for a better line."""
    missing = sorted(set(prs) - set(WHAT))
    for repo in missing:
        print(f"MISSING WHAT: add a one-line entry for {repo} to data/what.json")
    return missing


def display(repo, info):
    if repo in WHAT:
        return WHAT[repo]
    desc = re.sub(r":[a-z0-9_+-]+:|[\u2300-\u27bf\U0001f000-\U0001faff\ufe0f]", "", info.get("description") or "")
    desc = " ".join(desc.replace("|", "/").split())
    if len(desc) > 90:
        desc = desc[:87].rsplit(" ", 1)[0] + "..."
    return [repo.split("/")[1], desc or f'{info.get("language") or "Open-source"} project']


def pr_link(repo, n):
    """(url, text): a PR merged elsewhere shows closed on GitHub, so it links to the merged commit instead."""
    e = ELSEWHERE.get(f"{repo}#{n}")
    if e and "commit" in e:
        return e["url"], f'#{n}, merged as {e["commit"]}'
    return f"https://github.com/{repo}/pull/{n}", f"#{n}"


def pr_table(prs, info):
    rows = ["| # | Project | What it is | Merged PRs | Stars |", "|---|---|---|---|---|"]
    for i, (repo, nums) in enumerate(ranked(prs, info), 1):
        name, desc = display(repo, info[repo])
        links = ", ".join("[{1}]({0})".format(*pr_link(repo, n)) for n in nums)
        badge = f"![stars](https://img.shields.io/github/stars/{repo}?style=flat-square&logo=github&color=lightgrey)"
        rows.append(f"| {i} | [{name}](https://github.com/{repo}) | {desc} | {links} | {badge} |")
    return "\n".join(rows)


def logo_row(prs, info):
    out = ['<p align="center">']
    for repo, _ in ranked(prs, info):
        name, _d = display(repo, info[repo])
        owner = repo.split("/")[0]
        out.append(f'  <a href="https://github.com/{repo}"><img src="https://github.com/{owner}.png?size=64" width="48" height="48" alt="{name}" title="{name}"></a>')
    out.append("</p>")
    return "\n".join(out)


def prs_links(repo, nums):
    links = [pr_link(repo, n) for n in nums]
    return ", ".join(f'<a href="{url}">' + ("PR " if i == 0 else "") + f"{text}</a>" for i, (url, text) in enumerate(links))


def inline_html(s):
    """Story markdown (backticks, [text](url)) to the HTML a README table cell needs."""
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)


def parse_story(text):
    lines = [l.strip() for l in text.replace(chr(13), "").split(chr(10)) if l.strip()]
    title = next(l[4:] for l in lines if l.startswith("### "))
    return title, [l[2:] for l in lines if l.startswith("- ")]


def fixes_block(prs, info, tok):
    """Top 3 repos by live stars that have a story file in stories/, drawn as a vertical timeline (newest merge first):
    project logo and merge month on the left, title and three bullets on the right. Reports higher-starred repos without one."""
    chosen, missing = [], []
    for repo, nums in ranked(prs, info):
        f = ROOT / "stories" / (repo.replace("/", "__") + ".md")
        if f.exists():
            if len(chosen) < 3:
                merged = gh_get(f"/repos/{repo}/pulls/{nums[0]}", tok).get("merged_at") or ""
                chosen.append((merged, repo, nums, parse_story(f.read_text(encoding="utf-8"))))
        elif len(chosen) < 3:
            missing.append(repo)
    rows = []
    for merged, repo, nums, (title, bullets) in sorted(chosen, reverse=True):
        month = time.strftime("%b %Y", time.strptime(merged[:10], "%Y-%m-%d")) if merged else ""
        items = [inline_html(b) for b in bullets]
        if items:
            items[-1] += " " + prs_links(repo, nums)
        owner = repo.split("/")[0]
        lis = "".join(f"<li>{x}</li>" for x in items)
        rows.append(f'<tr>\n<td align="center" valign="top" width="96"><a href="https://github.com/{repo}">'
                    f'<img src="https://github.com/{owner}.png?size=80" width="44" height="44" alt="{esc(display(repo, info[repo])[0])}"></a>'
                    f"<br><sub>merged</sub><br><sub><b>{month}</b></sub></td>\n"
                    f"<td valign=\"top\"><b>{inline_html(title)}</b><ul>{lis}</ul></td>\n</tr>")
    for repo in missing:
        print(f"MISSING STORY: {repo} ranks in the top 3 by stars but has no stories/{repo.replace('/', '__')}.md")
    return ("<table>\n" + "\n".join(rows) + "\n</table>") if rows else "", missing


XERJ_URL = f"https://hub.xerj.org/contributors/{ME}"


def esc(s):
    return html.escape(s, quote=True)


def xerj_repos():
    """Repo names indexed in the XERJ Corpus Hub, read from the contributor page title ('<repo> corpus'). None if unreadable."""
    try:
        with urllib.request.urlopen(urllib.request.Request(XERJ_URL, headers={"User-Agent": "profile-updater"}), timeout=30) as r:
            page = r.read().decode("utf-8", "replace")
    except (urllib.error.URLError, OSError):
        return None
    return re.findall(r"<title>[^<]*?: (?:[\w.-]+/)?([^<:/]+?) (?:corpus|commit) \| XERJ Hub</title>", page) or None


def card_svg(c, title, line, note):
    """One achievement card, same look as the number cards."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="150" viewBox="0 0 600 150" role="img" '
            f'aria-label="{esc(title)}: {esc(line)}">{grad(c)}'
            f'<rect x="6" y="6" width="588" height="138" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>'
            f'<rect x="6" y="6" width="588" height="5" rx="2" fill="url(#a)"/>'
            f'<text x="30" y="64" {F} font-size="34" font-weight="800" fill="{c["ink"]}">{esc(title)}</text>'
            f'<text x="30" y="96" {F} font-size="17" font-weight="600" fill="{c["acc"]}">{esc(line)}</text>'
            f'<text x="30" y="122" {F} font-size="13" fill="{c["mut"]}">{esc(note)}</text></svg>')


def card_html(name, url, alt):
    return (f'<a href="{url}"><picture>\n'
            f'  <source media="(prefers-color-scheme: dark)" srcset="assets/achievement-{name}-dark.svg">\n'
            f'  <img alt="{esc(alt)}" src="assets/achievement-{name}-light.svg" width="49%">\n'
            f'</picture></a>')


def achievements_block():
    """Cards: XERJ Corpus Hub (live list of indexed repos; the old card stays if the hub cannot be read), Josh blog post."""
    names = xerj_repos()
    if names:
        note = "Merged work indexed: " + ", ".join(names)
        for n, c in THEMES.items():
            (ASSETS / f"achievement-xerj-{n}.svg").write_text(
                card_svg(c, "XERJ Corpus Hub", "Reference code for AI coding agents", note), encoding="utf-8")
    j = JOSH_BLOG
    for n, c in THEMES.items():
        (ASSETS / f"achievement-josh-{n}.svg").write_text(card_svg(c, j["title"], j["line"], j["note"]), encoding="utf-8")
    return ('<p align="center">\n'
            + card_html("xerj", XERJ_URL, "XERJ Corpus Hub: merged work indexed as reference code for AI coding agents") + "\n"
            + card_html("josh", j["url"], f'{j["line"]}, selected for the Josh Software company blog') + "\n</p>")


def medium_posts():
    """Posts from the Medium RSS feed, newest first: (title, link, subtitle, published date). None when the feed cannot be read,
    so the caller keeps whatever the README already shows. The feed holds the 10 newest posts only."""
    try:
        req = urllib.request.Request(MEDIUM_FEED, headers={"User-Agent": "Mozilla/5.0 profile-refresh"})
        with urllib.request.urlopen(req, timeout=30) as r:
            root = ElementTree.fromstring(r.read())
    except (urllib.error.URLError, ElementTree.ParseError, TimeoutError, OSError) as e:
        print(f"medium feed unavailable ({e}); keeping the Writing list as it is")
        return None
    ns = {"c": "http://purl.org/rss/1.0/modules/content/"}
    out = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").split("?")[0].strip()
        body = it.findtext("c:encoded", namespaces=ns) or ""
        m = re.search(r"<h4[^>]*>(.*?)</h4>", body, re.S)
        sub = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).replace("\xa0", " ").strip() if m else ""
        try:
            date = parsedate_to_datetime(it.findtext("pubDate") or "").strftime("%d %b %Y").lstrip("0").replace(" ", "&nbsp;")
        except (TypeError, ValueError):
            date = ""
        if title and link:
            out.append((title, link, sub, date))
    return out or None


def one_line(title, sub):
    key = title.replace("\u2019", "'")
    if key in ONE_LINE:
        return ONE_LINE[key]
    first = re.split(r"(?<=[.!?])\s", sub, maxsplit=1)[0] if sub else ""
    if len(first) > 90:
        first = first[:87].rsplit(" ", 1)[0] + "..."
    if sub:
        print(f"MISSING ONE_LINE: add a one-line entry for {key!r}")
    return first


def writing_table(posts):
    rows = ["| # | Post | In one line | Published |", "|---|---|---|---|"]
    for i, (title, link, sub, date) in enumerate(posts[:MAX_POSTS_LISTED], 1):
        rows.append(f"| {i} | [{title}]({link}) | {one_line(title, sub)} | {date} |")
    return "\n".join(rows)


def replace_block(text, name, body):
    return re.sub(rf"(<!-- {name}:start -->\n).*?(\n<!-- {name}:end -->)", lambda m: m.group(1) + body + m.group(2), text, flags=re.S)


def check_stories(tok):
    """--check-stories: print merged repos without a WHAT line and top-3 repos by stars without a story; write nothing. Exit 1 if any."""
    prs = merged_prs(tok)
    info = {r: gh_get(f"/repos/{r}", tok) for r in prs}
    _fixes, missing = fixes_block(prs, info, tok)
    return 1 if unwritten(prs) or missing else 0


def main():
    tok = token()
    if "--check-stories" in sys.argv:
        raise SystemExit(check_stories(tok))
    if "--check-what" in sys.argv:
        raise SystemExit(1 if unwritten(merged_prs(tok)) else 0)
    prs = merged_prs(tok)
    unwritten(prs)
    n_prs = sum(len(v) for v in prs.values())
    try:
        lc = leetcode()
    except Exception as e:  # LeetCode refusing a request must not stop the PR numbers refreshing
        print(f"leetcode unavailable ({e}); keeping its cards as they are")
        lc = None
    live = live_projects(tok)
    raw = README.read_bytes().decode("utf-8")
    text = raw.replace("\r\n", "\n")
    writing = text.split("## Writing", 1)[-1].split("## ", 1)[0]
    feed = medium_posts()
    shown = len(set(re.findall(r"medium\.com/@aryan0deshmukh/[\w-]+", writing)))
    before = re.search(r"(\d+) engineering posts", text)
    # the feed lists only the 10 newest posts, so the count never goes down
    posts = max(len(feed), int(before.group(1)) if before else 0) if feed else shown
    solved = lc["total"] if lc else int(re.search(r"(\d+) LeetCode problems", text).group(1))
    split = f'{lc["easy"]} easy, {lc["medium"]} medium, {lc["hard"]} hard' if lc else "solved in C++"
    items = [(str(n_prs), "open-source PRs merged", f"{len(prs)} projects, linked below"),
             (str(solved), "LeetCode problems", split),
             (str(posts), "engineering posts", "on production debugging"),
             (str(live), "projects live", "deployed on free tiers")]
    ASSETS.mkdir(exist_ok=True)
    for n, c in THEMES.items():
        (ASSETS / f"numbers-{n}.svg").write_text(numbers_svg(c, items), encoding="utf-8")
        if lc:
            (ASSETS / f"leetcode-{n}.svg").write_text(leetcode_svg(c, lc), encoding="utf-8")
    alt = f"{n_prs} open-source PRs merged, {solved} LeetCode problems solved, {posts} engineering posts, {live} projects live"
    text = re.sub(r'(<!-- numbers:start -->.*?<img alt=")[^"]*(")', lambda m: m.group(1) + alt + m.group(2), text, flags=re.S)
    info = {r: gh_get(f"/repos/{r}", tok) for r in prs}
    text = replace_block(text, "logos", logo_row(prs, info))
    text = replace_block(text, "contrib", pr_table(prs, info))
    fixes, _missing = fixes_block(prs, info, tok)
    if fixes:
        text = replace_block(text, "fixes", fixes)
    if "<!-- achievements:start -->" in text:
        text = replace_block(text, "achievements", achievements_block())
    if feed and "<!-- writing:start -->" in text:
        text = replace_block(text, "writing", writing_table(feed))
    new = text.replace("\n", "\r\n") if "\r\n" in raw else text
    if new != raw:
        README.write_bytes(new.encode("utf-8"))
    print(f"{n_prs} merged PRs in {len(prs)} repos; leetcode {solved}; {live} live; {posts} posts")


if __name__ == "__main__":
    main()

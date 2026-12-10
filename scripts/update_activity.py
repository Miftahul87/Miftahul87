#!/usr/bin/env python3
"""Regenerate the "Live activity" section of the profile README.

Pulls every pull request the user opened on repositories they do not own,
then writes:
  * assets/activity-dark-<hash>.svg / assets/activity-light-<hash>.svg  (stat card)
  * the block between <!-- activity:start --> and <!-- activity:end --> in README.md

Uses only the standard library. Set GITHUB_TOKEN for a higher rate limit.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from collections import OrderedDict
from datetime import datetime, timezone
from html import escape
from pathlib import Path

USER = os.environ.get("ACTIVITY_USER", "Miftahul87")
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
ASSETS = ROOT / "assets"
MAX_PER_REPO = 12

START, END = "<!-- activity:start -->", "<!-- activity:end -->"


def fetch_prs() -> list[dict]:
    query = f"is:pr author:{USER} -user:{USER}"
    items: list[dict] = []
    page = 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": query, "sort": "created", "order": "desc", "per_page": 100, "page": page}
        )
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-activity"})
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        batch = data.get("items", [])
        items.extend(batch)
        if len(batch) < 100 or len(items) >= data.get("total_count", 0) or page >= 10:
            return items
        page += 1


def state_of(item: dict) -> str:
    if (item.get("pull_request") or {}).get("merged_at"):
        return "MERGED"
    return "OPEN" if item["state"] == "open" else "CLOSED"


def group(items: list[dict]) -> "OrderedDict[str, list[dict]]":
    order = {"MERGED": 0, "OPEN": 1, "CLOSED": 2}
    repos: "OrderedDict[str, list[dict]]" = OrderedDict()
    for it in items:
        repo = it["repository_url"].split("/repos/", 1)[1]
        repos.setdefault(repo, []).append(it)
    for prs in repos.values():
        prs.sort(key=lambda p: (order[state_of(p)], -p["number"]))
    # Repos with the most merged work first.
    return OrderedDict(
        sorted(repos.items(), key=lambda kv: (-sum(state_of(p) == "MERGED" for p in kv[1]), -len(kv[1])))
    )


# --------------------------------------------------------------------------- SVG

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", border="#30363d", text="#e6edf3", muted="#8b949e",
                 accent="#2dd4bf", accent2="#a78bfa", merged="#a78bfa", open="#3fb950", closed="#6e7681"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#57606a",
                  accent="#0d9488", accent2="#7c3aed", merged="#8250df", open="#1a7f37", closed="#8c959f"),
}


def render_svg(theme: str, items: list[dict]) -> str:
    c = THEMES[theme]
    total = len(items)
    merged = sum(state_of(i) == "MERGED" for i in items)
    open_ = sum(state_of(i) == "OPEN" for i in items)
    rate = f"{round(100 * merged / max(1, merged + sum(state_of(i) == 'CLOSED' for i in items)))}%"
    recent = sorted((i for i in items if state_of(i) == "MERGED"),
                    key=lambda i: i["pull_request"]["merged_at"], reverse=True)[:3]

    w, h = 640, 300
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">',
        "<defs>",
        f'<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{c["accent"]}"/>'
        f'<stop offset="1" stop-color="{c["accent2"]}"/></linearGradient>',
        "<style>"".cur{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}</style>",
        "</defs>",
        f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{c["bg"]}" stroke="{c["border"]}"/>',
        f'<rect x="0.5" y="0.5" width="{w-1}" height="34" rx="12" fill="{c["panel"]}"/>',
        f'<rect x="0.5" y="22" width="{w-1}" height="13" fill="{c["panel"]}"/>',
        f'<line x1="0" y1="35" x2="{w}" y2="35" stroke="{c["border"]}"/>',
    ]
    for k, col in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        out.append(f'<circle cx="{20 + 18*k}" cy="17.5" r="5.5" fill="{col}"/>')
    out.append(f'<text x="{w/2}" y="22" text-anchor="middle" font-size="12" fill="{c["muted"]}">'
               f'~/open-source — {escape(USER)}</text>')

    out.append(f'<text x="24" y="64" font-size="14" fill="{c["text"]}">'
               f'<tspan fill="{c["accent"]}">$</tspan> gh pr list --author {escape(USER)} --state all'
               f'<tspan class="cur" fill="{c["accent"]}"> ▍</tspan></text>')

    stats = [("PRs", str(total), c["text"]), ("merged", str(merged), c["merged"]),
             ("open", str(open_), c["open"]), ("merged / resolved", rate, c["accent"])]
    for k, (label, val, col) in enumerate(stats):
        bw_ = (w - 48 - 3 * 14) / 4
        x = 24 + k * (bw_ + 14)
        d = 0.1 + k * 0.12
        out.append('<g>'
                   f'<rect x="{x:.1f}" y="82" width="{bw_:.1f}" height="64" rx="9" fill="{c["panel"]}" stroke="{c["border"]}"/>'
                   f'<text x="{x+14:.1f}" y="114" font-size="26" font-weight="700" fill="{col}">{escape(val)}</text>'
                   f'<text x="{x+14:.1f}" y="134" font-size="11" fill="{c["muted"]}">{escape(label)}</text></g>')

    # Merged/open/closed bar.
    bx, by, bw = 24, 164, w - 48
    out.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="8" rx="4" fill="{c["panel"]}"/>')
    x = bx
    for st, col in (("MERGED", c["merged"]), ("OPEN", c["open"]), ("CLOSED", c["closed"])):
        n = sum(state_of(i) == st for i in items)
        if not n:
            continue
        seg = bw * n / max(1, total)
        out.append(f'<rect x="{x:.1f}" y="{by}" width="{seg:.1f}" height="8" fill="{col}"/>')
        x += seg
    out.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="8" rx="4" fill="none" stroke="{c["bg"]}" stroke-width="2"/>')

    out.append(f'<text x="24" y="198" font-size="11" fill="{c["muted"]}" letter-spacing="1">LATEST MERGED</text>')
    for k, it in enumerate(recent):
        repo = it["repository_url"].split("/repos/", 1)[1].split("/")[-1]
        label = f"{repo}#{it['number']}"
        room = max(10, int((w - 48 - 18 - 7.3 * len(label) - 14) / 7.3))
        title = it["title"] if len(it["title"]) <= room else it["title"][: room - 1] + "…"
        y = 220 + k * 22
        out.append('<g>'
                   f'<circle cx="30" cy="{y-4}" r="4" fill="{c["merged"]}"/>'
                   f'<text x="42" y="{y}" font-size="12" fill="{c["accent"]}">{escape(label)}</text>'
                   f'<text x="{42 + 7.3 * len(label) + 14:.0f}" y="{y}" font-size="12" fill="{c["text"]}">{escape(title)}</text></g>')
    if not recent:
        out.append(f'<text x="24" y="220" font-size="12" fill="{c["muted"]}">no merged pull requests yet</text>')

    out.append(f'<rect x="24" y="{h-14}" width="{w-48}" height="2" rx="1" fill="url(#g)" opacity=".8"/>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------------- Markdown

BADGE = {"MERGED": "🟣 merged", "OPEN": "🟢 open", "CLOSED": "⚪ closed"}


def render_md(items: list[dict], repos: "OrderedDict[str, list[dict]]") -> str:
    merged = sum(state_of(i) == "MERGED" for i in items)
    open_ = sum(state_of(i) == "OPEN" for i in items)
    lines = [START, "",
             f"**{len(items)} pull requests** to repositories I don't own · **{merged} merged** · {open_} open", ""]
    for repo, prs in repos.items():
        m = sum(state_of(p) == "MERGED" for p in prs)
        lines.append("<details" + (" open" if m else "") + ">")
        lines.append(f"<summary><b><a href=\"https://github.com/{repo}\">{repo}</a></b> · {len(prs)} PRs · {m} merged</summary>")
        lines.append("")
        lines.append("| | Pull request |")
        lines.append("|---|---|")
        for p in prs[:MAX_PER_REPO]:
            title = p["title"].replace("|", "\\|")
            lines.append(f"| {BADGE[state_of(p)]} | [#{p['number']} {title}]({p['html_url']}) |")
        if len(prs) > MAX_PER_REPO:
            lines.append(f"| | [and {len(prs) - MAX_PER_REPO} more →](https://github.com/{repo}/pulls?q=is%3Apr+author%3A{USER}) |")
        lines.append("")
        lines.append("</details>")
        lines.append("")
    stamp = datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC")
    lines.append(f"<sub>Auto-updated from the GitHub API · last run {stamp}</sub>")
    lines += ["", END]
    return "\n".join(lines)


def main() -> int:
    items = fetch_prs()
    repos = group(items)
    ASSETS.mkdir(exist_ok=True)
    # Each card version gets its own file name: the raw CDN ignores query strings,
    # so a fixed name can keep serving an old card long after it changed.
    names = {}
    for theme in THEMES:
        svg = render_svg(theme, items)
        version = hashlib.sha1(svg.encode("utf-8")).hexdigest()[:10]
        names[theme] = f"activity-{theme}-{version}.svg"
        for old in ASSETS.glob(f"activity-{theme}*.svg"):
            if old.name != names[theme]:
                old.unlink()
        (ASSETS / names[theme]).write_text(svg, encoding="utf-8")
    text = README.read_text(encoding="utf-8")
    for theme, name in names.items():
        text = re.sub(rf"assets/activity-{theme}[^\s\"']*\.svg(\?v=[0-9a-f]+)?", f"assets/{name}", text)
    block = render_md(items, repos)
    if START in text and END in text:
        text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    README.write_text(text, encoding="utf-8")
    print(f"{len(items)} PRs across {len(repos)} repos")
    return 0


if __name__ == "__main__":
    sys.exit(main())

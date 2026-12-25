#!/usr/bin/env python3
"""Generate dark and light GitHub profile telemetry SVG cards from live GitHub GraphQL."""

from __future__ import annotations

import json
import math
import os
import subprocess
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.getenv("GITHUB_USERNAME", "nguyenvannhi242")
ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC) {
      totalCount
      nodes {
        name
        isFork
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalRepositoryContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""

EXCLUDE_LANGUAGES = {"Jupyter Notebook"}

THEMES = {
    "dark": {
        "bg_start": "#0B1017",
        "bg_end": "#101827",
        "border": "#243044",
        "divider": "#1F2A3C",
        "text_primary": "#F8FAFC",
        "text_secondary": "#CBD5E1",
        "text_muted": "#64748B",
        "accent": "#38BDF8",
        "accent_alt": "#818CF8",
        "emerald": "#34D399",
        "bar_bg": "#182234",
        "bar_empty": "#1B2638",
        "chip_bg": "#0F1A2B",
        "chip_border": "#22344D",
    },
    "light": {
        "bg_start": "#FFFFFF",
        "bg_end": "#F8FAFC",
        "border": "#E2E8F0",
        "divider": "#E2E8F0",
        "text_primary": "#0F172A",
        "text_secondary": "#334155",
        "text_muted": "#64748B",
        "accent": "#0284C7",
        "accent_alt": "#4F46E5",
        "emerald": "#059669",
        "bar_bg": "#E2E8F0",
        "bar_empty": "#E2E8F0",
        "chip_bg": "#F1F5F9",
        "chip_border": "#CBD5E1",
    },
}


def resolve_token() -> str:
    token = os.getenv("METRICS_TOKEN") or os.getenv("GITHUB_TOKEN")
    if token:
        return token.strip()
    out = subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    if not out:
        raise RuntimeError("No GitHub token found in METRICS_TOKEN, GITHUB_TOKEN, or gh auth token.")
    return out


def fetch_github_data(token: str) -> dict:
    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-profile-metrics",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL error: {data['errors']}")
    return data["data"]["user"]


def compute_languages(repos: list[dict]) -> list[tuple[str, float, str]]:
    sizes: Counter[str] = Counter()
    colors: dict[str, str] = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in EXCLUDE_LANGUAGES:
                continue
            sizes[name] += edge["size"]
            if edge["node"].get("color"):
                colors[name] = edge["node"]["color"]

    total = sum(sizes.values()) or 1
    top_items = sizes.most_common(5)
    top_sum = sum(size for _, size in top_items)
    other = total - top_sum

    result = [
        (name, (size / total) * 100.0, colors.get(name, "#94A3B8"))
        for name, size in top_items
    ]
    if other > 0 and (other / total) * 100.0 >= 0.3:
        result.append(("Other", (other / total) * 100.0, "#64748B"))
    return result


def escape_xml(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render_svg(theme_name: str, stats: dict) -> str:
    t = THEMES[theme_name]
    weeks: list[int] = stats["weeks_26"]
    max_week = max(weeks) if weeks else 1

    # Build 26-week sqrt-scaled bar chart (legible across normal + sprint weeks)
    chart_x = 36
    chart_y = 118
    chart_h = 56
    bar_w = 10
    bar_gap = 5
    bars_svg = []
    for idx, count in enumerate(weeks):
        x = chart_x + idx * (bar_w + bar_gap)
        if count <= 0:
            h = 3
            y = chart_y + chart_h - h
            fill = t["bar_empty"]
            opacity = "0.7"
        else:
            ratio = math.sqrt(count) / math.sqrt(max_week) if max_week > 0 else 0
            h = max(6, round(ratio * chart_h))
            y = chart_y + chart_h - h
            if count == max_week:
                fill = t["emerald"]
                opacity = "1.0"
            elif ratio >= 0.35:
                fill = t["accent"]
                opacity = "0.92"
            else:
                fill = t["accent_alt"]
                opacity = "0.75"
        bars_svg.append(
            f'<rect x="{x}" y="{y}" width="{bar_w}" height="{h}" rx="2.5" fill="{fill}" fill-opacity="{opacity}"/>'
        )

    # Language stacked bar + 2-column legend
    lang_x = 500
    lang_bar_y = 66
    lang_bar_w = 364
    lang_bar_h = 10
    segments_svg = []
    cursor_x = float(lang_x)
    langs = stats["languages"]
    for idx, (name, pct, color) in enumerate(langs):
        seg_w = max(3.0, (pct / 100.0) * lang_bar_w)
        if idx == len(langs) - 1:
            seg_w = max(2.0, (lang_x + lang_bar_w) - cursor_x)
        segments_svg.append(
            f'<rect x="{cursor_x:.1f}" y="{lang_bar_y}" width="{seg_w:.1f}" height="{lang_bar_h}" fill="{color}"/>'
        )
        cursor_x += seg_w

    legend_svg = []
    for idx, (name, pct, color) in enumerate(langs):
        col = idx % 2
        row = idx // 2
        lx = lang_x + col * 192
        ly = 104 + row * 28
        pct_x = lx + 172
        legend_svg.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.2" fill="{color}"/>'
            f'<text x="{lx + 16}" y="{ly}" fill="{t["text_secondary"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif" font-size="12.5" font-weight="500">{escape_xml(name)}</text>'
            f'<text x="{pct_x}" y="{ly}" text-anchor="end" fill="{t["text_muted"]}" font-family="ui-monospace, SFMono-Regular, \'SF Mono\', Menlo, Consolas, monospace" font-size="11.5" font-weight="600">{pct:.1f}%</text>'
        )

    total_str = f"{stats['total_contributions']:,}"
    updated_str = stats["updated_utc"]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="214" viewBox="0 0 900 214" role="img" aria-label="GitHub Engineering Telemetry for {escape_xml(USERNAME)}">
  <defs>
    <linearGradient id="m-bg-{theme_name}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_start']}"/>
      <stop offset="100%" stop-color="{t['bg_end']}"/>
    </linearGradient>
    <clipPath id="lang-clip-{theme_name}">
      <rect x="{lang_x}" y="{lang_bar_y}" width="{lang_bar_w}" height="{lang_bar_h}" rx="5"/>
    </clipPath>
  </defs>

  <rect x="1" y="1" width="898" height="212" rx="14" fill="url(#m-bg-{theme_name})" stroke="{t['border']}" stroke-width="1.2"/>

  <!-- Left panel: Contributions -->
  <text x="36" y="34" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="10.5" font-weight="600" letter-spacing="1.1">ACTIVITY TELEMETRY · LAST 12 MONTHS</text>

  <text x="36" y="76" fill="{t['text_primary']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="34" font-weight="700" letter-spacing="-0.8">{total_str}</text>
  <text x="{44 + len(total_str) * 20}" y="74" fill="{t['text_muted']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="13.5" font-weight="500">contributions</text>

  <!-- Inline micro-KPIs -->
  <g transform="translate(36, 98)" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="11.2">
    <text x="0" y="0" fill="{t['accent']}" font-weight="700">{stats['public_repos']}</text>
    <text x="24" y="0" fill="{t['text_muted']}">public repos</text>

    <text x="128" y="0" fill="{t['accent_alt']}" font-weight="700">{stats['pull_requests']}</text>
    <text x="150" y="0" fill="{t['text_muted']}">PRs</text>

    <text x="194" y="0" fill="{t['emerald']}" font-weight="700">{stats['active_since']}</text>
    <text x="232" y="0" fill="{t['text_muted']}">on GitHub</text>
  </g>

  <!-- 26-week spark bars -->
  <line x1="36" y1="175" x2="424" y2="175" stroke="{t['divider']}" stroke-width="1"/>
  {"".join(bars_svg)}
  <text x="36" y="193" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="9.8">26-week cadence (sqrt-scaled)</text>
  <text x="424" y="193" text-anchor="end" fill="{t['emerald']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="9.8">peak: {max_week:,}/wk</text>

  <!-- Center Divider -->
  <line x1="464" y1="24" x2="464" y2="190" stroke="{t['divider']}" stroke-width="1"/>

  <!-- Right panel: Languages -->
  <text x="{lang_x}" y="34" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="10.5" font-weight="600" letter-spacing="1.1">PUBLIC CODEBASE · TOP LANGUAGES</text>
  <text x="{lang_x}" y="53" fill="{t['text_secondary']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="11.5">Public source code share (excl. .ipynb output blobs)</text>

  <rect x="{lang_x}" y="{lang_bar_y}" width="{lang_bar_w}" height="{lang_bar_h}" rx="5" fill="{t['bar_bg']}"/>
  <g clip-path="url(#lang-clip-{theme_name})">
    {"".join(segments_svg)}
  </g>

  <!-- Legend -->
  {"".join(legend_svg)}

  <!-- Footer -->
  <text x="{lang_x}" y="193" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="9.8">Source: GitHub GraphQL API</text>
  <text x="{lang_x + lang_bar_w}" y="193" text-anchor="end" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="9.8">Synced {escape_xml(updated_str)}</text>
</svg>
"""


def main() -> None:
    token = resolve_token()
    user = fetch_github_data(token)
    contrib = user["contributionsCollection"]
    cal = contrib["contributionCalendar"]
    weeks_all = [
        sum(day["contributionCount"] for day in w["contributionDays"])
        for w in cal["weeks"]
    ]
    weeks_26 = weeks_all[-26:] if len(weeks_all) >= 26 else weeks_all

    stats = {
        "total_contributions": cal["totalContributions"],
        "public_repos": user["repositories"]["totalCount"],
        "pull_requests": contrib["totalPullRequestContributions"],
        "active_since": user["createdAt"][:4],
        "weeks_26": weeks_26,
        "languages": compute_languages(user["repositories"]["nodes"]),
        "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    }

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        out_path = ASSETS_DIR / f"metrics-{theme}.svg"
        out_path.write_text(render_svg(theme, stats), encoding="utf-8")
        print(f"Wrote {out_path} ({stats['total_contributions']} contributions)")


if __name__ == "__main__":
    main()

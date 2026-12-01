#!/usr/bin/env python3
"""Rewrite the leaderboard table in README.md from the Advent of Code private leaderboard API.

Env vars:
  AOC_SESSION      session cookie value from adventofcode.com (required, keep it a secret)
  AOC_LEADERBOARD  private leaderboard id (default: 5880387)
  AOC_YEAR         event year (default: 2026)
"""
import json
import os
import re
import urllib.request

year = os.environ.get("AOC_YEAR", "2026")
board = os.environ.get("AOC_LEADERBOARD", "5880387")
session = os.environ["AOC_SESSION"]

req = urllib.request.Request(
    f"https://adventofcode.com/{year}/leaderboard/private/view/{board}.json",
    headers={
        "Cookie": f"session={session}",
        "User-Agent": "github.com/Cornell-High-Frequency-Trading-Club/advent-of-code leaderboard updater",
    },
)
data = json.load(urllib.request.urlopen(req, timeout=30))

members = sorted(
    data["members"].values(),
    key=lambda m: (-m["local_score"], -m["stars"], (m["name"] or "").lower()),
)

rows = ["| Rank | Name | Stars | Local score | Days completed |",
        "|------|------|-------|-------------|----------------|"]
for i, m in enumerate(members, 1):
    name = m["name"] or f"anonymous user #{m['id']}"
    days = sum(1 for d in m["completion_day_level"].values() if len(d) == 2)
    rows.append(f"| {i} | {name} | {m['stars']} | {m['local_score']} | {days} |")

block = "<!-- leaderboard:start -->\n" + "\n".join(rows) + "\n<!-- leaderboard:end -->"
readme = open("README.md").read()
new, n = re.subn(r"<!-- leaderboard:start -->.*?<!-- leaderboard:end -->", lambda _: block, readme, flags=re.S)
if n != 1:
    raise SystemExit("leaderboard markers not found in README.md")
if new != readme:
    open("README.md", "w").write(new)
    print("README updated")
else:
    print("no change")

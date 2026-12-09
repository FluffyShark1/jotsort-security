"""Rewrites the stats block in README.md from Jotsort's daily public snapshot.

Only accepts the expected fields in the expected shapes, so nothing unexpected
from the network can end up in the README.
"""
import json, re, sys, urllib.request

URL = "https://jotsort.pages.dev/api/public-stats"
with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "jotsort-security-stats"}), timeout=20) as r:
    data = json.load(r)

def num(v):
    v = str(v)
    if not re.fullmatch(r"\d{1,3}(,\d{3})*\+?", v):
        sys.exit(f"unexpected value: {v!r}")
    return v

reported, blocked = num(data["reported"]), num(data["blocked"])
as_of = str(data["asOf"])
if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", as_of):
    sys.exit(f"unexpected date: {as_of!r}")

readme = open("README.md", encoding="utf-8").read()
stats = ("<!-- stats:start -->\n\n| | |\n|---|---|\n"
         "| Layers of defense | 19, in five groups from the browser to the database |\n"
         f"| Attackers reported to AbuseIPDB (last 90 days) | {reported} |\n"
         f"| Addresses blocked automatically (last 90 days) | {blocked} |\n"
         "| Passwords stored | 0 (sign-in is through Google) |\n\n<!-- stats:end -->")
date = f"<!-- stats-date:start -->\n\n*Figures updated daily, rounded down. Last update: {as_of} (UTC).*\n\n<!-- stats-date:end -->"
new = re.sub(r"<!-- stats:start -->.*?<!-- stats:end -->", stats, readme, flags=re.S)
new = re.sub(r"<!-- stats-date:start -->.*?<!-- stats-date:end -->", date, new, flags=re.S)
if new != readme:
    open("README.md", "w", encoding="utf-8").write(new)
    print("updated")
else:
    print("no change")

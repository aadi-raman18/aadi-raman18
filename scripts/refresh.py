import json
import re
import subprocess
from pathlib import Path

query = """query {
  user(login: "aadi-raman18") {
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER) {
      totalCount
      nodes { isFork }
      pageInfo { hasNextPage }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount weekday } }
      }
    }
  }
}"""
result = subprocess.run(
    ["gh", "api", "graphql", "-f", f"query={query}"],
    check=True, capture_output=True, text=True,
)
data = json.loads(result.stdout)
user = data["data"]["user"]
repositories = user["repositories"]
if repositories["pageInfo"]["hasNextPage"]:
    raise RuntimeError("Repository count exceeds the supported page size")
calendar = user["contributionsCollection"]["contributionCalendar"]
days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
Path("profile-data.json").write_text(json.dumps(data))
try:
    subprocess.run(["python3", "scripts/render.py"], check=True)
finally:
    Path("profile-data.json").unlink(missing_ok=True)

total = repositories["totalCount"]
original = sum(not repository["isFork"] for repository in repositories["nodes"])
contributions = calendar["totalContributions"]
start, end = days[0]["date"], days[-1]["date"]
peak = max(day["contributionCount"] for day in days)
readme = Path("README.md")
content = readme.read_text()
content = re.sub(r'!\[GitHub snapshot[^\]]*\]\(assets/telemetry.svg\)',
                 f'![GitHub snapshot on {end}. {total} public repositories, {original} non-fork repositories, and {contributions} contributions in the displayed calendar.](assets/telemetry.svg)', content)
content = re.sub(r'\*\*\d+ public repositories\*\* · \*\*\d+ non-fork repositories\*\* · \*\*\d+ contributions\*\*',
                 f'**{total} public repositories** · **{original} non-fork repositories** · **{contributions} contributions**', content)
content = re.sub(r'GitHub snapshot captured .*? The contribution calendar spans .*?\.',
                 f'GitHub snapshot captured {end}. The contribution calendar spans {start} through {end}.', content)
content = re.sub(r'The peak is \d+ contributions in one day\.', f'The peak is {peak} contributions in one day.', content)
readme.write_text(content)

"""Ask GitHub for the last year of contributions and print them as [date, count] pairs."""
import json
import os
import urllib.request

QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { weeks { contributionDays { date contributionCount } } } } } }"""

request = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"login": os.environ["LOGIN"]}}).encode(),
    headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]},
)
with urllib.request.urlopen(request) as answer:
    weeks = json.load(answer)["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
print(json.dumps([[d["date"], d["contributionCount"]] for week in weeks for d in week["contributionDays"]]))

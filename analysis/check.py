"""Check the published table and summarize the selective topic results."""
import csv
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def rows(name):
    with (root / "results" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


article = (root / "report/article.html").read_text(encoding="utf-8")
chart = article.split("All methods on the same 14B models:")[1].split("The biggest difference in the chart")[0]
labels = []
for line in chart.splitlines():
    text = " ".join(re.sub("<[^>]*>", " ", line).split())
    if 'class="fig-part' in line:
        group = text.removeprefix("Inside the model, ")
        if group.startswith("with 20 normal models"):
            group = "with 20 normal models"
    if 'class="bar-row"' in line:
        match = re.match(r"(.+?) (\d+) \(\d+%\) (\d+)(?:–(\d+))? false alert", text)
        method, count, low, high = match.groups()
        labels.append([group, method, count, "56", low, high or low, "56"])
if len(labels) != 12 or labels != [list(r.values()) for r in rows("detection-14b.csv")]:
    raise ValueError("14B comparison differs from the article")
print("All 12 detection rows match the article.")
topics = rows("topic-identification.csv")
for row in topics + rows("validation.csv"):
    if not 0 <= int(row["count"]) <= int(row["total"]):
        raise ValueError(row)
counts = {r["outcome"]: int(r["count"]) for r in topics if r["task"] == "selective"}
named = counts["correct"] + counts["incorrect"]
if named + counts["abstained"] != 1928:
    raise ValueError("Incomplete topic results")
print(f"Selective precision {counts['correct'] / named:.1%}, coverage {named / 1928:.1%}")

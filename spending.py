import csv
from collections import defaultdict

# The CSV needs these headers: date (YYYY-MM-DD), category, amount
totals = defaultdict(lambda: defaultdict(float))
with open("spending.csv", newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        totals[row["date"][:7]][row["category"]] += float(row["amount"])

months = sorted(totals)
if len(months) < 2:
    raise SystemExit("Need at least two months of data.")

old, new = totals[months[-2]], totals[months[-1]]
a, b = sum(old.values()), sum(new.values())
change = f"{(b - a) / a * 100:+.1f}%" if a else "no percentage"
print(f"{months[-2]}: {a:,.2f}  {months[-1]}: {b:,.2f}  change: {change}")

print("Biggest changes by category:")
diffs = {c: new.get(c, 0) - old.get(c, 0) for c in set(old) | set(new)}
for name, diff in sorted(diffs.items(), key=lambda x: -abs(x[1]))[:3]:
    print(f"  {name}: {diff:+,.2f}")

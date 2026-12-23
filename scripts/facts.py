"""Print the figures quoted in README.md and the chart titles, from data/.
    python3 scripts/facts.py
"""
import csv, pathlib

rows = list(csv.DictReader(open(pathlib.Path(__file__).resolve().parent.parent / "data" / "rail-travel.csv")))
D = {(r["country"], int(r["year"])): r for r in rows}
last = max(y for _, y in D)
km = lambda c, y: float(D[c, y]["million_passenger_km"]) if (c, y) in D and D[c, y]["million_passenger_km"] else None
C = sorted({c for c, _ in D})
broken = {r["country"] for r in rows if r["new_method"] == "yes" and int(r["year"]) > 2019}
print(len(C), "places; new method after 2019:", broken)
chg = sorted(((100 * (km(c, last) / km(c, 2019) - 1), c) for c in C if km(c, last) and km(c, 2019) and km(c, 2019) >= 100 and c not in broken), reverse=True)
print("change since 2019, %:", [(c, round(p)) for p, c in chg])
print(len(chg), "countries;", sum(p > 0 for p, _ in chg), "up")
print("km for each resident", last, sorted(((int(D[c, last]["km_per_resident"]), c) for c in C if (c, last) in D and D[c, last]["km_per_resident"]), reverse=True))
for c in ("Spain", "Greece", "Portugal", "Germany", "France", "Switzerland", "Romania", "Croatia"):
    print(c, {y: km(c, y) for y in (2004, 2008, 2012, 2019, 2020, 2022, 2023, 2024, last)})
print("EU", [(y, km("European Union", y)) for y in range(2004, last + 1) if km("European Union", y)])
print("no", last, "figure:", [c for c in C if not km(c, last)])

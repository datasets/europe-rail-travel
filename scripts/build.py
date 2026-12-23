"""Build data/ from archive/: how far people travel by train, by European country and year.
    python3 scripts/build.py        (standard library only)
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = {"EU27_2020": "European Union"}


def stop(msg):
    raise SystemExit("build: " + msg)


def read(name, dims):
    d = json.load(open(ROOT / "archive" / f"{name}.json"))
    ids, size = d["id"], d["size"]
    if ids != dims:
        stop(f"{name}: the table's layout has changed: {ids}")
    codes = {k: list(v["category"]["index"]) for k, v in d["dimension"].items()}
    out = {}
    for i, v in d["value"].items():
        n, key = int(i), []
        for k, s in zip(reversed(ids), reversed(size)):
            key.append(codes[k][n % s])
            n //= s
        _, what, geo, year = key[::-1]
        out[what, geo, int(year)] = v, d.get("status", {}).get(i, "")
    return out, d["dimension"]["geo"]["category"]["label"]


rail, labels = read("rail_pa_total", ["freq", "unit", "geo", "time"])
people, _ = read("demo_gind", ["freq", "indic_de", "geo", "time"])
if {k[0] for k in rail} != {"MIO_PKM", "THS_PAS"}:
    stop("the units have changed")
name = lambda g: NAMES.get(g, labels[g])
rows = []
for g in sorted({k[1] for k in rail}, key=name):
    for y in sorted({k[2] for k in rail if k[1] == g}):
        km, flag = rail.get(("MIO_PKM", g, y), (None, ""))
        trips = rail.get(("THS_PAS", g, y), (None, ""))[0]
        pop = people.get(("AVG", g, y), (None, ""))[0]
        each = km * 1e6 / pop if km is not None and pop else None
        if each is not None and each > 5000:
            stop(f"{g} {y}: {each:.0f} km for each resident")
        rows.append([name(g), g, y, "" if km is None else round(km), "" if trips is None else f"{trips / 1000:.1f}",
                     "" if pop is None else round(pop), "" if each is None else round(each), "yes" if "b" in flag else "no"])
if len({r[1] for r in rows}) < 30:
    stop("countries are missing")
(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data" / "rail-travel.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["country", "country_code", "year", "million_passenger_km", "million_trips", "population", "km_per_resident", "new_method"])
    w.writerows(rows)
print(len(rows), "rows,", len({r[1] for r in rows}), "places, to", max(r[2] for r in rows))

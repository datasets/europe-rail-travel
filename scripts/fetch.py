"""Download Eurostat's yearly rail passenger table (rail_pa_total) and average population (demo_gind).
    python3 scripts/fetch.py        (standard library only)

Writes archive/rail_pa_total.json, archive/demo_gind.json (both JSON-stat) and archive/sources.json.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
# The EU, its members, EFTA and the candidate countries that are in the table. Eurostat also has Kosovo and the United
# Kingdom (to 2019), but doesn't allow commercial reuse of figures for countries outside those groups.
GEO = "EU27_2020 BE BG CZ DK DE EE IE EL ES FR HR IT LV LT LU HU NL AT PL PT RO SI SK FI SE NO CH LI BA ME MK TR UA"
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
geo = "".join(f"&geo={g}" for g in GEO.split())
FILES = {"rail_pa_total.json": f"{API}rail_pa_total?format=JSON&lang=en{geo}",
         "demo_gind.json": f"{API}demo_gind?format=JSON&lang=en&indic_de=AVG&sinceTimePeriod=2004{geo}"}


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


bodies, log = {n: get(u) for n, u in FILES.items()}, []
for n, body in bodies.items():
    d = json.loads(body)
    if not d.get("value"):
        raise SystemExit(f"fetch: Eurostat returned no values for {n}")
    log.append({"name": n, "url": FILES[n], "bytes": len(body), "updatedByEurostat": d["updated"], "sha256": hashlib.sha256(body).hexdigest()})
ARCHIVE.mkdir(exist_ok=True)
for n, body in bodies.items():
    (ARCHIVE / n).write_bytes(body)
(ARCHIVE / "sources.json").write_text(json.dumps({"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": log}, indent=2) + "\n")
print([(f["name"], f["bytes"], f["updatedByEurostat"]) for f in log])

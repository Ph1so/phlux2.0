"""One-off probe: send the scraper's own first-page request to a few Workday boards
and print what comes back. Six requests in all, spaced out."""
import csv, time, json, datetime
import requests
from phlux.adapters.base import HEADERS
from phlux.adapters.workday import parse_board

PLAN = [("General Motors", 0), ("ABB", 20), ("Nvidia", 3), ("Unity", 3), ("Salesforce", 3), ("Slate Auto", 3)]
rows = {r[0]: r[1] for r in csv.reader(open("companies.csv", encoding="utf-8")) if len(r) >= 3}
for name, wait in PLAN:
    time.sleep(wait)
    url = rows[name].split("->")[0]
    board = parse_board(url)
    body = {"appliedFacets": board.facets, "limit": 20, "offset": 0, "searchText": board.search}
    start = time.time()
    r = requests.post(board.api, json=body, headers={**HEADERS, "Accept": "application/json", "Referer": url}, timeout=30)
    took = time.time() - start
    keep = {k: v for k, v in r.headers.items() if k.lower() not in ("set-cookie",)}
    total = r.json().get("total") if r.ok else None
    print(json.dumps({"at": datetime.datetime.utcnow().isoformat(timespec="seconds"), "board": name,
                      "host": board.api.split("/")[2], "status": r.status_code, "seconds": round(took, 2),
                      "total_jobs": total, "headers": keep, "body": r.text[:300] if not r.ok else ""}, indent=1))

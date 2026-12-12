"""Copy the Summary tab of the App download Google Sheet into data.json.

Run by .github/workflows/refresh-data.yml every hour. The sheet must be shared as
"Anyone with the link can view". Uses only the Python standard library.
"""
import csv
import io
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta

SHEET_ID = os.environ.get("SHEET_ID", "114v9hueNT6y2MsTaYccdiGef6u7f9sSmOiwSYZ7ZbfI")
TAB = os.environ.get("SHEET_TAB", "Summary")
RANGE = os.environ.get("SHEET_RANGE", "A1:J20000")
OUT = os.environ.get("OUT_FILE", "data.json")
EXPECTED = ["Code", "Cluster", "Outlet Name", "Outlet_id", "dt",
            "NOB", "Number", "GNumber", "ECOM", "App download"]

url = ("https://docs.google.com/spreadsheets/d/%s/gviz/tq?tqx=out:csv&headers=1&sheet=%s&range=%s"
       % (SHEET_ID, urllib.parse.quote(TAB), RANGE))
with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "kpn-dashboard"}), timeout=60) as r:
    text = r.read().decode("utf-8")
if text.lstrip().startswith("<"):
    sys.exit("Got a web page instead of CSV: is the sheet shared as 'Anyone with the link can view'?")

rows = [[c.strip() for c in row] for row in csv.reader(io.StringIO(text))]
if not rows:
    sys.exit("The Summary tab came back empty.")
header = rows[0]
missing = [h for h in EXPECTED if h not in header]
if missing:
    sys.exit("Summary tab is missing columns: %s (got %s)" % (missing, header))
data = [header] + [r for r in rows[1:] if r and r[0]]

ist = timezone(timedelta(hours=5, minutes=30))
payload = {"rows": data}
new = json.dumps(payload, ensure_ascii=False, indent=1)

# Only stamp a new time when the numbers changed, so unchanged hours make no commit.
old_rows = None
if os.path.exists(OUT):
    try:
        with open(OUT, encoding="utf-8") as f:
            old_rows = json.load(f).get("rows")
    except Exception:
        pass
if old_rows == data:
    print("No change in the Summary tab (%d rows)." % (len(data) - 1))
    sys.exit(0)

payload["updated_at"] = datetime.now(ist).strftime("%d/%m/%Y %H:%M IST")
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=1)
print("Wrote %d rows to %s." % (len(data) - 1, OUT))

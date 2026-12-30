"""Run DriftWatch via Apify API. Usage: APIFY_TOKEN=... python3 run_actor.py"""
import json, os, urllib.request
token = os.environ["APIFY_TOKEN"]
body = json.dumps({"endpoints": [{"mode": "snapshot", "url": "https://jsonplaceholder.typicode.com/users/1"}]}).encode()
req = urllib.request.Request(
    "https://api.apify.com/v2/acts/decorous_mordenite~api-schema-drift-monitor/run-sync-get-dataset-items",
    data=body, headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=300) as r:
    print(json.dumps(json.load(r), indent=2))

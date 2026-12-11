import json
from urllib.parse import urlencode
from urllib.request import urlopen


def totals_by_group(base):
    totals = {}
    seen = set()
    cursor = None
    while True:
        query = urlencode({} if cursor is None else {"cursor": cursor})
        url = f"{base}/feed"
        if query:
            url = f"{url}?{query}"
        with urlopen(url, timeout=10) as response:
            data = json.load(response)
        for item in data["items"]:
            if item["id"] in seen:
                continue
            seen.add(item["id"])
            totals[item["group"]] = totals.get(item["group"], 0) + item["amount"]
        cursor = data.get("next_cursor")
        if cursor is None:
            break
    return totals

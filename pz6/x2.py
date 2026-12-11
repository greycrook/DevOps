import json
from urllib.parse import urlencode
from urllib.request import urlopen


def shortest(base, section, phrase):
    query = urlencode({"section": section, "q": phrase})
    with urlopen(f"{base}/search?{query}", timeout=10) as response:
        data = json.load(response)
    items = data["items"]
    if not items:
        return None
    return min(items, key=lambda item: (item["minutes"], item["id"]))["id"]

import requests


def sign_text(base, item_id):
    response = requests.get(f"{base}/plants/{item_id}", timeout=10)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    data = response.json()
    card = data.get("card", data)
    if card.get("short"):
        return card["short"]
    return card["title"]

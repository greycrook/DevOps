import json
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError


def release_state(base, run_id, sha):
    try:
        response = urlopen(f"{base}/runs/{run_id}", timeout=10)
    except HTTPError:
        return "UNKNOWN"
    with response:
        if response.status != 200:
            return "UNKNOWN"
        run = json.load(response)
    if run.get("head_sha") != sha:
        return "UNKNOWN"
    status = run.get("status")
    conclusion = run.get("conclusion")
    if status in ("queued", "in_progress") and conclusion is None:
        return "WAIT"
    if status == "completed" and conclusion in ("failure", "cancelled", "timed_out"):
        return "HOLD"
    if status != "completed" or conclusion != "success":
        return "UNKNOWN"
    query = urlencode({"query": 'up{job="flora"}'})
    try:
        response = urlopen(f"{base}/api/v1/query?{query}", timeout=10)
    except HTTPError:
        return "UNKNOWN"
    with response:
        if response.status != 200:
            return "UNKNOWN"
        metrics = json.load(response)
    if metrics.get("status") != "success" or (metrics.get("data") or {}).get("resultType") != "vector":
        return "UNKNOWN"
    found = {"flora-a": [], "flora-b": []}
    for row in metrics["data"]["result"]:
        instance = (row.get("metric") or {}).get("instance")
        if instance not in found:
            continue
        value = row.get("value")
        if isinstance(value, list) and len(value) == 2 and value[1] in ("0", "1"):
            found[instance].append(value[1])
        else:
            found[instance].append(None)
    a_values = found["flora-a"]
    b_values = found["flora-b"]
    a = a_values[0] if len(a_values) == 1 and a_values[0] in ("0", "1") else None
    b = b_values[0] if len(b_values) == 1 and b_values[0] in ("0", "1") else None
    if a == "1" and b == "1":
        return "READY"
    if a == "0" or b == "0":
        return "HOLD"
    return "UNKNOWN"

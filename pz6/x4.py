import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError


def submit_job(base, ref, action):
    body = json.dumps({"ref": ref, "action": action}).encode("utf-8")
    request = Request(f"{base}/jobs", data=body, method="POST")
    request.add_header("Content-Type", "application/json")
    try:
        response = urlopen(request, timeout=10)
    except HTTPError as error:
        if error.code == 422:
            return None
        raise
    return json.load(response)["job_id"]

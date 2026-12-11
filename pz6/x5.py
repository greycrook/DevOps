from time import sleep
from urllib.request import Request, urlopen
from urllib.error import HTTPError


def size_with_retry(base, key, pause=sleep):
    url = f"{base}/assets/{key}"
    for attempt in range(1, 4):
        try:
            response = urlopen(Request(url, method="HEAD"), timeout=10)
            return int(response.headers["Content-Length"])
        except HTTPError as error:
            if error.code == 404:
                return None
            if error.code == 403:
                raise PermissionError()
            if error.code in (429, 503):
                if attempt == 3:
                    raise RuntimeError()
                pause(int(error.headers["Retry-After"]))
                continue
            raise

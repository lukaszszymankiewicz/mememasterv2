from http.client import RemoteDisconnected

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.102 Safari/537.36",
}


def requests_retry_session(
    retries=3,
    backoff_factor=0.3,
    status_forcelist=(500, 502, 504),
    session=None,
):
    session = session or requests.Session()
    retry = Retry(
        total=retries,
        read=retries,
        connect=retries,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
        allowed_methods=frozenset(['GET', 'POST', 'PUT', 'DELETE', 'HEAD', 'OPTIONS']),
        raise_on_status=False,
    )
    adapter = HTTPAdapter(max_retries=retry)

    session.mount('http://', adapter)
    session.mount('https://', adapter)

    return session


def get_url_content(url: str) -> str:
    """Get url content.

    Attrs:
        url - string representation of site to get content on.

    Returns:
        bytes object representing site content.

    """
    try:
        session = requests_retry_session()
        response = session.get(url=url, timeout=10, headers=HEADERS)
        response.raise_for_status()

    except RemoteDisconnected:
        print("RemoteDisconnected error occurred. Consider retrying the request.")
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")

    if not response.ok:
        print("Something wrong with the connection!")

    return response.content

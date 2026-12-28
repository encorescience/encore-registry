"""HTTP requests that are tried again when a server is briefly unavailable, and fail with an error otherwise."""
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

_session = requests.Session()
_session.mount("https://", HTTPAdapter(max_retries=Retry(total=8, backoff_factor=1.5, backoff_max=60, status_forcelist=(429, 500, 502, 503, 504))))


def get(url: str, **kwargs) -> requests.Response:
    r = _session.get(url, timeout=300, **kwargs)
    r.raise_for_status()
    return r

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def create_retry_session(
    retries=3,
    backoff_factor=1,
    status_forcelist=(500, 502, 503, 504)
):
    retry_strategy = Retry(
        total=retries,
        status=retries,
        read=retries,
        connect=retries,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
        allowed_methods=["GET", "POST", "PUT", "PATCH", "DELETE"]
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)

    session = requests.Session()
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


# This class is created to retry the request if any failed, automatically 3 times. 
# “I implement retries using urllib3’s Retry with a requests Session, which is cleaner and avoids manual retry loops.”

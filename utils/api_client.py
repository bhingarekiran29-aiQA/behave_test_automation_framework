import requests
from utils.api_session import create_retry_session

class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = create_retry_session()  # This line is added to retry the request if failed. 

    def _build_url(self, endpoint, path_params=None):
        """
        Replace path params in endpoint
        Example: /users/{id} → /users/123
        """
        if path_params:
            endpoint = endpoint.format(**path_params)
        return f"{self.base_url}{endpoint}"

    def _request(
        self,
        method,
        endpoint,
        auth=None,
        headers=None,
        query_params=None,
        path_params=None,
        body=None
    ):
        url = self._build_url(endpoint, path_params)

        response = requests.request(
            method=method,
            url=url,
            auth=auth,
            headers=headers,
            params=query_params,
            json=body
        )

        return response

    # ---------- HTTP METHODS ----------

    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self._request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self._request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self._request("DELETE", endpoint, **kwargs)

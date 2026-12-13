
import requests

from api.config.api_config_reader import APIConfigReader


class APIClient:

    def __init__(self, environment="QA"):
        self.base_url = APIConfigReader.get_base_url(environment).rstrip("/")
        self.timeout = APIConfigReader.get_timeout()
        self.session = requests.Session()

        self.session.headers.update({
            "Accept": "application/json"
        })

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        headers = kwargs.pop("headers", {})

        kwargs["headers"] = {
            **self.session.headers,
            **headers
        }

        kwargs.setdefault("timeout", self.timeout)

        response = self.session.request(
            method=method,
            url=url,
            **kwargs
        )

        return response

    def get(self, endpoint, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)

    def close(self):
        self.session.close()

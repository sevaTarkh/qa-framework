import logging
import time
import json

import requests
import allure

logger = logging.getLogger(__name__)


class APIClient:
    def __init__(self, base_url: str, timeout: int = 5, trust_env: bool = True):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
        self.session.trust_env = trust_env

    def _build_url(self, endpoint: str):
        if not endpoint.startswith('/'):
            endpoint = '/' + endpoint
        return self.base_url + endpoint

    def _request(self, method, endpoint, **kwargs):
        url = self._build_url(endpoint=endpoint)
        data = kwargs.get("json")
        logger.info("Метод: %s, URL: %s", method, url)
        logger.debug("Тело запроса: %s", data)
        if data is not None:
            allure.attach(
                json.dumps(data, ensure_ascii=False, indent=2),
                name="Тело запроса",
                attachment_type=allure.attachment_type.JSON,
            )
        start_time = time.perf_counter()

        response = self.session.request(method, url, timeout=self.timeout, **kwargs)

        elapsed = time.perf_counter() - start_time
        logger.info("Статус ответа: %s, время %.2fс", response.status_code, elapsed)
        try:
            allure.attach(
                json.dumps(response.json(), ensure_ascii=False, indent=2),
                name="Тело ответа",
                attachment_type=allure.attachment_type.JSON,
            )
        except ValueError:
            allure.attach(
                response.text,
                name="Тело ответа",
                attachment_type=allure.attachment_type.TEXT,
            )
        return response

    def get(self, endpoint: str, headers: dict | None = None, params=None):
        return self._request(method="GET", endpoint=endpoint, headers=headers, params=params)

    def post(self, endpoint: str, payload, headers: dict | None = None):
        return self._request(method="POST", endpoint=endpoint, json=payload, headers=headers)

    def delete(self, endpoint: str, headers: dict | None = None):
        return self._request(method="DELETE", endpoint=endpoint, headers=headers)

    def patch(self, endpoint: str, payload, headers: dict | None = None):
        return self._request(method="PATCH", endpoint=endpoint, json=payload, headers=headers)

    def close(self):
        self.session.close()
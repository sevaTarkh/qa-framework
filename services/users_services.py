import allure


class UsersServices:
    def __init__(self, client):
        self.client = client

    @staticmethod
    def _auth(token: str | None) -> dict:
        headers = {}
        if token is not None:
            headers = {"Authorization": f"Bearer {token}"}
        return headers

    @allure.step("Зарегистрировать пользователя")
    def register(self, payload, endpoint="/users"):
        response = self.client.post(endpoint=endpoint, payload=payload)
        return response

    @allure.step("Логин пользователя")
    def login(self, payload, endpoint="/login"):
        response = self.client.post(endpoint=endpoint, payload=payload)
        return response

    @allure.step("Логаут пользователя")
    def logout(self, token, endpoint="/logout"):
        response = self.client.post(endpoint=endpoint, headers=self._auth(token))
        return response

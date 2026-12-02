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
    def logout(self, token, payload, endpoint="/logout"):
        response = self.client.post(endpoint=endpoint, headers=self._auth(token), payload=payload)
        return response

    @allure.step("Получение пользователя с id={user_id}")
    def get_user(self, user_id, token=None):
        response = self.client.get(endpoint=f'/users/{user_id}', headers=self._auth(token))
        return response

    @allure.step("Получение списка пользователей")
    def list_users(self, token=None, params: dict | None = None):
        return self.client.get(endpoint='/users', headers=self._auth(token), params=params)

    @allure.step("Обновление пользователя")
    def update_user(self, user_id, token=None, payload: dict | None = None):
        return self.client.patch(endpoint=f'/users/{user_id}', headers=self._auth(token), payload=payload)

    @allure.step("Удаляю пользователя")
    def delete_user(self, user_id, token=None):
        return self.client.delete(endpoint=f'/users/{user_id}', headers=self._auth(token))
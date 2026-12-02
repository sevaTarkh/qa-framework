import pytest
import allure

from model.users_model import UserModel
from factories.users import create_user

@allure.epic("Блок API")
@allure.feature('Пользователь')
@pytest.mark.regression
class TestUserApi:

    def test_user_registration(self, users_service, db_connection):
        payload = create_user()

        response = users_service.register(payload=payload)
        assert response.status_code == 201
        UserModel.model_validate(response.json())
        row = db_connection.fetch_one("SELECT * FROM users WHERE email = ?", (payload['email'],))
        assert row is not None
        assert row["role"] == "user"
        assert row["is_active"] == 1
        assert row["id"] == response.json()["id"]

    def test_login_user(self, users_service, registered_user):
        user = registered_user
        response = users_service.login(payload={"email": user['email'], "password": user['password']})
        assert response.status_code == 200
        assert response.json().get('token') is not None

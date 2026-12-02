import pytest
import allure

from model.users_model import UserModel
from factories.users import create_user

@allure.epic("Блок API")
@allure.feature('Пользователь')
@pytest.mark.regression
class TestUserApi:

    @allure.story("Регистрация")
    @pytest.mark.smoke
    def test_register_user_returns_201_and_saves_to_db(self, users_service, db_connection, new_user):
        response = users_service.register(payload=new_user)
        assert response.status_code == 201
        body = response.json()
        UserModel.model_validate(body)
        row = db_connection.fetch_one("SELECT * FROM users WHERE email = ?", (new_user['email'],))
        assert row is not None
        assert row["role"] == "user"
        assert row["is_active"] == 1
        assert row["id"] == body["id"]

    @allure.story("Логин")
    @pytest.mark.smoke
    def test_login_user(self, users_service, registered_user):
        user = registered_user
        response = users_service.login(payload={"email": user['email'], "password": user['password']})
        assert response.status_code == 200
        assert response.json().get('token') is not None

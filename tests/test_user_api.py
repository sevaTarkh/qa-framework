import pytest
import allure

from model.users_model import UserModel
from factories.users import create_user
from db.database import Database

@allure.epic("Блок API")
@allure.feature('Пользователь')
@pytest.mark.regression
class TestUserApi:

    def test_user_registration(self, users_service):
        payload = create_user()
        db_connection = Database(db_path='C:/Users/tarkh/PycharmProjects/demo-service/data/app.db')

        response = users_service.register(payload=payload)
        assert response.status_code == 201
        UserModel.model_validate(response.json())
        db_connection.fetch_one("SELECT * FROM users WHERE email = ?", (payload['email'],))
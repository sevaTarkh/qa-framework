import os
os.environ.setdefault("NO_PROXY", "127.0.0.1,localhost")

import pytest
from config.settings import Settings
from core.api_client import APIClient
from services.posts_service import PostsService
from db.database import Database
from services.users_services import UsersServices
from factories.users import create_user

def pytest_addoption(parser):
    parser.addoption(
        "--env",
        default="local",
        help="Какое окружение использовать: dev/stage/demo",
        choices=list(Settings().config)
    )


@pytest.fixture(scope="session")
def settings():
    return Settings()


@pytest.fixture(scope="session")
def env_name(request):
    return request.config.getoption("--env")


@pytest.fixture(scope="session")
def api_client(settings, env_name):
    config = settings.get_config(env_name)
    client = APIClient(base_url=config["base_url"], timeout=config["timeout"])
    yield client
    client.close()


@pytest.fixture
def posts_service(api_client):
    return PostsService(api_client)


@pytest.fixture(scope="session")
def users_service(api_client):
    return UsersServices(api_client)


@pytest.fixture
def db_connection(settings):
    database = Database(settings.config["local"]["db_path"])
    yield database
    database.close()


@pytest.fixture(scope="session")
def admin_token(users_service, settings):
    response = users_service.login(
        {"email": settings.config["local"]["admin_email"],
         "password": settings.config["local"]["admin_password"]}
    )
    assert response.status_code == 200
    return response.json()["token"]


@pytest.fixture
def registered_user(users_service, admin_token):
    user = create_user()
    response = users_service.register(payload=user)
    body = response.json()
    assert response.status_code == 201

    yield {'id': body['id'], 'email': body['email'], 'password': user['password']}

    users_service.delete_user(user_id=body['id'], token=admin_token)

@pytest.fixture
def new_user(users_service, db_connection, admin_token):
    user = create_user()          # только данные, в сервисе пользователя ещё нет
    yield user                    # тест получает данные и сам регистрирует

    # после теста: если пользователь появился, находим его и удаляем
    row = db_connection.fetch_one("SELECT id FROM users WHERE email = ?", (user["email"],))
    if row is not None:
        users_service.delete_user(user_id=row["id"], token=admin_token)
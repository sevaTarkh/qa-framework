import os
os.environ.setdefault("NO_PROXY", "127.0.0.1,localhost")

import pytest
from config.settings import Settings
from core.api_client import APIClient
from services.posts_service import PostsService
from db.database import Database
from services.users_services import UsersServices


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        default="local",
        help="Какое окружение использовать: dev/stage/demo",
        choices=list(Settings().config)
    )


@pytest.fixture(scope="function")
def settings():
    return Settings()


@pytest.fixture
def env_name(request):
    return request.config.getoption("--env")


@pytest.fixture
def api_client(settings, env_name):
    config = settings.get_config(env_name)
    client = APIClient(base_url=config["base_url"], timeout=config["timeout"])
    yield client
    client.close()


@pytest.fixture
def posts_service(api_client):
    return PostsService(api_client)


@pytest.fixture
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
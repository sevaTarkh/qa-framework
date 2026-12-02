class Settings:

    def __init__(self):
        self.config = {
            "dev": {"base_url": "https://dev.example.com", "timeout": 5},
            "stage": {"base_url": "https://stage.example.com", "timeout": 10},
            "demo": {"base_url": "https://jsonplaceholder.typicode.com", "timeout": 10},
            "local": {
                "base_url": "http://127.0.0.1:8000",
                "db_path": "C:/Users/tarkh/PycharmProjects/demo-service/data/app.db",
                "timeout": 10,
                "admin_email": "admin@example.com",
                "admin_password": "Admin12345",
                "trust_env": False
            }
        }

    def get_config(self, env: str):
        if env not in self.config:
            raise ValueError(f"Такого окружения нет, вот доступные {list(self.config)}")
        return self.config[env]

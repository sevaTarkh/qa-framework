from faker import Faker

def create_user(**overrides):
    faker = Faker()
    user = {
        "email": faker.email(),
        "password": faker.password(length=12)
    }

    user.update(overrides)

    return user
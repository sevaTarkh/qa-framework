from pydantic import BaseModel, ConfigDict


class UserModel(BaseModel):
    model_config = ConfigDict(strict=True)

    created_at: str
    email: str
    id: int
    is_active: bool
    role: str
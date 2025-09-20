from pydantic import BaseModel

class UserModel(BaseModel):
    name: str
    email: str
    age: int | None = None

class UpdateUserModel(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None

import pydantic

user_data = {"id": 1, "name": "Иван", "email": "ivan@example.com", "age": 30}
user_data2 = {"id": 2, "name": "Петр", "email": "petr@example.com"}


class UserModel(pydantic.BaseModel):
    id: int
    name: str
    age: int | None = None
    email: pydantic.EmailStr


users = [UserModel(**user_data), UserModel(**user_data2)]

[print(user.model_dump_json()) for user in users]

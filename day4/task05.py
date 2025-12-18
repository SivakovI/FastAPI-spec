import pydantic

users_data = [
    {"id": 1, "name": "Иван", "email": "ivan@example.com"},
    {"id": 2, "name": "Петр", "email": "petr@example.com"}
]


class UserModel(pydantic.BaseModel):
    id: int
    name: str
    email: pydantic.EmailStr


users = [UserModel(**user_data) for user_data in users_data]

[print(user) for user in users]

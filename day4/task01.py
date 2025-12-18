import pydantic

user_data = {"id": 1, "name": "Иван", "email": "ivan@example.com"}


class UserModel(pydantic.BaseModel):
    id: int
    name: str
    email: pydantic.EmailStr


user = UserModel(**user_data)
print("User JSON:")
print(user.model_dump_json())
print("User Model:")
print(user)

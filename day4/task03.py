import pydantic

user_data = {
    "id": 1,
    "name": "Иван",
    "email": "ivan@example.com",
    "address": {"street": "Тверская", "city": "Москва", "zip_code": "123456"},
}


class AddressModel(pydantic.BaseModel):
    street: str
    city: str
    zip_code: str


class UserModel(pydantic.BaseModel):
    id: int
    name: str
    address: AddressModel
    email: pydantic.EmailStr


user = UserModel(**user_data)
print("User JSON:")
print(user.model_dump_json())
print("User Model:")
print(user)

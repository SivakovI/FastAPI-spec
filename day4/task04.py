import pydantic

order_data = {
    "items": [{"name": "Яблоко", "price": 1.5}, {"name": "Банан", "price": 2.0}]
}


class ItemModel(pydantic.BaseModel):
    name: str
    price: float


class OrderModel(pydantic.BaseModel):
    items: list[ItemModel]


order = OrderModel(**order_data)
print("Order JSON:")
print(order.model_dump_json())
print("Order Model:")
print(order)

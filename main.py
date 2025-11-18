from datetime import datetime
from pymongo import MongoClient
from bson import ObjectId


def get_db():
    """
    Подключаемся к локальному MongoDB (в Docker) и возвращаем базу shop_db.
    """
    client = MongoClient("mongodb://localhost:27017")
    db = client["shop_db"]
    return db


def init_users_collection(db):
    users = db["users"]

    users_data = [
        {
            "_id": ObjectId(),
            "username": "Alexander",
            "email": "alex@mail.ru",
            "registration_date": datetime(2023, 10, 15, 12, 34, 56),
            "address": {
                "city": "Москва",
                "street": "Краснопрудная ул.",
                "house_number": "16",
                "apartment": "22",
            },
            "orders_count": 3,
        },
        {
            "_id": ObjectId(),
            "username": "Maria",
            "email": "maria@example.com",
            "registration_date": datetime(2023, 11, 1, 9, 0, 0),
            "address": {
                "city": "Санкт-Петербург",
                "street": "Невский проспект",
                "house_number": "10",
                "apartment": "5",
            },
            "orders_count": 1,
        },
        {
            "_id": ObjectId(),
            "username": "Ivan",
            "email": "ivan@example.com",
            "registration_date": datetime(2024, 1, 20, 18, 30, 0),
            "address": {
                "city": "Москва",
                "street": "Тверская ул.",
                "house_number": "7",
                "apartment": "12",
            },
            "orders_count": 5,
        },
        {
            "_id": ObjectId(),
            "username": "Olga",
            "email": "olga@example.com",
            "registration_date": datetime(2024, 2, 5, 14, 15, 0),
            "address": {
                "city": "Казань",
                "street": "Баумана ул.",
                "house_number": "3",
                "apartment": "8",
            },
            "orders_count": 0,
        },
        {
            "_id": ObjectId(),
            "username": "Dmitry",
            "email": "dmitry@example.com",
            "registration_date": datetime(2024, 3, 10, 11, 45, 0),
            "address": {
                "city": "Новосибирск",
                "street": "Ленина ул.",
                "house_number": "25",
                "apartment": "47",
            },
            "orders_count": 4,
        },
    ]

    # на всякий случай очистим коллекцию перед вставкой,
    # чтобы при повторном запуске не дублировать данные
    users.delete_many({})
    result = users.insert_many(users_data)
    print(f"Inserted {len(result.inserted_ids)} users")


def init_products_collection(db):
    products = db["products"]

    products_data = [
        {
            "_id": ObjectId(),
            "name": "iPhone XR",
            "price": 50000,
            "category": "телефоны",
            "stock_quantity": 10,
            "rating": 4.5,
        },
        {
            "_id": ObjectId(),
            "name": "Samsung Galaxy S21",
            "price": 60000,
            "category": "телефоны",
            "stock_quantity": 15,
            "rating": 4.7,
        },
        {
            "_id": ObjectId(),
            "name": "MacBook Air M1",
            "price": 90000,
            "category": "ноутбуки",
            "stock_quantity": 5,
            "rating": 4.9,
        },
        {
            "_id": ObjectId(),
            "name": "Lenovo ThinkPad X1",
            "price": 85000,
            "category": "ноутбуки",
            "stock_quantity": 7,
            "rating": 4.6,
        },
        {
            "_id": ObjectId(),
            "name": "iPad 10.2",
            "price": 40000,
            "category": "планшеты",
            "stock_quantity": 12,
            "rating": 4.3,
        },
        {
            "_id": ObjectId(),
            "name": "Samsung Galaxy Tab S7",
            "price": 45000,
            "category": "планшеты",
            "stock_quantity": 9,
            "rating": 4.4,
        },
        {
            "_id": ObjectId(),
            "name": "Sony WH-1000XM5",
            "price": 30000,
            "category": "наушники",
            "stock_quantity": 20,
            "rating": 4.8,
        },
        {
            "_id": ObjectId(),
            "name": "Logitech MX Master 3",
            "price": 9000,
            "category": "аксессуары",
            "stock_quantity": 25,
            "rating": 4.7,
        },
        {
            "_id": ObjectId(),
            "name": "Dell XPS 13",
            "price": 95000,
            "category": "ноутбуки",
            "stock_quantity": 4,
            "rating": 4.5,
        },
        {
            "_id": ObjectId(),
            "name": "Google Pixel 7",
            "price": 55000,
            "category": "телефоны",
            "stock_quantity": 8,
            "rating": 4.6,
        },
    ]

    products.delete_many({})
    result = products.insert_many(products_data)
    print(f"Inserted {len(result.inserted_ids)} products")


def main():
    db = get_db()
    init_users_collection(db)
    init_products_collection(db)

    print("Users in DB:")
    for user in db["users"].find():
        print(user)

    print("\nProducts in DB:")
    for product in db["products"].find():
        print(product)


if __name__ == "__main__":
    main()

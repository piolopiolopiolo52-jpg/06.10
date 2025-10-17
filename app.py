from pymongo import MongoClient
from datetime import datetime, timedelta
import random
import string

# --- Подключение к локальной базе данных MongoDB ---
client = MongoClient("mongodb://localhost:27017/")  # стандартный адрес
db = client["test_database"]  # можно назвать по-своему
collection = db["users"]

# --- Генерация случайного имени ---
def random_name():
    first_names = ["Иван", "Мария", "Алексей", "Анна", "Петр", "Дарья", "Николай", "София", "Кирилл", "Ольга"]
    last_names = ["Петров", "Иванов", "Сидоров", "Кузнецов", "Морозов", "Смирнов", "Орлов", "Ковалев", "Егоров", "Федоров"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

# --- Генерация случайного email ---
def random_email(name):
    domains = ["gmail.com", "yahoo.com", "mail.ru", "outlook.com", "example.com"]
    username = "".join(c.lower() for c in name if c.isalpha())
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=3))
    return f"{username}{suffix}@{random.choice(domains)}"

# --- Генерация случайной даты регистрации за последние 365 дней ---
def random_date():
    days_ago = random.randint(0, 365)
    return datetime.now() - timedelta(days=days_ago)

# --- Создание 100 случайных пользователей ---
users = []
for _ in range(100):
    name = random_name()
    user = {
        "name": name,
        "age": random.randint(18, 60),
        "email": random_email(name),
        "registered_at": random_date()
    }
    users.append(user)

# --- Вставка всех пользователей в MongoDB ---
result = collection.insert_many(users)
print(f"✅ Добавлено {len(result.inserted_ids)} пользователей в коллекцию 'users'")

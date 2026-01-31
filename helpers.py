from faker import Faker
import allure

fake_en = Faker()
fake_ru = Faker(locale='ru_RU')


def generate_random_string(length: int) -> str:
    """Генерирует случайную строку из букв нижнего регистра"""
    import string
    import random
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def create_courier_payload() -> dict:
    """
    Создает валидные данные для регистрации курьера
    
    Returns:
        dict: {'login': str, 'password': str, 'firstName': str}
    """
    return {
        'login': fake_en.user_name() + str(fake_en.random_int(100, 999)),
        'password': fake_en.password(length=10),
        'firstName': fake_ru.first_name()
    }


def create_order_payload(color: list = None) -> dict:
    """
    Создает валидные данные для создания заказа
    
    Args:
        color: список цветов ['BLACK', 'GREY'] или []
    
    Returns:
        dict: полный payload для создания заказа
    """
    if color is None:
        color = []
    
    return {
        "firstName": fake_ru.first_name(),
        "lastName": fake_ru.last_name(),
        "address": fake_ru.address(),
        "metroStation": fake_en.random_int(1, 237),
        "phone": f"+7 {fake_en.random_int(900, 999)} {fake_en.random_int(100, 999)} {fake_en.random_int(10, 99)} {fake_en.random_int(10, 99)}",
        "rentTime": fake_en.random_int(1, 7),
        "deliveryDate": fake_en.date_between(start_date='+1d', end_date='+30d').strftime('%Y-%m-%d'),
        "comment": fake_ru.sentence(),
        "color": color
    }


def generate_non_existent_courier_data() -> dict:
    """
    Генерирует данные для несуществующего курьера (для негативных тестов)
    """
    return {
        'login': fake_en.user_name() + str(fake_en.random_int(10000, 99999)),
        'password': fake_en.password(length=10)
    }


def generate_wrong_password() -> str:
    """
    Генерирует неправильный пароль для негативных тестов авторизации
    """
    return fake_en.password(length=15) + '_wrong'
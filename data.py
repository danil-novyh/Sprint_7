class ErrorMessages:
    """Ожидаемые сообщения об ошибках из API"""
    
    # Courier errors
    LOGIN_IN_USE = "Этот логин уже используется"
    COURIER_CREATION_MISSING_DATA = "Недостаточно данных для создания учетной записи"
    COURIER_LOGIN_MISSING_DATA = "Недостаточно данных для входа"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
    COURIER_NOT_FOUND = "Курьера с таким id нет"
    
    # Order errors
    ORDER_NOT_FOUND = "Заказ не найден"
    TRACK_MISSING = "Недостаточно данных для поиска"


class ResponseKeys:
    """Ключи, которые должны присутствовать в ответах"""
    OK = "ok"
    ID = "id"
    TRACK = "track"
    ORDERS = "orders"
    ORDER = "order"

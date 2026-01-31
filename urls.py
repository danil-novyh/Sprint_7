class Urls:
    """Централизованное хранение URL эндпоинтов"""
    BASE_URL = 'https://qa-scooter.praktikum-services.ru'
    
    # Courier endpoints
    CREATE_COURIER = f'{BASE_URL}/api/v1/courier'
    LOGIN_COURIER = f'{BASE_URL}/api/v1/courier/login'
    DELETE_COURIER = f'{BASE_URL}/api/v1/courier'  # /{id}
    
    # Order endpoints
    CREATE_ORDER = f'{BASE_URL}/api/v1/orders'
    GET_ORDERS_LIST = f'{BASE_URL}/api/v1/orders'
    GET_ORDER_BY_TRACK = f'{BASE_URL}/api/v1/orders/track'  # ?t={track}
    ACCEPT_ORDER = f'{BASE_URL}/api/v1/orders/accept'  # /{id}?courierId={courierId}
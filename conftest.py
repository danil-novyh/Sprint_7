import pytest
import requests
import allure
from urls import Urls
from helpers import create_courier_payload


@pytest.fixture(scope='function')
def created_courier():
    """
    Фикстура: создает курьера ДО теста, удаляет ПОСЛЕ теста
    
    Использование: для тестов логина, проверки дублей
    
    Returns:
        dict: {'login': str, 'password': str, 'firstName': str, 'id': int}
    """
    payload = create_courier_payload()
    
    with allure.step('Setup: Создание курьера для теста'):
        create_response = requests.post(Urls.CREATE_COURIER, data=payload)
        assert create_response.status_code == 201, f"Не удалось создать курьера: {create_response.text}"
    
    with allure.step('Setup: Получение ID курьера'):
        login_response = requests.post(Urls.LOGIN_COURIER, data={
            'login': payload['login'],
            'password': payload['password']
        })
        courier_id = login_response.json()['id']
        payload['id'] = courier_id
    
    yield payload
    
    with allure.step(f'Teardown: Удаление курьера с ID {courier_id}'):
        requests.delete(f"{Urls.DELETE_COURIER}/{courier_id}")


@pytest.fixture(scope='function')
def courier_payload():
    """
    Фикстура: только генерирует данные курьера (НЕ создает)
    Удаляет курьера после теста, ЕСЛИ тест его создал
    
    Использование: для тестов создания курьера
    
    Returns:
        dict: {'login': str, 'password': str, 'firstName': str}
    """
    payload = create_courier_payload()
    
    yield payload
    
    # Попытка удаления (если курьер был создан)
    with allure.step('Teardown: Попытка удалить курьера (если был создан)'):
        try:
            login_response = requests.post(Urls.LOGIN_COURIER, data={
                'login': payload['login'],
                'password': payload['password']
            })
            if login_response.status_code == 200:
                courier_id = login_response.json()['id']
                requests.delete(f"{Urls.DELETE_COURIER}/{courier_id}")
        except:
            pass  # Курьер не был создан


@pytest.fixture(scope='function')
def created_order():
    """
    Фикстура: создает заказ ДО теста
    
    Использование: для тестов получения заказа по track
    
    Returns:
        dict: {'track': int, 'order_id': int}
    """
    from helpers import create_order_payload
    import json
    
    order_payload = create_order_payload(color=['BLACK'])
    
    with allure.step('Setup: Создание заказа'):
        response = requests.post(
            Urls.CREATE_ORDER,
            data=json.dumps(order_payload),
            headers={'Content-Type': 'application/json'}
        )
        track_number = response.json()['track']
    
    with allure.step('Setup: Получение ID заказа'):
        get_response = requests.get(f"{Urls.GET_ORDER_BY_TRACK}?t={track_number}")
        order_id = get_response.json()['order']['id']
    
    yield {
        'track': track_number,
        'order_id': order_id
    }


@pytest.fixture(scope='function')
def courier_and_order(created_courier, created_order):
    """
    Комплексная фикстура: создает курьера И заказ
    
    Использование: для тестов принятия заказа
    
    Returns:
        dict: {
            'courier_id': int,
            'courier_login': str,
            'order_id': int,
            'track': int
        }
    """
    return {
        'courier_id': created_courier['id'],
        'courier_login': created_courier['login'],
        'order_id': created_order['order_id'],
        'track': created_order['track']
    }


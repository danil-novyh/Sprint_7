import requests
import allure
from urls import Urls
from data import ResponseKeys


@allure.epic('API Яндекс Самокат')
@allure.feature('Управление заказами')
@allure.suite('Получение списка заказов')
class TestGetOrdersList:

    @allure.title('Успешное получение списка заказов')
    @allure.description(
        'Проверяется возможность получить список всех заказов через GET /api/v1/orders'
    )
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_orders_list_success(self):
        """
        GIVEN: API доступен
        WHEN: отправляем GET запрос на /api/v1/orders
        THEN:
            - код ответа 200
            - тело ответа содержит ключ "orders" со списком
            - список содержит хотя бы один заказ
            - каждый заказ имеет поле "id"
        """
        with allure.step('Отправка GET запроса на получение списка заказов'):
            response = requests.get(Urls.GET_ORDERS_LIST)
        
        with allure.step('Проверка кода ответа'):
            assert response.status_code == 200, \
                f"Ожидался код 200, получен {response.status_code}"
        
        with allure.step('Проверка структуры ответа'):
            response_json = response.json()
            
            assert ResponseKeys.ORDERS in response_json, \
                f"В ответе отсутствует ключ 'orders': {response.text}"
            
            assert isinstance(response_json[ResponseKeys.ORDERS], list), \
                f"'orders' должен быть списком, получен {type(response_json[ResponseKeys.ORDERS])}"
        
        with allure.step('Проверка наличия заказов в списке'):
            orders = response_json[ResponseKeys.ORDERS]
            assert len(orders) > 0, "Список заказов пуст"
        
        with allure.step('Проверка структуры первого заказа'):
            first_order = orders[0]
            assert ResponseKeys.ID in first_order, \
                f"Заказ не содержит поле 'id': {first_order}"

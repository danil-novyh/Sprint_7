import pytest
import requests
import json
import allure
from urls import Urls
from data import ResponseKeys
from helpers import create_order_payload


@allure.epic('API Яндекс Самокат')
@allure.feature('Управление заказами')
@allure.suite('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с цветом: {color}')
    @allure.description(
        'Проверяется возможность создания заказа с различными вариантами цвета:\n'
        '- один цвет (BLACK или GREY)\n'
        '- оба цвета\n'
        '- без указания цвета'
    )
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize('color', [
        pytest.param(['BLACK'], id='black_color'),
        pytest.param(['GREY'], id='grey_color'),
        pytest.param(['BLACK', 'GREY'], id='both_colors'),
        pytest.param([], id='no_color')
    ])
    def test_create_order_with_different_colors(self, color):
        """
        GIVEN: валидные данные заказа с разными вариантами цвета
        WHEN: отправляем POST на /api/v1/orders
        THEN:
            - код ответа 201
            - тело ответа содержит "track" (номер заказа)
        """
        payload = create_order_payload(color=color)
        
        with allure.step(f'Создание заказа с цветом: {color if color else "без цвета"}'):
            response = requests.post(
                Urls.CREATE_ORDER,
                data=json.dumps(payload),
                headers={'Content-Type': 'application/json'}
            )
        
        with allure.step('Проверка кода ответа'):
            assert response.status_code == 201, \
                f"Ожидался код 201, получен {response.status_code}. Ответ: {response.text}"
        
        with allure.step('Проверка наличия track-номера в ответе'):
            response_json = response.json()
            assert ResponseKeys.TRACK in response_json, \
                f"В ответе отсутствует поле 'track': {response.text}"
            assert isinstance(response_json[ResponseKeys.TRACK], int), \
                f"Track должен быть числом, получен {type(response_json[ResponseKeys.TRACK])}"

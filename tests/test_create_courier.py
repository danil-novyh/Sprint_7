import pytest
import requests
import allure
from urls import Urls
from data import ErrorMessages, ResponseKeys


@allure.epic('API Яндекс Самокат')
@allure.feature('Управление курьерами')
@allure.suite('Создание курьера')
class TestCreateCourier:

    @allure.title('Успешное создание курьера с валидными данными')
    @allure.description(
        'Проверяется возможность создания курьера при передаче всех обязательных полей: '
        'login, password, firstName'
    )
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_courier_success(self, courier_payload):
        """
        GIVEN: валидные данные курьера (login, password, firstName)
        WHEN: отправляем POST запрос на /api/v1/courier
        THEN: 
            - код ответа 201
            - тело ответа содержит {"ok": true}
        """
        with allure.step('Отправка POST запроса на создание курьера'):
            response = requests.post(Urls.CREATE_COURIER, data=courier_payload)
        
        with allure.step('Проверка кода ответа'):
            assert response.status_code == 201, \
                f"Ожидался код 201, получен {response.status_code}. Ответ: {response.text}"
        
        with allure.step('Проверка тела ответа'):
            assert response.json() == {ResponseKeys.OK: True}, \
                f"Ожидался {{'ok': True}}, получен {response.json()}"

    @allure.title('Невозможность создания двух курьеров с одинаковым логином')
    @allure.description(
        'Проверяется, что система не позволяет создать второго курьера '
        'с логином, который уже существует в базе'
    )
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_duplicate_courier_error(self, created_courier):
        """
        GIVEN: курьер уже создан (фикстура created_courier)
        WHEN: пытаемся создать второго курьера с тем же логином
        THEN:
            - код ответа 409
            - сообщение "Этот логин уже используется"
        """
        duplicate_payload = {
            'login': created_courier['login'],  # Используем существующий логин
            'password': 'different_password',
            'firstName': 'DifferentName'
        }
        
        with allure.step('Попытка создать курьера с существующим логином'):
            response = requests.post(Urls.CREATE_COURIER, data=duplicate_payload)
        
        with allure.step('Проверка кода ошибки 409 (Conflict)'):
            assert response.status_code == 409, \
                f"Ожидался код 409, получен {response.status_code}"
        
        with allure.step('Проверка сообщения об ошибке'):
            assert ErrorMessages.LOGIN_IN_USE in response.json()['message'], \
                f"Ожидалось сообщение '{ErrorMessages.LOGIN_IN_USE}', получено: {response.text}"

    @allure.title('Ошибка при создании курьера без обязательного поля: {missing_field}')
    @allure.description(
        'Проверяется, что API возвращает ошибку, если не передано '
        'одно из обязательных полей: login, password или firstName'
    )
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize('missing_field', ['login', 'password', 'firstName'])
    def test_create_courier_missing_required_field_error(self, courier_payload, missing_field):
        """
        GIVEN: данные курьера без одного из обязательных полей
        WHEN: отправляем POST запрос на /api/v1/courier
        THEN:
            - код ответа 400
            - сообщение "Недостаточно данных для создания учетной записи"
        """
        payload = courier_payload.copy()
        payload.pop(missing_field)
        
        with allure.step(f'Отправка запроса без поля "{missing_field}"'):
            response = requests.post(Urls.CREATE_COURIER, data=payload)
        
        with allure.step('Проверка кода ошибки 400 (Bad Request)'):
            assert response.status_code == 400, \
                f"Ожидался код 400, получен {response.status_code}"
        
        with allure.step('Проверка сообщения об ошибке'):
            assert response.json()['message'] == ErrorMessages.COURIER_CREATION_MISSING_DATA, \
                f"Неверное сообщение об ошибке: {response.text}"

    @allure.title('Ошибка при создании курьера с пустым значением поля: {empty_field}')
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.parametrize('empty_field', ['login', 'password'])
    def test_create_courier_empty_required_field_error(self, courier_payload, empty_field):
        """
        GIVEN: данные курьера с пустым значением обязательного поля
        WHEN: отправляем POST запрос
        THEN: код ответа 400
        """
        payload = courier_payload.copy()
        payload[empty_field] = ''
        
        with allure.step(f'Отправка запроса с пустым полем "{empty_field}"'):
            response = requests.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 400, \
            f"Ожидался код 400 для пустого поля {empty_field}, получен {response.status_code}"

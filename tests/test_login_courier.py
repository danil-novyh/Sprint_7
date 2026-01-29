import pytest
import requests
import allure
from urls import Urls
from data import ErrorMessages, ResponseKeys


@allure.epic('API Яндекс Самокат')
@allure.feature('Управление курьерами')
@allure.suite('Авторизация курьера')
class TestLoginCourier:

    @allure.title('Успешная авторизация курьера с валидными данными')
    @allure.description('Проверяется успешный логин при передаче правильного логина и пароля')
    @allure.severity(allure.severity_level.BLOCKER)
    def test_login_courier_success(self, created_courier):
        """
        GIVEN: существующий курьер (login, password)
        WHEN: отправляем POST на /api/v1/courier/login
        THEN:
            - код ответа 200
            - тело ответа содержит поле "id" с числовым значением
        """
        login_payload = {
            'login': created_courier['login'],
            'password': created_courier['password']
        }
        
        with allure.step('Отправка POST запроса на авторизацию'):
            response = requests.post(Urls.LOGIN_COURIER, data=login_payload)
        
        with allure.step('Проверка кода ответа'):
            assert response.status_code == 200, \
                f"Ожидался код 200, получен {response.status_code}. Ответ: {response.text}"
        
        with allure.step('Проверка наличия ID в ответе'):
            assert ResponseKeys.ID in response.json(), \
                f"В ответе отсутствует поле 'id': {response.text}"
        
        with allure.step('Проверка типа ID (должен быть число)'):
            assert isinstance(response.json()[ResponseKeys.ID], int), \
                f"ID должен быть числом, получен {type(response.json()[ResponseKeys.ID])}"

    @allure.title('Ошибка авторизации с неправильным паролем')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_courier_wrong_password_error(self, created_courier):
        """
        GIVEN: существующий логин, но неправильный пароль
        WHEN: пытаемся авторизоваться
        THEN:
            - код ответа 404
            - сообщение "Учетная запись не найдена"
        """
        login_payload = {
            'login': created_courier['login'],
            'password': 'wrong_password_12345'  # Неправильный пароль
        }
        
        with allure.step('Попытка авторизации с неправильным паролем'):
            response = requests.post(Urls.LOGIN_COURIER, data=login_payload)
        
        with allure.step('Проверка кода ошибки 404'):
            assert response.status_code == 404
        
        with allure.step('Проверка сообщения об ошибке'):
            assert response.json()['message'] == ErrorMessages.ACCOUNT_NOT_FOUND

    @allure.title('Ошибка авторизации несуществующего пользователя')
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_non_existent_courier_error(self):
        """
        GIVEN: несуществующий логин
        WHEN: пытаемся авторизоваться
        THEN: код ответа 404
        """
        from helpers import create_courier_payload
        fake_payload = create_courier_payload()
        
        with allure.step('Попытка авторизации с несуществующим логином'):
            response = requests.post(Urls.LOGIN_COURIER, data={
                'login': fake_payload['login'],
                'password': fake_payload['password']
            })
        
        assert response.status_code == 404
        assert response.json()['message'] == ErrorMessages.ACCOUNT_NOT_FOUND

    @allure.title('Ошибка авторизации без обязательного поля: {missing_field}')
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_login_courier_missing_field_error(self, created_courier, missing_field):
        """
        GIVEN: данные для логина без одного из обязательных полей
        WHEN: отправляем запрос на авторизацию
        THEN:
            - код ответа 400
            - сообщение "Недостаточно данных для входа"
        """
        login_payload = {
            'login': created_courier['login'],
            'password': created_courier['password']
        }
        login_payload.pop(missing_field)
        
        with allure.step(f'Попытка авторизации без поля "{missing_field}"'):
            response = requests.post(Urls.LOGIN_COURIER, data=login_payload)
        
        with allure.step('Проверка кода ошибки 400'):
            assert response.status_code == 400
        
        with allure.step('Проверка сообщения об ошибке'):
            assert response.json()['message'] == ErrorMessages.COURIER_LOGIN_MISSING_DATA


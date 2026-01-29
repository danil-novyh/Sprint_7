Спринт 7

Тестирование API учебного сервиса Яндекс Самокат

1. Написать тесты на ручку "Создать курьера" test_create_courier
2. Написать тесты на ручку "Логин курьера" test_courier_authorization
3. Написать тесты на ручку "Создание заказа" с разными цветами самоката test_create_order
4. Написать тесты на ручку, которая получает "Список заказов" test_order_list

Инструкция по запуску:

Установите зависимости: pip install -r requirements.txt Запустить тест: python -m pytest адрес теста Запустить все тесты и записать отчет: pytest --alluredir=./allure-results Посмотреть отчет по прогону: allure serve ./allure-results
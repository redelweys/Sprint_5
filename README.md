# Sprint_5

UI-автотесты для учебного сервиса «Доска».

## Запуск

```bash
pip install -r requirements.txt
pytest
```

Тесты запускаются в Google Chrome.

## Структура

- `locators.py` — все локаторы элементов.
- `conftest.py` — фикстура Selenium WebDriver.
- `tests/test_registration.py` — «Регистрация пользователя».
- `tests/test_login.py` — «Login пользователя».
- `tests/test_logout.py` — «Logout пользователя».
- `tests/test_create_ad.py` — «Создание объявления».

Каждый тест получает отдельный экземпляр WebDriver. Драйвер закрывается в фикстуре после каждого теста.

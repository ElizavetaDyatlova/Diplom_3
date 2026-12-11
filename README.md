# UI-тесты для Stellar Burgers

Проект содержит UI-автотесты для веб-приложения Stellar Burgers.

- Python
- Selenium WebDriver
- Pytest
- Allure (для генерации отчётов)
- Паттерн Page Object

## Структура проекта
- `tests/` — тесты (конструктор, логин, лента заказов)
- `pages/` — Page Object классы (описание страниц и методов работы с ними)
- `locators/` — локаторы элементов страниц
- `conftest.py` — фикстуры (настройка драйверов Chrome и Firefox)
- `helpers.py` — вспомогательные функции (создание пользователя через API)
- `allure-results/` — результаты прогона для генерации отчёта

## Запуск тестов
Тесты запускаются в двух браузерах: **Chrome** и **Firefox**.

```powershell
pytest --alluredir=allure-results
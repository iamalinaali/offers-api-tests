## Задание 1
Список багов, обнаруженных на скриншоте:
[TASK-1.md](TASK-1.md)
## Задание 2 вариант 1
Для тестирования API из варианта 1 задания 2 [tech-internship](https://github.com/avito-tech/tech-internship/blob/main/Tech%20Internships/QA/QA-trainee-assignment-autumn-2025/QA-trainee-assignment-autumn-2025.md#%D0%B7%D0%B0%D0%B4%D0%B0%D0%BD%D0%B8%D0%B5-21) составлены:

- [Тест-кейсы](TESTCASES.md)
- Автотесты:
  - [test_items_create](tests/test_items_create.py)
  - [test_items_get](tests/test_items_get.py) 
  - [test_seller_items](tests/test_seller_items.py)
  - [test_statistics](tests/test_statistics.py)
- E2E тест:
  - [test_items_create_e2e](tests/test_items_create_e2e.py) Проверяем, что item реально создаётся и доступен через API — проверка в обычном тесте потребовала бы дополнительных шагов и нарушила бы его атомарность.
- [Баг-репорты](BUGS.md)

_Некоторые тесты выключены, поскольку ими обнаружены баги в системе, и из-за этого они не проходят._

### Как запустить все тесты
1. Требования
- Python версий 3.11, 3.12 или 3.13
- [Poetry](https://python-poetry.org/docs/#installing-with-pipx) для управления зависимостями

2. Создание виртуального окружения

**Рекомендуется создать отдельное виртуальное окружение, чтобы избежать конфликтов библиотек:**

⚠️ Если вы уже создали виртуальное окружение через PyCharm, этот шаг можно пропустить и перейти к 3. Установка зависимостей.

```shell
python3 -m venv .venv
```
Активировать виртуальное окружение:
Linux / macOS:
```shell
source .venv/bin/activate
```
3. Установка зависимостей
```shell
poetry install --no-root
```
4. Запустить тесты
```shell
poetry run pytest
```

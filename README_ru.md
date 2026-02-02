# Полезные инструменты
[English](README.md) | [Русский](README_ru.md)

Коллекция Python-скриптов для различных задач автоматизации.

---

## Структура проекта

```text
useful_tools/
│
├── data_generators/          # Генерация тестовых данных (Имя, Телефон, Email)
│   ├── generate_users_csv.py # Генерация CSV с пользователями
│   ├── generate_users_json.py# Генерация JSON с пользователями
│   └── generate_users_xml.py # Генерация XML с пользователями
│
├── file_generators/          # Генерация файлов заданного размера и формата
│   ├── generate_file_by_size.py # Генерация файла нужного размера (в MB)
│   └── generate_various_formats.py # Генерация в форматах TXT, HTML, JSON
│
├── network_tools/            # Сетевые утилиты
│   ├── ping_tool.py          # Проверка пинга хоста
│   ├── response_time_tracker.py # Измерение времени отклика
│   ├── http_request_tester.py   # Отправка HTTP-запросов
│   └── allure_report.py      # Обработчик Allure-отчетов
│
├── web_utils/                # Инструменты для веб-тестирования
│   └── broken_links_checker.py # Проверка битых ссылок
│
├── security_tools/           # Инструменты безопасности
│   └── xss_fuzzer.py         # Сканер XSS уязвимостей
│
├── db_tools/                 # Инструменты базы данных
│   └── db_connector_check.py # Проверка SQLite подключения
│
├── performance_tools/        # Инструменты производительности
│   └── resource_monitor.py   # Мониторинг CPU и памяти
│
├── ngrok/                    # Приложение Ngrok и Flask
│   ├── app.py                # Сервер сбора данных
│   └── index.html            # Клиентская страница
│
├── utils/                    # Вспомогательные утилиты
│   ├── random_delay.py       # Случайная задержка
│   ├── log_generator.py      # Генерация фейковых логов
│   └── compare_files.py      # Сравнение файлов построчно
│
├── validator json/           # Инструменты для JSON
│   ├── fix_json.py           # Исправление и слияние JSON
│   └── translation_json.py   # JSON translation
│
└── README_ru.md              # Документация проекта (RU)
```

---

## Примеры использования

### 1. Генерация данных
```bash
# Генерирует CSV-файл с 50 пользователями
python data_generators/generate_users_csv.py 50 data/users.csv
```

### 2. Сетевое тестирование
```bash
# HTTP POST-запрос с JSON
python network_tools/http_request_tester.py post https://httpbin.org/post '{"key": "value"}' '{"Content-Type": "application/json"}'

# Измерение времени отклика
python network_tools/response_time_tracker.py https://example.com
```

### 3. Веб-утилиты
```bash
# Проверка сайта на битые ссылки
python web_utils/broken_links_checker.py https://example.com
```

### 4. Безопасность и производительность
```bash
# Сканирование на XSS
python security_tools/xss_fuzzer.py "https://example.com/search?q=test"

# Мониторинг ресурсов в течение 30 секунд
python performance_tools/resource_monitor.py 30 2
```

### 5. Разное
```bash
# Генерация 200 строк логов
python utils/log_generator.py 200

# Сравнение двух файлов
python utils/compare_files.py file1.txt file2.txt
```

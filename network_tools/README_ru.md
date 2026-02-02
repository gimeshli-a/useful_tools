# Сетевые инструменты
[English](README.md) | [Русский](README_ru.md)

Набор сетевых утилит для проверки доступности хостов, измерения времени отклика и тестирования HTTP-запросов.

## Состав инструментов

### 1. Тестер HTTP-запросов
**Файл:** `http_request_tester.py`  
Универсальный инструмент для отправки HTTP-запросов (GET, POST, PUT, DELETE и др.) с поддержкой кастомных заголовков и JSON-данных.

**Запуск:**
```bash
python network_tools/http_request_tester.py [метод] [url] [json_данные] [json_заголовки]
```
Пример:
```bash
python network_tools/http_request_tester.py post https://httpbin.org/post '{"key": "value"}' '{"Content-Type": "application/json"}'
```

### 2. Отслеживание времени отклика
**Файл:** `response_time_tracker.py`  
Измеряет время, затраченное на получение ответа от указанного URL.

**Запуск:**
```bash
python network_tools/response_time_tracker.py [url]
```
Пример:
```bash
python network_tools/response_time_tracker.py https://example.com
```

### 3. Утилита Ping
**Файл:** `ping_tool.py`  
Простая утилита для проверки доступности хоста через ICMP (ping). Работает на Windows, Linux и macOS.

**Запуск:**
```bash
python network_tools/ping_tool.py [хост]
```
Пример:
```bash
python network_tools/ping_tool.py 8.8.8.8
```

### 4. Обработчик Allure-отчетов
**Файл:** `allure_report.py`  
Обрабатывает сырые результаты Allure (JSON файлы в папке `allure-results`) и генерирует текстовый отчет `report.txt`.

**Запуск:**
```bash
python network_tools/allure_report.py
```
*(Требует наличия папки `allure-results`)*

## Зависимости
Для работы большинства инструментов требуется библиотека `requests`.
```bash
pip install requests
```

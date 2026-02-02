# Генераторы данных
[English](README.md) | [Русский](README_ru.md)

Этот каталог содержит инструменты для генерации тестовых данных пользователей в различных форматах (CSV, JSON, XML).

## Состав инструментов

### 1. Генерация CSV
**Файл:** `generate_users_csv.py`  
Генерирует список случайных пользователей (Имя, Телефон, Email) в формате CSV.

**Запуск:**
```bash
python data_generators/generate_users_csv.py [количество_записей] [путь_к_файлу]
```
Пример:
```bash
python data_generators/generate_users_csv.py 100 data/users.csv
```

### 2. Генерация JSON
**Файл:** `generate_users_json.py`  
Генерирует список случайных пользователей в формате JSON.

**Запуск:**
```bash
python data_generators/generate_users_json.py [количество_записей]
```
Пример:
```bash
python data_generators/generate_users_json.py 50
```

### 3. Генерация XML
**Файл:** `generate_users_xml.py`  
Генерирует список случайных пользователей в формате XML.

**Запуск:**
```bash
python data_generators/generate_users_xml.py [количество_записей]
```
Пример:
```bash
python data_generators/generate_users_xml.py 50
```

## Зависимости
Для работы скриптов требуется библиотека `Faker`.

Установка:
```bash
pip install Faker
```

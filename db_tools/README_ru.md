# Инструменты базы данных
[English](README.md) | [Русский](README_ru.md)

Этот каталог содержит инструменты для взаимодействия с базами данных, проверки соединений и верификации данных.

## Инструменты

### 1. DB Connector Check
**Файл:** `db_connector_check.py`  
Утилита для проверки подключения к базе данных SQLite и выполнения тестового запроса.

**Запуск:**
```bash
python db_tools/db_connector_check.py path/to/database.db "SELECT * FROM table LIMIT 5"
```

## Зависимости
Использует встроенную библиотеку `sqlite3`.

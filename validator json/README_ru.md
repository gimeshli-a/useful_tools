# Валидатор и переводчик JSON
[English](README.md) | [Русский](README_ru.md)

Инструменты для работы с JSON-файлами, включая исправление поврежденной структуры и автоматический перевод полей.

## Состав инструментов

### 1. Исправление JSON
**Файл:** `fix_json.py`  
Скрипт для восстановления поврежденных JSON-файлов и слияния переводов. Он умеет:
- Автоматически исправлять синтаксические ошибки в JSON (через `json_repair`).
- Переносить переводы специфических полей (`title`, `description`, `summary`, `tags`) из одного файла в другой.
- Форматировать итоговый файл (beautify).

**Запуск:**
Скрипт ожидает наличие файлов `Byte_Swagger_collection_ENG.json` и `Byte_Swagger_collection_RUS.json` в той же директории.
```bash
python "validator json/fix_json.py"
```

### 2. Перевод JSON
**Файл:** `translation_json.py`  
Автоматически переводит текстовые поля JSON-файла (например, коллекции Postman или Swagger) на русский язык с помощью Google Translate.

**Запуск:**
Перед запуском необходимо отредактировать пути к файлам `eng_file` и `output_file` внутри скрипта.
```bash
python "validator json/translation_json.py"
```

## Зависимости
Для работы инструментов требуются следующие библиотеки:
```bash
pip install json-repair jsbeautifier googletrans==4.0.0-rc1
```

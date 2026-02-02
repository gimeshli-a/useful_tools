# Генераторы файлов
[English](README.md) | [Русский](README_ru.md)

Каталог содержит инструменты для генерации файлов заданного размера и различных форматов для тестирования загрузки или обработки файлов.

## Состав инструментов

### 1. Генерация файла заданного размера
**Файл:** `generate_file_by_size.py`  
Создает бинарный файл указанного размера (в мегабайтах), заполненный случайными байтами.

**Запуск:**
```bash
python file_generators/generate_file_by_size.py [размер_в_МБ]
```
Пример:
```bash
python file_generators/generate_file_by_size.py 10
```
*(По умолчанию: создает `file_by_size.bin` размером 1 МБ)*

### 2. Генерация файлов различных форматов
**Файл:** `generate_various_formats.py`  
Создает простые текстовые, HTML или JSON файлы с тестовым содержимым.

**Запуск:**
```bash
python file_generators/generate_various_formats.py [формат]
```
Доступные форматы: `txt`, `html`, `json`.

Пример:
```bash
python file_generators/generate_ various_formats.py html
```
*(По умолчанию: создает `sample_file.txt`)*

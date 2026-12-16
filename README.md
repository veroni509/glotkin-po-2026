# Конвертер величин

## Назначение
Программа для преобразования единиц измерения.

## Возможности
- Перевод Цельсия в Фаренгейты.
- Перевод Фаренгейтов в Цельсий.
- Перевод километров в мили.

## Требования
Python 3.

## Структура проекта
- converter.py — основной модуль программы.
- README.md — описание проекта.
- .gitignore — исключение служебных файлов.

## Примеры использования

python -c "from converter import c_to_f; print(c_to_f(25))"

python -c "from converter import f_to_c; print(f_to_c(77))"

python -c "from converter import km_to_miles; print(km_to_miles(10))"

Автор: Максим Глоткин, студент группы ИСП346

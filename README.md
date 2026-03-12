# Password Generator

Простой генератор паролей на Python без внешних библиотек.

## Запуск

```bash
python password_generator.py <длина>
```

Где `<длина>` — целое число больше 0.

## Примеры

```bash
python password_generator.py 12
python password_generator.py 24
python password_generator.py 64
```

## Описание

Скрипт генерирует случайный пароль заданной длины, используя:

- латинские буквы в верхнем и нижнем регистре (`a-z`, `A-Z`)
- цифры (`0-9`)
- символы (набор `string.punctuation`)

Для генерации используется модуль `secrets` из стандартной библиотеки Python.

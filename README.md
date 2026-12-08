# Dependency Visualizer

## Описание
Инструмент строит граф зависимостей npm-пакета без использования npm и сторонних библиотек.

## Настройки (config.ini)
- package — имя пакета.
- repo_url — URL реестра или путь к тестовому файлу.
- test_mode — режим тестирования.
- output_file — имя SVG-файла.
- ascii_tree — вывод ASCII-дерева.
- max_depth — максимальная глубина.
- filter_substring — подстрока фильтрации.

## Запуск
`./run.sh --config config.ini`
`./run.sh --config config.ini --show-deps`
`./run.sh --config config.ini --order`

## Тесты
`pytest tests/`
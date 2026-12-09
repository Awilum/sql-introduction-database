# SQL Introduction Database

**Бесплатная открытая учебная база данных для практики SQL: реальные данные,
готовые скрипты MySQL и SQLite и примеры запросов к книге
[«SQL Введение»](https://github.com/Awilum/sql-introduction).**

Одна таблица `players` с **50 оригинальными записями** игрового сообщества:
ники, города, уровни, рейтинги, звания, гильдии, победы и поражения. Те же
данные доступны как готовый файл **SQLite**, как скрипты **MySQL** и как шесть
учебных примеров. Это тот самый набор данных, который используется в книге и
бесплатном курсе.

**Этот репозиторий — единственный источник истины для учебной базы.** Терминальная
песочница, песочница в браузере и книга используют этот набор данных, а не
поддерживают собственные копии.

## Содержание

- [Учебная экосистема](#учебная-экосистема)
- [База данных](#база-данных)
- [SQLite](#sqlite-удобно-для-офлайн-занятий)
- [MySQL](#mysql)
- [Примеры SQL](#примеры-sql)
- [Где практиковаться](#где-практиковаться)
- [Структура проекта](#структура-проекта)
- [Проверка](#проверка)
- [Документация](#документация)
- [Лицензия и авторство](#лицензия-и-авторство)

## Учебная экосистема

| Проект | Что даёт |
|---|---|
| [SQL Introduction](https://github.com/Awilum/sql-introduction) — [читать онлайн](https://sql.sergeyromanenko.com/books/sql-introduction/) | Бесплатная книга, которая учит SQL и реляционным базам с нуля |
| **SQL Introduction Database** (этот репозиторий) | Реальная база `players`, скрипты MySQL и SQLite, примеры и документация |
| [SQL Introduction Sandbox](https://github.com/Awilum/sql-introduction-sandbox) | Бесплатная офлайн-песочница SQL в терминале на Python, Textual и SQLite |
| [Сайт SQL](https://sql.sergeyromanenko.com/) | Песочница в браузере, бесплатные игры, бесплатный курс и учебные материалы |

## База данных

**База:** Players · **Таблица:** `players` · **Записей:** 50 · **Столбцов:** 14
· **Версия набора:** 1.0.0 (см. [`DATASET_VERSION`](DATASET_VERSION))

| Столбец | Тип | Примечание |
|---|---|---|
| `id` | INT | Первичный ключ, автоинкремент |
| `nickname` | VARCHAR(50) | NOT NULL |
| `email` | VARCHAR(100) | NOT NULL |
| `city` | VARCHAR(50) | NOT NULL |
| `country` | VARCHAR(50) | NOT NULL, по умолчанию `Россия` |
| `level` | INT | NOT NULL |
| `rating` | INT | NOT NULL |
| `rank_title` | VARCHAR(50) | Bronze … Master |
| `guild` | VARCHAR(50) | `NULL`, если игрок без гильдии (13 записей) |
| `wins`, `losses` | INT | NOT NULL, по умолчанию 0 |
| `win_rate` | DECIMAL(5,2) | Процент побед |
| `last_login` | DATE | может быть NULL |
| `registration_date` | DATE | NOT NULL |

Набор фиксирован: ровно 50 игроков, распределение званий — Gold 16, Silver 13,
Platinum 9, Bronze 8, Diamond 3, Master 1. Подробности в
[словаре данных](docs/data-dictionary.md) и
[описании схемы](docs/database-schema.md).

## SQLite (удобно для офлайн-занятий)

| Файл | Назначение |
|---|---|
| [`database/sqlite/sql-introduction.sqlite`](database/sqlite/sql-introduction.sqlite) | Готовая база |
| [`database/sqlite/schema.sql`](database/sqlite/schema.sql) | Создание таблицы |
| [`database/sqlite/seed.sql`](database/sqlite/seed.sql) | 50 записей |
| [`database/sqlite/full.sql`](database/sqlite/full.sql) | Схема и данные одним скриптом |

Прямая ссылка на скачивание:
`https://github.com/Awilum/sql-introduction-database/raw/master/database/sqlite/sql-introduction.sqlite`

```bash
sqlite3 database/sqlite/sql-introduction.sqlite "SELECT COUNT(*) FROM players;"
```

## MySQL

| Файл | Назначение |
|---|---|
| [`database/mysql/schema.sql`](database/mysql/schema.sql) | Исходная схема MySQL с комментариями столбцов |
| [`database/mysql/seed.sql`](database/mysql/seed.sql) | Те же 50 записей |
| [`database/mysql/full.sql`](database/mysql/full.sql) | Создаёт базу `sql_introduction`, таблицу и данные |

```bash
mysql -u root -p < database/mysql/full.sql
```

MySQL — диалект книги и курса, SQLite — диалект песочниц. Данные в обоих
вариантах совпадают; отличия описаны в
[MySQL и SQLite](docs/mysql-and-sqlite.md). Учебные запросы `SELECT`,
`ORDER BY`, `WHERE`, псевдонимы, `GROUP BY`, `HAVING` и агрегатные функции
работают одинаково; функции дат и строк могут отличаться.

## Примеры SQL

Шесть файлов в [`examples/`](examples/) повторяют главы книги и работают без
изменений в обеих СУБД:

| Файл | Тема | Глава книги |
|---|---|---|
| `01-select.sql` | SELECT, DISTINCT | 04 — Выборка данных |
| `02-sorting.sql` | ORDER BY | 05 — Сортировка |
| `03-filtering.sql` | WHERE, AND/OR, IN, NULL | 06 — Фильтрация |
| `04-aliases.sql` | Псевдонимы столбцов и таблиц | 07 — Псевдонимы |
| `05-grouping.sql` | GROUP BY, HAVING | 08 — Группировка |
| `06-aggregate-functions.sql` | COUNT, SUM, AVG, MIN, MAX | 09 — Агрегатные функции |

Каждый файл начинается с заголовка метаданных (`title`, `description`,
`chapter`, `level`, `category`), который читает терминальная песочница для
экрана Examples. Дальше — обычный SQL с пояснительными комментариями.

## Где практиковаться

| Среда | СУБД | Для чего |
|---|---|---|
| [Песочница в браузере](https://sql.sergeyromanenko.com/sandbox/) | SQLite (WebAssembly) | Попробовать запросы без установки |
| [SQL Introduction Sandbox](https://github.com/Awilum/sql-introduction-sandbox) | SQLite (локальный файл) | Офлайн-практика в терминальном приложении на Python |
| MySQL + [бесплатный курс](https://sql.sergeyromanenko.com/courses/sql-introduction/) | MySQL | Диалект книги и курса на Stepik |

Терминальная песочница содержит синхронизированный снимок этой базы. Что это
такое, как установить и как связаны файлы — в
[руководстве по SQL Introduction Sandbox](docs/using-sql-introduction-sandbox.md).

## Структура проекта

```text
.
├── database/
│   ├── mysql/         schema.sql, seed.sql, full.sql
│   └── sqlite/        schema.sql, seed.sql, full.sql, sql-introduction.sqlite
├── examples/          6 учебных .sql файлов + README
├── docs/              схема, словарь данных, диалекты, использование, песочница
├── scripts/           build_sqlite.py, validate_database.py
├── tests/             тесты базы и примеров (без кода приложения)
├── DATASET_VERSION
├── README.md · README.ru.md · LICENSE · NOTICE.md · CHANGELOG.md
```

## Проверка

Зависимости приложения не нужны. Достаточно Python 3.9+ и стандартной
библиотеки; тестам дополнительно требуется pytest.

```bash
python scripts/build_sqlite.py       # пересобрать файл базы из SQL
python scripts/validate_database.py  # 43 проверки, код возврата 1 при ошибке

python -m pip install pytest
python -m pytest                     # тесты базы и примеров
```

Проверяются схема, все 50 ников, уникальность id, значение по умолчанию
`Россия`, сохранённые NULL, корректность дат, арифметика `win_rate`,
эквивалентность MySQL и SQLite, выполнение всех примеров и известные
результаты из книги:

```text
COUNT(*) = 50
MAX(wins) = 620
MIN(level) = 5
AVG(rating) WHERE rank_title = 'Gold' = 2161.8750
SUM(wins) WHERE guild = 'Фениксы Конфлюкса' = 782
```

## Документация

- [Схема базы данных](docs/database-schema.md)
- [Словарь данных](docs/data-dictionary.md)
- [MySQL и SQLite](docs/mysql-and-sqlite.md)
- [Как использовать базу](docs/using-the-database.md)
- [SQL Introduction Sandbox](docs/using-sql-introduction-sandbox.md)
- [English README](README.md)

## Лицензия и авторство

**Набор данных, схема и примеры SQL:** MIT — свободно используйте для
обучения, курсов и собственной практики.
**Скрипты и инструменты:** MIT — см. [LICENSE](LICENSE).
**Текстовая документация:** © Сергей Романенко, CC BY-NC 4.0, как и книга
«SQL Введение», из которой она происходит.
Точные границы — в [NOTICE.md](NOTICE.md).

Книга «SQL Введение» © Сергей Романенко, лицензия CC BY-NC 4.0; в этом
репозитории используются учебный набор данных и сопровождающие его запросы.

Автор: **Сергей Романенко** — [сайт](https://sergeyromanenko.com/) ·
[GitHub](https://github.com/Awilum) · [Telegram](https://awilum.t.me)

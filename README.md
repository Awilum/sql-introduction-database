# SQL Introduction Database

**A free, open SQL practice database for learning SQL, experimenting with real
data and following the [SQL Introduction](https://github.com/Awilum/sql-introduction)
book.**

One table, `players`, with **50 original records** of an online gaming
community: nicknames, cities, levels, ratings, ranks, guilds, wins and losses.
The same data ships as a ready-to-use **SQLite** file, as **MySQL** scripts and
as six educational examples. It is the exact dataset used throughout the book
and the free SQL course.

**This repository is the single source of truth for the educational database.**
The companion terminal application, the browser sandbox and the book all consume
this dataset rather than maintaining their own copy.

## Contents

- [Explore the SQL learning ecosystem](#explore-the-sql-learning-ecosystem)
- [Database](#database)
- [SQLite](#sqlite-recommended-for-learning-offline)
- [MySQL](#mysql)
- [SQL examples](#sql-examples)
- [Practise with this database](#practise-with-this-database)
- [Project structure](#project-structure)
- [Validation](#validation)
- [Documentation](#documentation)
- [License and attribution](#license-and-attribution)

## Explore the SQL learning ecosystem

| Project | What it gives you |
|---|---|
| [SQL Introduction](https://github.com/Awilum/sql-introduction) — [read online](https://sql.sergeyromanenko.com/books/sql-introduction/) | A free book that teaches SQL and relational databases from scratch |
| **SQL Introduction Database** (this repository) | The real `players` dataset, MySQL and SQLite scripts, examples and documentation |
| [SQL Introduction Sandbox](https://github.com/Awilum/sql-introduction-sandbox) | A free offline terminal SQL playground built with Python, Textual and SQLite |
| [SQL Website](https://sql.sergeyromanenko.com/) | Online SQL sandbox, free games, a free course and all educational materials |

```text
              SQL Introduction (book)
                        |
              SQL Introduction Database
                 /                 \
   Browser sandbox               Terminal sandbox
                 \                 /
                  SQL Website + free course
```

## Database

**Database:** Players · **Table:** `players` · **Records:** 50 · **Columns:** 14
· **Dataset version:** 1.0.0 (see [`DATASET_VERSION`](DATASET_VERSION))

| Column | Type | Notes |
|---|---|---|
| `id` | INT | Primary key, auto-increment |
| `nickname` | VARCHAR(50) | NOT NULL |
| `email` | VARCHAR(100) | NOT NULL |
| `city` | VARCHAR(50) | NOT NULL |
| `country` | VARCHAR(50) | NOT NULL, default `Россия` |
| `level` | INT | NOT NULL |
| `rating` | INT | NOT NULL |
| `rank_title` | VARCHAR(50) | Bronze … Master |
| `guild` | VARCHAR(50) | NULL when the player has no guild (13 records) |
| `wins`, `losses` | INT | NOT NULL, default 0 |
| `win_rate` | DECIMAL(5,2) | Win percentage |
| `last_login` | DATE | nullable |
| `registration_date` | DATE | NOT NULL |

The dataset is fixed: 50 players, ranks distributed as Gold 16, Silver 13,
Platinum 9, Bronze 8, Diamond 3, Master 1. Full details are in the
[data dictionary](docs/data-dictionary.md) and the
[database schema](docs/database-schema.md).

## SQLite (recommended for learning offline)

| File | Description |
|---|---|
| [`database/sqlite/sql-introduction.sqlite`](database/sqlite/sql-introduction.sqlite) | Ready-to-use database file |
| [`database/sqlite/schema.sql`](database/sqlite/schema.sql) | Table definition |
| [`database/sqlite/seed.sql`](database/sqlite/seed.sql) | 50 records |
| [`database/sqlite/full.sql`](database/sqlite/full.sql) | Schema and data in one script |

Download the binary directly:
`https://github.com/Awilum/sql-introduction-database/raw/master/database/sqlite/sql-introduction.sqlite`

```bash
sqlite3 database/sqlite/sql-introduction.sqlite "SELECT COUNT(*) FROM players;"
```

## MySQL

| File | Description |
|---|---|
| [`database/mysql/schema.sql`](database/mysql/schema.sql) | Original MySQL schema with column comments |
| [`database/mysql/seed.sql`](database/mysql/seed.sql) | The same 50 records |
| [`database/mysql/full.sql`](database/mysql/full.sql) | Creates `sql_introduction`, the table and the data |

```bash
mysql -u root -p < database/mysql/full.sql
```

MySQL is the dialect of the book and the course; SQLite is the dialect of the
sandboxes. Both files describe identical data — see
[MySQL and SQLite](docs/mysql-and-sqlite.md). The educational `SELECT`,
`ORDER BY`, `WHERE`, aliases, `GROUP BY`, `HAVING` and aggregate queries behave
the same in both engines; date and string functions can differ.

## SQL examples

Six curated files in [`examples/`](examples/) follow the book and run unchanged
on both engines:

| File | Topic | Book chapter |
|---|---|---|
| `01-select.sql` | SELECT, DISTINCT | 04 — Querying data |
| `02-sorting.sql` | ORDER BY | 05 — Sorting data |
| `03-filtering.sql` | WHERE, AND/OR, IN, NULL | 06 — Filtering data |
| `04-aliases.sql` | Column and table aliases | 07 — Aliases |
| `05-grouping.sql` | GROUP BY, HAVING | 08 — Grouping data |
| `06-aggregate-functions.sql` | COUNT, SUM, AVG, MIN, MAX | 09 — Aggregate functions |

Each file starts with a metadata header (`title`, `description`, `chapter`,
`level`, `category`) that the terminal sandbox reads to build its Examples
screen. The rest of the file is ordinary SQL with explanatory comments.

## Practise with this database

| Environment | Engine | What it is for |
|---|---|---|
| [Browser SQL sandbox](https://sql.sergeyromanenko.com/sandbox/) | SQLite (WebAssembly) | Try queries with no installation |
| [SQL Introduction Sandbox](https://github.com/Awilum/sql-introduction-sandbox) | SQLite (local file) | Offline practice in a Python terminal application |
| MySQL + [free course](https://sql.sergeyromanenko.com/courses/sql-introduction/) | MySQL | The dialect used by the book and the Stepik course |

The terminal sandbox bundles a synchronized snapshot of this database. See
[Using SQL Introduction Sandbox](docs/using-sql-introduction-sandbox.md) for what
it is, how to install it and how its assets relate to this repository.

## Project structure

```text
.
├── database/
│   ├── mysql/         schema.sql, seed.sql, full.sql
│   └── sqlite/        schema.sql, seed.sql, full.sql, sql-introduction.sqlite
├── examples/          6 curated .sql files + README
├── docs/              schema, data dictionary, dialect guide, usage, sandbox
├── scripts/           build_sqlite.py, validate_database.py
├── tests/             dataset and examples tests (no application code)
├── DATASET_VERSION
├── README.md · README.ru.md · LICENSE · NOTICE.md · CHANGELOG.md
```

## Validation

No application dependencies are required. Python 3.9+ and its standard library
are enough; the tests additionally use pytest.

```bash
python scripts/build_sqlite.py       # rebuild the binary from schema + seed
python scripts/validate_database.py  # 43 checks, exits non-zero on failure

python -m pip install pytest
python -m pytest                     # dataset and examples tests
```

Validation checks the schema, all 50 nicknames, ids, the `Россия` default,
preserved NULLs, date validity, `win_rate` arithmetic, MySQL/SQLite seed
equivalence, every example statement, and the book's known results:

```text
COUNT(*) = 50
MAX(wins) = 620
MIN(level) = 5
AVG(rating) WHERE rank_title = 'Gold' = 2161.8750
SUM(wins) WHERE guild = 'Фениксы Конфлюкса' = 782
```

## Documentation

- [Database schema](docs/database-schema.md)
- [Data dictionary](docs/data-dictionary.md)
- [MySQL and SQLite](docs/mysql-and-sqlite.md)
- [Using the database](docs/using-the-database.md)
- [Using SQL Introduction Sandbox](docs/using-sql-introduction-sandbox.md)
- [Russian README](README.ru.md)

## License and attribution

**Dataset, schema and SQL examples:** MIT — use them freely for teaching,
courses and your own practice.
**Scripts and tooling:** MIT — see [LICENSE](LICENSE).
**Prose documentation:** © Sergey Romanenko, distributed under CC BY-NC 4.0,
consistent with the SQL Introduction book from which it is derived.
See [NOTICE.md](NOTICE.md) for the exact scope.

The SQL Introduction book is © Sergey Romanenko and distributed under
CC BY-NC 4.0; this repository reuses the educational dataset and the queries
that accompany it.

Author: **Sergey Romanenko** — [website](https://sergeyromanenko.com/) ·
[GitHub](https://github.com/Awilum) · [Telegram](https://awilum.t.me)

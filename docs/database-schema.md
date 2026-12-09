# Database schema

The SQL Introduction Database contains one educational table, `players`, with
exactly 50 records. Both the MySQL and the SQLite variants describe the same
structure and the same data.

## Table `players`

| Column | MySQL type | SQLite type | Constraints | Description |
|---|---|---|---|---|
| `id` | `INT AUTO_INCREMENT` | `INTEGER PRIMARY KEY AUTOINCREMENT` | primary key | Unique player identifier |
| `nickname` | `VARCHAR(50)` | `VARCHAR(50)` | `NOT NULL` | In-game nickname |
| `email` | `VARCHAR(100)` | `VARCHAR(100)` | `NOT NULL` | Player email |
| `city` | `VARCHAR(50)` | `VARCHAR(50)` | `NOT NULL` | Russian city |
| `country` | `VARCHAR(50)` | `VARCHAR(50)` | `NOT NULL DEFAULT 'Россия'` | Country |
| `level` | `INT` | `INT` | `NOT NULL` | Character level |
| `rating` | `INT` | `INT` | `NOT NULL` | Competitive rating |
| `rank_title` | `VARCHAR(50)` | `VARCHAR(50)` | nullable | Bronze, Silver, Gold, Platinum, Diamond, Master |
| `guild` | `VARCHAR(50)` | `VARCHAR(50)` | nullable | Guild or clan; `NULL` when none |
| `wins` | `INT` | `INT` | `NOT NULL DEFAULT 0` | Wins |
| `losses` | `INT` | `INT` | `NOT NULL DEFAULT 0` | Losses |
| `win_rate` | `DECIMAL(5,2)` | `DECIMAL(5,2)` | nullable | Win percentage |
| `last_login` | `DATE` | `DATE` | nullable | Last login date (`YYYY-MM-DD`) |
| `registration_date` | `DATE` | `DATE` | `NOT NULL` | Registration date (`YYYY-MM-DD`) |

The column order matches the book and the original MySQL definition.

## MySQL definition

```sql
CREATE TABLE IF NOT EXISTS players (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'Уникальный ID пользователя',
    nickname VARCHAR(50) NOT NULL COMMENT 'Игровой ник',
    email VARCHAR(100) NOT NULL COMMENT 'Email игрока',
    city VARCHAR(50) NOT NULL COMMENT 'Город России',
    country VARCHAR(50) NOT NULL DEFAULT 'Россия' COMMENT 'Страна',
    level INT NOT NULL COMMENT 'Уровень игрока',
    rating INT NOT NULL COMMENT 'Рейтинг игрока',
    rank_title VARCHAR(50) COMMENT 'Звание/ранг (Bronze, Silver, Gold и т.д.)',
    guild VARCHAR(50) COMMENT 'Гильдия или клан',
    wins INT NOT NULL DEFAULT 0 COMMENT 'Победы',
    losses INT NOT NULL DEFAULT 0 COMMENT 'Поражения',
    win_rate DECIMAL(5,2) COMMENT 'Процент побед',
    last_login DATE COMMENT 'Последний вход',
    registration_date DATE NOT NULL COMMENT 'Дата регистрации'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

## SQLite definition

```sql
CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nickname VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL,
    city VARCHAR(50) NOT NULL,
    country VARCHAR(50) NOT NULL DEFAULT 'Россия',
    level INT NOT NULL,
    rating INT NOT NULL,
    rank_title VARCHAR(50),
    guild VARCHAR(50),
    wins INT NOT NULL DEFAULT 0,
    losses INT NOT NULL DEFAULT 0,
    win_rate DECIMAL(5,2),
    last_login DATE,
    registration_date DATE NOT NULL
);
```

SQLite stores `DECIMAL(5,2)` with NUMERIC affinity and `DATE` as ISO-8601 text,
so values such as `60.00` and `2026-06-20` round-trip unchanged. SQLite has no
native column comments; their Russian text lives in the MySQL schema and is
translated in the [data dictionary](data-dictionary.md).

## Indexes

There are no secondary indexes. With 50 rows, SQLite and MySQL scan the table
faster than an index would help, and the book does not teach indexes yet.

## Verifying the schema yourself

```bash
sqlite3 database/sqlite/sql-introduction.sqlite ".schema players"
```

```sql
SHOW CREATE TABLE players;   -- MySQL
```

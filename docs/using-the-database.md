# Using the database

Four ways to work with the same 50 players: download the SQLite file, load the
MySQL scripts, open the browser sandbox, or install the terminal sandbox.

## Download the SQLite database

| File | Purpose |
|---|---|
| [`database/sqlite/sql-introduction.sqlite`](../database/sqlite/sql-introduction.sqlite) | Ready-to-use binary database |
| [`database/sqlite/schema.sql`](../database/sqlite/schema.sql) | `CREATE TABLE` only |
| [`database/sqlite/seed.sql`](../database/sqlite/seed.sql) | 50 `INSERT` records |
| [`database/sqlite/full.sql`](../database/sqlite/full.sql) | schema + data in one script |

Direct download:
`https://github.com/Awilum/sql-introduction-database/raw/master/database/sqlite/sql-introduction.sqlite`

## SQLite command line

```bash
sqlite3 sql-introduction.sqlite
```

```sql
.headers on
.mode column
SELECT nickname, city, level FROM players ORDER BY rating DESC LIMIT 5;
.schema players
.quit
```

Run a script:

```bash
sqlite3 sql-introduction.sqlite < examples/01-select.sql
```

Open the file in a graphical client (DB Browser for SQLite, TablePlus, DataGrip
or the SQLite extension of your editor) if you prefer a GUI. Nothing in this
repository requires one.

## MySQL

```bash
mysql -u root -p < database/mysql/full.sql
```

```sql
USE sql_introduction;
SELECT nickname, level, rating FROM players ORDER BY rating DESC LIMIT 5;
```

See [mysql-and-sqlite.md](mysql-and-sqlite.md) for the dialect differences.

## SQL examples

The [`examples/`](../examples/) directory contains six files that follow the
book chapters. Every statement runs unchanged on SQLite and MySQL. Read
[`examples/README.md`](../examples/README.md) for the topic-to-chapter map.

## The same data in three places

| Environment | Engine | What it is for |
|---|---|---|
| [Browser sandbox](https://sql.sergeyromanenko.com/sandbox/) | SQLite (WebAssembly) | Try queries with no installation |
| [SQL Introduction Sandbox](https://github.com/Awilum/sql-introduction-sandbox) | SQLite (local file) | Offline practice in a Python terminal application |
| MySQL + [free course](https://sql.sergeyromanenko.com/courses/sql-introduction/) | MySQL | The dialect used by the book and Stepik course |

## Keeping the dataset intact

Treat `database/sqlite/sql-introduction.sqlite` as read-only. The terminal
sandbox bundles its own copy and runs every modifying statement in a separate
workspace, so the original is never changed. For your own experiments with the
plain file:

```bash
cp database/sqlite/sql-introduction.sqlite ~/players-playground.sqlite
```

## Rebuilding and validating

```bash
python scripts/build_sqlite.py      # recreate the .sqlite file from SQL
python scripts/validate_database.py # 43 checks: schema, data, examples
```

## Read more

- [Database schema](database-schema.md)
- [Data dictionary](data-dictionary.md)
- [Using SQL Introduction Sandbox](using-sql-introduction-sandbox.md)
- [SQL Introduction book](https://sql.sergeyromanenko.com/books/sql-introduction/)

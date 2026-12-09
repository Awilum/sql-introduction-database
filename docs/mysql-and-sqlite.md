# MySQL and SQLite

The book and the free Stepik course use **MySQL**. The website sandbox and the
terminal sandbox use **SQLite**. The two variants in this repository contain the
same 50 players and the same values, but they are not interchangeable files.

## What differs

| Topic | MySQL | SQLite |
|---|---|---|
| Auto-increment | `INT AUTO_INCREMENT` | `INTEGER PRIMARY KEY AUTOINCREMENT` |
| Column comments | `COMMENT '…'` | not supported |
| Database creation | `CREATE DATABASE …; USE …;` | the file *is* the database |
| Text types | `VARCHAR(n)` with a real length limit | `VARCHAR(n)` has TEXT affinity; length is not enforced |
| Decimal | `DECIMAL(5,2)` fixed point | `DECIMAL(5,2)` NUMERIC affinity (stored as integer/real) |
| Dates | native `DATE` | ISO-8601 text (`YYYY-MM-DD`) |
| Booleans | `TINYINT(1)` | integers `0`/`1` |
| Identifiers | backticks | double quotes or `[brackets]` |
| `LIMIT` | supported | supported |
| `AUTO_INCREMENT` reset | `ALTER TABLE … AUTO_INCREMENT = 1` | `DELETE FROM sqlite_sequence WHERE name = 'players'` |
| Character set | `utf8mb4` | UTF-8 by definition |

## What is the same

- The table name, column names and column order.
- `PRIMARY KEY`, `NOT NULL` and `DEFAULT` constraints.
- All 50 records, including `NULL` guilds.
- The SQL taught in the book: `SELECT`, `DISTINCT`, `ORDER BY`, `WHERE`,
  aliases, `GROUP BY`, `HAVING` and the aggregate functions.
- The results the book relies on, for example `COUNT(*) = 50` and
  `AVG(rating) = 2161.875` for Gold players.

Differences appear with date functions (`DATE_FORMAT` vs `strftime`), string
functions (`CONCAT` works in both, but `IFNULL` vs `COALESCE` habits differ) and
`LIMIT`/`OFFSET` edge cases. The examples in this repository avoid those
functions so they run unchanged on both engines.

## Setting up MySQL

```bash
mysql -u root -p < database/mysql/full.sql
mysql -u root -p sql_introduction
```

Then:

```sql
SELECT COUNT(*) FROM players;   -- 50
```

`full.sql` creates the `sql_introduction` database, the table and the seed data.
Use `schema.sql` and `seed.sql` separately if you prefer to create the database
yourself.

## Setting up SQLite

```bash
sqlite3 database/sqlite/sql-introduction.sqlite
```

The committed `.sqlite` file is ready to use. To rebuild it from source:

```bash
python scripts/build_sqlite.py
```

Or load the plain SQL into a new file:

```bash
sqlite3 my-players.sqlite < database/sqlite/full.sql
```

## Verifying equivalence

```bash
python scripts/validate_database.py
```

The script loads the MySQL seed file into an in-memory SQLite database with the
SQLite schema and compares every column of every row with the canonical file.
It does not need a MySQL server. If a MySQL server is available, you can repeat
the comparison directly:

```sql
-- MySQL
SELECT COUNT(*), SUM(wins), AVG(rating) FROM players;
-- SQLite
SELECT COUNT(*), SUM(wins), AVG(rating) FROM players;
```

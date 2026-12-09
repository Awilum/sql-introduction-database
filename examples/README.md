# SQL Examples

A curated set of queries that follow the chapters of the free
[SQL Introduction](https://github.com/Awilum/sql-introduction) book. Every
example runs unchanged against the SQLite database in this repository and
against the MySQL version, because the dataset is identical.

| File | Topic | Book chapter | Examples |
|---|---|---|---|
| [`01-select.sql`](01-select.sql) | Basic SELECT, DISTINCT | 04 — Querying data | 4 |
| [`02-sorting.sql`](02-sorting.sql) | ORDER BY | 05 — Sorting data | 3 |
| [`03-filtering.sql`](03-filtering.sql) | WHERE, AND/OR, IN, IS NULL | 06 — Filtering data | 5 |
| [`04-aliases.sql`](04-aliases.sql) | Column and table aliases | 07 — Aliases | 2 |
| [`05-grouping.sql`](05-grouping.sql) | GROUP BY, HAVING | 08 — Grouping data | 7 |
| [`06-aggregate-functions.sql`](06-aggregate-functions.sql) | COUNT, SUM, AVG, MIN, MAX | 09 — Aggregate functions | 5 |

26 examples in total.

## File format

Each file starts with a topic header, then one block per example:

```sql
-- SQL Introduction Database — examples: Basic SELECT
-- topic: SELECT
-- title: Basic SELECT
-- description: Retrieve every column, then only the columns you need.
-- chapter: 04-querying-data
-- level: beginner

-- example: select-all-players
-- title: Select all players
-- description: Retrieve all 50 records with every column.
-- objective: Read a whole table before you start filtering it.
-- expected: 50 rows and 14 columns.
SELECT * FROM players;
```

Topic header keys: `topic`, `title`, `description`, `chapter`, `level`.
Example keys: `example` (the stable id), `title`, `description`, `objective`,
`expected`, and optional `level` and `chapter` that override the topic values.

Every example block holds exactly one statement, so it can be run on its own.
The comments above the statement are the metadata; comments inside the
statement are preserved.

The [SQL Introduction Sandbox](https://github.com/Awilum/sql-introduction-sandbox)
reads these files directly to build its Examples screen: it lists the topics,
counts the examples, and can run, copy or load one example at a time.

## Run an example

SQLite:

```bash
sqlite3 database/sqlite/sql-introduction.sqlite < examples/01-select.sql
```

MySQL:

```bash
mysql -u root -p < database/mysql/full.sql
mysql -u root -p < examples/01-select.sql
```

Run a single example by copying its statement, or install the standalone
Sandbox:

```bash
sql-introduction-sandbox
```

The Sandbox bundles a synchronized copy of these files, so its Examples screen
always matches this directory. The dataset itself is maintained here.

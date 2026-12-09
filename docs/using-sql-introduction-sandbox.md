# Using SQL Introduction Sandbox

**SQL Introduction Sandbox** is a free, offline SQL playground for your
terminal, built with Python, [Textual](https://textual.textualize.io/) and
SQLite. It opens the same Players database as the browser sandbox and gives you
a small SQL IDE: browse the rows, run queries, read the schema and load examples
from the book — all without a network connection.

It is a separate product with its own repository and documentation:

**https://github.com/Awilum/sql-introduction-sandbox**

## How it relates to this repository

| Thing | Where it lives |
|---|---|
| Schema, seed data, SQLite binary, SQL examples | This repository — the single source of truth |
| Textual application, tests, installation docs | [SQL Introduction Sandbox](https://github.com/Awilum/sql-introduction-sandbox) |
| A runnable copy of the database and examples | Bundled inside the Sandbox package, generated from this repository |

The Sandbox does not maintain its own version of the educational data. Its
maintainers synchronize the database and examples from here with
`scripts/sync_database_assets.py`, and the bundle records the dataset version
and the SHA-256 checksum of the SQLite file. `DATASET_VERSION` in this
repository identifies the dataset that a Sandbox release is compatible with.

Installing the Sandbox does **not** require cloning this repository, and the
application never downloads anything at runtime.

## Install it

```bash
git clone https://github.com/Awilum/sql-introduction-sandbox.git
cd sql-introduction-sandbox

python3 -m venv .venv
source .venv/bin/activate        # Windows: .\.venv\Scripts\Activate.ps1

python -m pip install -e .
sql-introduction-sandbox
```

Requirements: Python 3.9+ (3.11+ recommended), a 256-colour terminal, and no
MySQL server, browser or network connection after installation.

## What you get

- **Overview** — live statistics, dataset version and workspace state.
- **Browse** — all 50 players with search and a profile panel.
- **SQL Console** — syntax highlighting, `Ctrl+Enter` to run, timings, row
  limits and readable errors.
- **Examples** — the six files from this repository's `examples/` directory.
- **Schema** — types, constraints, descriptions and the real `CREATE TABLE`.

Your queries run against a private workspace copy, so the bundled database is
never modified. Reset restores a clean copy at any time.

## If you only want the data

You do not need the Sandbox to use this database. Download the SQLite file or
run the MySQL scripts directly — see [Using the database](using-the-database.md).
The Sandbox is an optional convenience for people who prefer a keyboard-driven,
offline workflow.

## Keep reading

- [SQL Introduction Sandbox documentation](https://github.com/Awilum/sql-introduction-sandbox#readme)
- [SQL Introduction book](https://sql.sergeyromanenko.com/books/sql-introduction/)
- [Browser SQL sandbox](https://sql.sergeyromanenko.com/sandbox/)
- [Official SQL website](https://sql.sergeyromanenko.com/)

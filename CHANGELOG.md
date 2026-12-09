# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] — 2026-12-09

First public release of SQL Introduction Database.

### Added

- MySQL database schema, seed data and a complete setup script for the
  `players` table.
- SQLite database schema, seed data, complete setup script and the
  distributable `database/sqlite/sql-introduction.sqlite` database containing
  50 original players.
- Curated SQL examples covering SELECT, sorting, filtering, aliases, grouping
  and aggregate functions, linked to the corresponding SQL Introduction book
  chapters.
- Reproducible database build process through
  `scripts/build_sqlite.py`.
- Automated database validation through
  `scripts/validate_database.py`.
- `DATASET_VERSION` (1.0.0), allowing companion projects to identify and track
  the database version they bundle.
- `NOTICE.md` documenting the licensing scope of the dataset, source code and
  documentation.
- Database-only automated tests in `tests/test_dataset.py` and
  `tests/test_examples.py`, independent of application code.
- English and Russian documentation, including database references and usage
  instructions.
- `docs/using-sql-introduction-sandbox.md`, documenting the companion
  application and how to use it.
- Documentation of the four-project SQL learning ecosystem.

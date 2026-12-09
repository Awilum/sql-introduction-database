# License scope and attribution

This repository mixes data, code and prose, and they are not all licensed the
same way. This notice states the scope of each part.

## MIT License

The [MIT License](LICENSE) covers:

- the database schema and seed data in `database/` (MySQL and SQLite),
- the distributable `database/sqlite/sql-introduction.sqlite` file,
- the SQL examples in `examples/`,
- the Python scripts in `scripts/`,
- the tests in `tests/`.

You may copy, modify, redistribute and use these materials commercially,
including in your own courses and teaching materials.

## Documentation

The prose documentation in `docs/` and the README files describe material from
the **SQL Introduction** book and are © Sergey Romanenko, distributed under
**CC BY-NC 4.0**, the same license as the book. They may be shared and adapted
for non-commercial purposes with attribution.

## The book

The SQL Introduction book itself is a separate project:
https://github.com/Awilum/sql-introduction

Its text, illustrations and publication files are not part of this repository.
Only the educational dataset and the queries that accompany it are reused here.

## Third-party software

This repository has no runtime dependencies. Running the validation and tests
requires Python 3.9+ and, for the tests, pytest (MIT). The SQLite file is
created with Python's standard `sqlite3` module; SQLite itself is in the public
domain.

## Attribution

Author: **Sergey Romanenko**

- Website: https://sergeyromanenko.com/
- GitHub: https://github.com/Awilum
- Telegram: https://awilum.t.me

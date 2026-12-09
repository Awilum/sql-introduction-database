#!/usr/bin/env python3
"""Build the distributable SQLite database from schema.sql and seed.sql.

The binary database is a committed asset. This script makes it reproducible:

    python scripts/build_sqlite.py

It reads ``database/sqlite/schema.sql`` and ``database/sqlite/seed.sql``,
writes ``database/sqlite/full.sql``, then recreates
``database/sqlite/sql-introduction.sqlite`` from scratch.
"""

from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SQLITE_DIR = REPO_ROOT / "database" / "sqlite"
SCHEMA_PATH = SQLITE_DIR / "schema.sql"
SEED_PATH = SQLITE_DIR / "seed.sql"
FULL_PATH = SQLITE_DIR / "full.sql"
DATABASE_PATH = SQLITE_DIR / "sql-introduction.sqlite"

FULL_HEADER = """-- SQL Introduction Database — SQLite full setup
-- Recreates the complete players database from schema and seed data.
--
-- Usage: sqlite3 sql-introduction.sqlite < database/sqlite/full.sql

"""

EXPECTED_RECORDS = 50


def build_full_sql() -> str:
    """Compose full.sql from the canonical schema and seed files."""
    schema = SCHEMA_PATH.read_text(encoding="utf-8")
    seed = SEED_PATH.read_text(encoding="utf-8")
    return f"{FULL_HEADER}{schema}\n{seed}"


def build_database() -> Path:
    """Recreate the SQLite database file and return its path."""
    if not SCHEMA_PATH.exists():
        raise FileNotFoundError(f"Schema file not found: {SCHEMA_PATH}")
    if not SEED_PATH.exists():
        raise FileNotFoundError(f"Seed file not found: {SEED_PATH}")

    full_sql = build_full_sql()
    FULL_PATH.write_text(full_sql, encoding="utf-8")

    if DATABASE_PATH.exists():
        DATABASE_PATH.unlink()

    connection = sqlite3.connect(DATABASE_PATH)
    try:
        connection.executescript(full_sql)
        connection.commit()
        count = connection.execute("SELECT COUNT(*) FROM players").fetchone()[0]
        if count != EXPECTED_RECORDS:
            raise RuntimeError(
                f"Expected {EXPECTED_RECORDS} players after seeding, found {count}"
            )
        connection.execute("VACUUM")
    finally:
        connection.close()
    return DATABASE_PATH


def main() -> int:
    try:
        path = build_database()
    except Exception as exc:  # noqa: BLE001 - CLI reporting
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Built {path.relative_to(REPO_ROOT)} (50 players)")
    print(f"Wrote {FULL_PATH.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Shared fixtures for the SQL Introduction Database test suite.

The suite covers the database itself: schema, data, seed equivalence and the
educational examples. It imports no application package.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def repo_root() -> Path:
    return REPO_ROOT


@pytest.fixture
def canonical_db(repo_root: Path) -> Path:
    path = repo_root / "database" / "sqlite" / "sql-introduction.sqlite"
    assert path.is_file(), f"missing canonical database: {path}"
    return path


@pytest.fixture
def connection(canonical_db: Path):
    conn = sqlite3.connect(canonical_db)
    try:
        yield conn
    finally:
        conn.close()


@pytest.fixture
def fresh_database(repo_root: Path):
    """An in-memory database built from the SQLite schema and seed files."""
    conn = sqlite3.connect(":memory:")
    conn.executescript(
        (repo_root / "database" / "sqlite" / "schema.sql").read_text(encoding="utf-8")
    )
    conn.executescript(
        (repo_root / "database" / "sqlite" / "seed.sql").read_text(encoding="utf-8")
    )
    try:
        yield conn
    finally:
        conn.close()

"""Dataset integrity and the results the SQL Introduction book relies on."""

from __future__ import annotations

import sqlite3

import pytest


def scalar(connection: sqlite3.Connection, sql: str):
    return connection.execute(sql).fetchone()[0]


def test_book_known_results(connection):
    assert scalar(connection, "SELECT COUNT(*) FROM players") == 50
    assert scalar(connection, "SELECT MAX(wins) FROM players") == 620
    assert scalar(connection, "SELECT MIN(level) FROM players") == 5
    assert scalar(
        connection, "SELECT AVG(rating) FROM players WHERE rank_title = 'Gold'"
    ) == pytest.approx(2161.875)
    assert scalar(
        connection,
        "SELECT SUM(wins) FROM players WHERE guild = 'Фениксы Конфлюкса'",
    ) == 782


def test_rank_distribution(connection):
    rows = connection.execute(
        "SELECT rank_title, COUNT(*) FROM players GROUP BY rank_title ORDER BY rank_title"
    ).fetchall()
    assert dict(rows) == {
        "Bronze": 8,
        "Diamond": 3,
        "Gold": 16,
        "Master": 1,
        "Platinum": 9,
        "Silver": 13,
    }


def test_ids_are_unique_and_contiguous(connection):
    ids = [row[0] for row in connection.execute("SELECT id FROM players ORDER BY id")]
    assert ids == list(range(1, 51))


def test_null_values_are_preserved(connection):
    assert scalar(connection, "SELECT COUNT(*) FROM players WHERE guild IS NULL") == 13
    assert (
        connection.execute(
            "SELECT guild FROM players WHERE nickname = 'CatQueen'"
        ).fetchone()[0]
        is None
    )


def test_dates_are_valid_iso_dates(connection):
    rows = connection.execute(
        "SELECT last_login, registration_date FROM players"
    ).fetchall()
    for last_login, registration in rows:
        assert len(registration) == 10
        assert registration[4] == "-" and registration[7] == "-"
        if last_login is not None:
            assert len(last_login) == 10
            assert last_login[4] == "-" and last_login[7] == "-"


def test_decimal_precision_is_kept(connection):
    value = connection.execute(
        "SELECT win_rate FROM players WHERE nickname = 'AlphaKnight'"
    ).fetchone()[0]
    assert float(value) == pytest.approx(60.00)
    value = connection.execute(
        "SELECT win_rate FROM players WHERE nickname = 'Lia'"
    ).fetchone()[0]
    assert round(float(value), 2) == 56.52


def test_country_default_applies(connection):
    assert scalar(connection, "SELECT COUNT(DISTINCT country) FROM players") == 1
    assert scalar(connection, "SELECT MIN(country) FROM players") == "Россия"


def test_canonical_email_domains(connection):
    """The original dataset uses two email domains; both records are pinned."""
    rows = dict(
        connection.execute(
            "SELECT nickname, email FROM players WHERE nickname IN ('SeaWolf', 'Fisherman')"
        ).fetchall()
    )
    assert rows == {
        "SeaWolf": "sea_wolf@mail.ru",
        "Fisherman": "fisherman@yandex.ru",
    }


def test_seed_files_match_the_canonical_database(repo_root, connection):
    canonical = connection.execute(
        "SELECT nickname, email, city, level, rating, guild FROM players ORDER BY id"
    ).fetchall()
    schema = (repo_root / "database" / "sqlite" / "schema.sql").read_text(encoding="utf-8")
    for seed_name in ("sqlite/seed.sql", "mysql/seed.sql"):
        reference = sqlite3.connect(":memory:")
        try:
            reference.executescript(schema)
            reference.executescript(
                (repo_root / "database" / seed_name).read_text(encoding="utf-8")
            )
            rows = reference.execute(
                "SELECT nickname, email, city, level, rating, guild FROM players ORDER BY id"
            ).fetchall()
        finally:
            reference.close()
        assert rows == canonical, f"{seed_name} diverges from the SQLite database"


def test_grouping_example_matches_the_book(connection):
    rows = connection.execute(
        "SELECT rank_title, COUNT(id) AS players_count FROM players "
        "GROUP BY rank_title HAVING COUNT(id) > 10 ORDER BY players_count DESC"
    ).fetchall()
    assert rows == [("Gold", 16), ("Silver", 13)]

    rows = connection.execute(
        "SELECT city, ROUND(AVG(level), 1) AS avg_level FROM players "
        "WHERE city = 'Москва' GROUP BY city"
    ).fetchall()
    assert rows and rows[0][0] == "Москва"

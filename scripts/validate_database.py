#!/usr/bin/env python3
"""Validate the canonical SQLite database, the seed files and the examples.

    python scripts/validate_database.py

Exits with status 0 when every check passes, 1 otherwise, and prints a short
report. No MySQL server is required: the MySQL seed file is executed in an
in-memory SQLite database with the equivalent SQLite schema, which proves that
both variants contain the same values.
"""

from __future__ import annotations

import sqlite3
from datetime import date
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

SQLITE_DIR = REPO_ROOT / "database" / "sqlite"
MYSQL_DIR = REPO_ROOT / "database" / "mysql"
CANONICAL_DB = SQLITE_DIR / "sql-introduction.sqlite"

METADATA_KEYS = ("title", "description", "chapter", "level", "category")


@dataclass(frozen=True)
class Example:
    """One educational example file with the metadata its header declares."""

    slug: str
    title: str
    chapter: str
    sql: str


def load_examples(directory: Path) -> list[Example]:
    """Read every ``.sql`` example and parse its comment header."""
    examples: list[Example] = []
    for path in sorted(directory.glob("*.sql")):
        sql = path.read_text(encoding="utf-8")
        metadata: dict[str, str] = {}
        for line in sql.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            if not stripped.startswith("--"):
                break
            body = stripped[2:].strip()
            if ":" not in body:
                continue
            key, value = body.split(":", 1)
            key = key.strip().lower()
            if key in METADATA_KEYS and key not in metadata:
                metadata[key] = value.strip()
        examples.append(
            Example(
                slug=path.stem,
                title=metadata.get("title", path.stem.replace("-", " ").title()),
                chapter=metadata.get("chapter", ""),
                sql=sql,
            )
        )
    return examples


def split_statements(sql: str) -> list[str]:
    """Split a commented script into statements, ignoring quotes and comments."""
    statements: list[str] = []
    buffer: list[str] = []
    in_string = False
    index = 0
    length = len(sql)

    while index < length:
        char = sql[index]

        if in_string:
            if char == "'":
                if index + 1 < length and sql[index + 1] == "'":
                    buffer.append("''")
                    index += 2
                    continue
                in_string = False
            buffer.append(char)
            index += 1
            continue

        if char == "'":
            in_string = True
            buffer.append(char)
            index += 1
            continue

        if char == "-" and sql.startswith("--", index):
            newline = sql.find("\n", index)
            if newline == -1:
                break
            buffer.append("\n")
            index = newline + 1
            continue

        if char == "/" and sql.startswith("/*", index):
            end = sql.find("*/", index + 2)
            index = length if end == -1 else end + 2
            buffer.append("\n")
            continue

        if char == ";":
            statement = "".join(buffer).strip()
            if statement:
                statements.append(statement)
            buffer = []
            index += 1
            continue

        buffer.append(char)
        index += 1

    trailing = "".join(buffer).strip()
    if trailing:
        statements.append(trailing)
    return statements

COLUMNS = (
    "nickname, email, city, country, level, rating, rank_title, guild, "
    "wins, losses, win_rate, last_login, registration_date"
)

EXPECTED_NICKNAMES = (
    "AlphaKnight", "CatQueen", "ThunderStrike", "AliceFox", "MaxDrive",
    "NightWolf", "StarDust", "SteelKnight", "CyberKing", "PhoenixRF",
    "GnomeMiner", "SiberianLion", "WindChange", "SilentStream", "BalticStorm",
    "PrinceX", "ForestHunter", "AmurTiger", "BlackSea", "RiverMaid",
    "SeaWolf", "SteppeEagle", "NorthLight", "SilverArrow", "Fisherman",
    "StormBringer", "KazanCat", "MountainQueen", "AdmiralB", "MoscowGuy",
    "Meteorite", "DiamondUser", "RyazanRider", "TverWanderer", "CossackRider",
    "YarBear", "BaikalSeal", "LipetskBoy", "PskovLynx", "FalconScout",
    "AltaiShaman", "TulaBaker", "KurskBird", "KamchatkaCrab", "VologdaUser",
    "ShieldWall", "RangerX", "MagnetPoint", "CheeseLover", "Lia",
)

EXPECTED_RANKS = {
    "Bronze": 8,
    "Diamond": 3,
    "Gold": 16,
    "Master": 1,
    "Platinum": 9,
    "Silver": 13,
}

NULL_GUILDS = {
    "CatQueen", "StarDust", "WindChange", "PrinceX", "BlackSea",
    "NorthLight", "Fisherman", "KazanCat", "RyazanRider", "LipetskBoy",
    "TulaBaker", "ShieldWall", "CheeseLover",
}

failures: list[str] = []
checks = 0


def check(condition: bool, message: str, detail: str = "") -> None:
    global checks
    checks += 1
    if condition:
        print(f"  ok    {message}")
    else:
        failures.append(message if not detail else f"{message}: {detail}")
        print(f"  FAIL  {message}" + (f" — {detail}" if detail else ""))


def header(text: str) -> None:
    print(f"\n{text}")


def open_canonical() -> sqlite3.Connection:
    return sqlite3.connect(f"file:{CANONICAL_DB}?mode=ro", uri=True)


def build_reference(seed: Path) -> sqlite3.Connection:
    """Load a seed file into an in-memory database with the SQLite schema."""
    connection = sqlite3.connect(":memory:")
    connection.executescript((SQLITE_DIR / "schema.sql").read_text(encoding="utf-8"))
    connection.executescript(seed.read_text(encoding="utf-8"))
    return connection


def scalar(connection: sqlite3.Connection, sql: str):
    row = connection.execute(sql).fetchone()
    return row[0] if row else None


def validate_files() -> None:
    header("Files")
    for path in (
        MYSQL_DIR / "schema.sql",
        MYSQL_DIR / "seed.sql",
        MYSQL_DIR / "full.sql",
        SQLITE_DIR / "schema.sql",
        SQLITE_DIR / "seed.sql",
        SQLITE_DIR / "full.sql",
        CANONICAL_DB,
    ):
        check(path.is_file(), f"exists: {path.relative_to(REPO_ROOT)}")
    check(
        CANONICAL_DB.is_file() and CANONICAL_DB.stat().st_size > 0,
        "SQLite database is not empty",
    )


def validate_database(connection: sqlite3.Connection) -> None:
    header("Database and schema")
    tables = [
        row[0]
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name"
        )
    ]
    check(tables == ["players"], "exactly one educational table (players)", str(tables))

    columns = connection.execute("PRAGMA table_info(players)").fetchall()
    check(len(columns) == 14, "players has 14 columns", str(len(columns)))
    names = [column[1] for column in columns]
    check(names[0] == "id" and names[-1] == "registration_date", "column order is preserved")
    primary_keys = [column[1] for column in columns if column[5]]
    check(primary_keys == ["id"], "primary key is id")
    not_null = {column[1] for column in columns if column[3]}
    # SQLite reports notnull=0 for INTEGER PRIMARY KEY, which is implicitly
    # NOT NULL; the explicit constraints are checked separately.
    check(
        not_null == {
            "nickname", "email", "city", "country", "level", "rating",
            "wins", "losses", "registration_date",
        },
        "NOT NULL constraints are preserved",
        str(sorted(not_null)),
    )

    header("Records")
    total = scalar(connection, "SELECT COUNT(*) FROM players")
    check(total == 50, "players contains exactly 50 records", str(total))

    nicknames = {row[0] for row in connection.execute("SELECT nickname FROM players")}
    check(nicknames == set(EXPECTED_NICKNAMES), "all 50 expected nicknames exist")
    check(
        len(nicknames) == len(EXPECTED_NICKNAMES),
        "nicknames are unique",
        str(len(nicknames)),
    )

    ids = [row[0] for row in connection.execute("SELECT id FROM players ORDER BY id")]
    check(ids == list(range(1, 51)), "ids are unique and contiguous 1..50")

    countries = {row[0] for row in connection.execute("SELECT DISTINCT country FROM players")}
    check(countries == {"Россия"}, "country defaults to Россия", str(countries))

    null_guilds = {
        row[0] for row in connection.execute("SELECT nickname FROM players WHERE guild IS NULL")
    }
    check(null_guilds == NULL_GUILDS, "optional NULL guilds are preserved", str(len(null_guilds)))
    check(
        scalar(connection, "SELECT COUNT(*) FROM players WHERE rank_title IS NULL") == 0,
        "every player has a rank",
    )

    header("Dates and numbers")
    bad_dates = []
    for nickname, last_login, registration in connection.execute(
        "SELECT nickname, last_login, registration_date FROM players"
    ):
        try:
            date.fromisoformat(registration)
            if last_login is not None:
                date.fromisoformat(last_login)
        except ValueError:
            bad_dates.append(nickname)
    check(not bad_dates, "all dates are valid ISO-8601 values", str(bad_dates))

    bad_rates = []
    for nickname, wins, losses, win_rate in connection.execute(
        "SELECT nickname, wins, losses, win_rate FROM players"
    ):
        matches = wins + losses
        expected = round(wins / matches * 100, 2) if matches else 0.0
        if abs(float(win_rate) - expected) > 0.01:
            bad_rates.append((nickname, win_rate, expected))
    check(not bad_rates, "win_rate matches wins/(wins+losses)", str(bad_rates))

    header("Seed equivalence (MySQL vs SQLite)")
    mysql_seed = MYSQL_DIR / "seed.sql"
    mysql_reference = build_reference(mysql_seed)
    sqlite_reference = build_reference(SQLITE_DIR / "seed.sql")
    canonical_rows = connection.execute(
        f"SELECT {COLUMNS} FROM players ORDER BY id"
    ).fetchall()
    mysql_rows = mysql_reference.execute(
        f"SELECT {COLUMNS} FROM players ORDER BY id"
    ).fetchall()
    sqlite_rows = sqlite_reference.execute(
        f"SELECT {COLUMNS} FROM players ORDER BY id"
    ).fetchall()

    check(mysql_rows == canonical_rows, "MySQL seed matches the SQLite database")
    check(sqlite_rows == canonical_rows, "SQLite seed matches the SQLite database")
    if mysql_rows != canonical_rows:
        for left, right in zip(mysql_rows, canonical_rows):
            if left != right:
                print(f"        MySQL: {left}\n        SQLite: {right}")
                break

    mysql_reference.close()
    sqlite_reference.close()


def validate_known_results(connection: sqlite3.Connection) -> None:
    header("Known results from the book")
    results = {
        "COUNT(*) = 50": (scalar(connection, "SELECT COUNT(*) FROM players"), 50),
        "MAX(wins) = 620": (scalar(connection, "SELECT MAX(wins) FROM players"), 620),
        "MIN(level) = 5": (scalar(connection, "SELECT MIN(level) FROM players"), 5),
    }
    for label, (actual, expected) in results.items():
        check(actual == expected, label, f"got {actual!r}")

    avg_gold = scalar(
        connection, "SELECT AVG(rating) FROM players WHERE rank_title = 'Gold'"
    )
    check(
        abs(float(avg_gold) - 2161.875) < 1e-9,
        "AVG(rating) WHERE rank_title = 'Gold' = 2161.8750",
        str(avg_gold),
    )

    guild_wins = scalar(
        connection,
        "SELECT SUM(wins) FROM players WHERE guild = 'Фениксы Конфлюкса'",
    )
    check(guild_wins == 782, "SUM(wins) WHERE guild = 'Фениксы Конфлюкса' = 782", str(guild_wins))

    distribution = dict(
        connection.execute(
            "SELECT rank_title, COUNT(*) FROM players GROUP BY rank_title"
        ).fetchall()
    )
    check(distribution == EXPECTED_RANKS, "rank distribution matches", str(distribution))


def validate_examples() -> None:
    header("SQL examples")
    examples = load_examples(REPO_ROOT / "examples")
    check(len(examples) == 6, "six curated example files", str(len(examples)))
    for example in examples:
        check(bool(example.title and example.chapter), f"metadata: {example.slug}")

    connection = sqlite3.connect(":memory:")
    connection.executescript((SQLITE_DIR / "schema.sql").read_text(encoding="utf-8"))
    connection.executescript((SQLITE_DIR / "seed.sql").read_text(encoding="utf-8"))
    try:
        for example in examples:
            statements = split_statements(example.sql)
            try:
                for statement in statements:
                    connection.execute(statement).fetchall()
                check(bool(statements), f"executes: {example.slug}", f"{len(statements)} statements")
            except sqlite3.Error as exc:
                check(False, f"executes: {example.slug}", str(exc))
    finally:
        connection.close()


def main() -> int:
    print("SQL Introduction Database — validation")
    print(f"Repository: {REPO_ROOT}")

    validate_files()
    if not CANONICAL_DB.is_file():
        print("\nCannot continue without the SQLite database.")
        return 1

    connection = open_canonical()
    try:
        validate_database(connection)
        validate_known_results(connection)
    finally:
        connection.close()
    validate_examples()

    print(f"\n{checks - len(failures)}/{checks} checks passed")
    if failures:
        print("\nFailures:")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Tests for the educational SQL examples: metadata and executability."""

from __future__ import annotations

TOPIC_KEYS = ("topic", "title", "description", "chapter", "level")
EXAMPLE_KEYS = ("title", "description", "objective", "expected", "level", "chapter")
EXPECTED_SLUGS = [
    "01-select",
    "02-sorting",
    "03-filtering",
    "04-aliases",
    "05-grouping",
    "06-aggregate-functions",
]
EXPECTED_COUNTS = {
    "01-select": 4,
    "02-sorting": 3,
    "03-filtering": 5,
    "04-aliases": 2,
    "05-grouping": 7,
    "06-aggregate-functions": 5,
}


def example_files(repo_root):
    return sorted((repo_root / "examples").glob("*.sql"))


def _comment_metadata(line: str, keys) -> tuple[str, str] | None:
    stripped = line.strip()
    if not stripped.startswith("--") or ":" not in stripped:
        return None
    body = stripped[2:].strip()
    key, value = body.split(":", 1)
    key = key.strip().lower()
    if key not in keys:
        return None
    return key, value.strip()


def parse_topics(sql: str) -> dict[str, str]:
    metadata: dict[str, str] = {}
    for line in sql.splitlines():
        parsed = _comment_metadata(line, TOPIC_KEYS)
        if parsed and parsed[0] not in metadata:
            metadata[parsed[0]] = parsed[1]
    return metadata


def parse_examples(sql: str) -> list[dict[str, str]]:
    """Split a topic file into its example blocks."""
    examples: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    body: list[str] = []

    def flush() -> None:
        if current is not None:
            current["sql"] = "\n".join(body).strip()
            examples.append(current)

    for line in sql.splitlines():
        stripped = line.strip()
        if stripped.startswith("-- example:"):
            flush()
            current = {"id": stripped.split(":", 1)[1].strip()}
            body = []
            continue
        if current is not None:
            parsed = _comment_metadata(line, EXAMPLE_KEYS)
            if parsed and not body:
                current[parsed[0]] = parsed[1]
                continue
            body.append(line)
    flush()
    return examples


def test_examples_are_discovered(repo_root):
    assert [path.stem for path in example_files(repo_root)] == EXPECTED_SLUGS


def test_all_topics_have_required_metadata(repo_root):
    for path in example_files(repo_root):
        metadata = parse_topics(path.read_text(encoding="utf-8"))
        assert metadata.get("topic"), path.name
        assert metadata.get("title"), path.name
        assert metadata.get("description"), path.name
        assert metadata.get("chapter"), path.name
        assert metadata.get("level") in {"beginner", "intermediate"}, path.name


def test_grouping_example_metadata(repo_root):
    sql = (repo_root / "examples" / "05-grouping.sql").read_text(encoding="utf-8")
    metadata = parse_topics(sql)
    assert metadata["topic"] == "Grouping"
    assert metadata["chapter"] == "08-grouping-data"
    assert metadata["level"] == "intermediate"
    assert "HAVING" in metadata["description"]


def test_every_example_has_required_metadata(repo_root):
    for path in example_files(repo_root):
        examples = parse_examples(path.read_text(encoding="utf-8"))
        assert examples, path.name
        for example in examples:
            assert example["id"], path.name
            assert example["title"], example["id"]
            assert example["description"], example["id"]
            assert example["objective"], example["id"]
            assert example["sql"], example["id"]


def test_example_counts_per_topic(repo_root):
    counts = {
        path.stem: len(parse_examples(path.read_text(encoding="utf-8")))
        for path in example_files(repo_root)
    }
    assert counts == EXPECTED_COUNTS
    assert sum(counts.values()) == 26


def test_example_ids_are_unique(repo_root):
    ids: list[str] = []
    for path in example_files(repo_root):
        ids.extend(example["id"] for example in parse_examples(path.read_text(encoding="utf-8")))
    assert len(ids) == len(set(ids))
    assert "select-all-players" in ids


def test_every_example_runs_on_its_own(repo_root, fresh_database):
    for path in example_files(repo_root):
        for example in parse_examples(path.read_text(encoding="utf-8")):
            cursor = fresh_database.execute(example["sql"])
            cursor.fetchall()


def test_examples_are_read_only(repo_root, fresh_database):
    before = fresh_database.execute("SELECT COUNT(*) FROM players").fetchone()[0]
    for path in example_files(repo_root):
        fresh_database.executescript(path.read_text(encoding="utf-8"))
    after = fresh_database.execute("SELECT COUNT(*) FROM players").fetchone()[0]
    assert before == after == 50


def test_examples_readme_lists_every_file(repo_root):
    readme = (repo_root / "examples" / "README.md").read_text(encoding="utf-8")
    for path in example_files(repo_root):
        assert path.name in readme


def test_examples_have_no_application_imports(repo_root):
    for path in example_files(repo_root):
        text = path.read_text(encoding="utf-8")
        assert "sql_intro_sandbox" not in text
        assert "sql_intro_db" not in text

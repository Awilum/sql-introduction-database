-- SQL Introduction Database — SQLite schema
-- Educational database «Players» used by the website sandbox and the
-- SQL Introduction Sandbox (terminal app).
--
-- SQLite has no native column comments: the Russian descriptions from the
-- MySQL schema are documented in docs/data-dictionary.md instead.
--
-- Note: win_rate uses NUMERIC affinity so DECIMAL(5,2) values keep their
-- two-decimal representation; DATE columns are stored as TEXT in ISO-8601.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nickname VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL,
    city VARCHAR(50) NOT NULL,
    country VARCHAR(50) NOT NULL DEFAULT 'Россия',
    level INT NOT NULL,
    rating INT NOT NULL,
    rank_title VARCHAR(50),
    guild VARCHAR(50),
    wins INT NOT NULL DEFAULT 0,
    losses INT NOT NULL DEFAULT 0,
    win_rate DECIMAL(5,2),
    last_login DATE,
    registration_date DATE NOT NULL
);

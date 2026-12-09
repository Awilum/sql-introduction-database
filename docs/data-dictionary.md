# Data dictionary

Educational descriptions of every column in `players`. The wording follows the
SQL Introduction book and the original Russian column comments.

| Column | Meaning | Values in this dataset |
|---|---|---|
| `id` | Unique player identifier, assigned automatically. | 1–50, contiguous |
| `nickname` | In-game nickname, unique in practice. | e.g. `AlphaKnight`, `ThunderStrike`, `Lia` |
| `email` | Contact email, 50 distinct values. | `*@yandex.ru` or `*@mail.ru` |
| `city` | City in Russia. | 44 distinct cities, from Москва to Петропавловск-Камчатский |
| `country` | Country of residence. | Always `Россия` (the default) |
| `level` | Character level. | 5–91 |
| `rating` | Competitive rating. | 500–3600 |
| `rank_title` | Rank / title. | Bronze, Silver, Gold, Platinum, Diamond, Master |
| `guild` | Guild or clan. `NULL` means the player has no guild. | 9 guilds; 13 players have `NULL` |
| `wins` | Number of wins. | 2–620 |
| `losses` | Number of losses. | 8–480 |
| `win_rate` | Winning percentage, stored with two decimals. | 20.00–60.00 |
| `last_login` | Date of the last login. | 2026-06-03 – 2026-06-21 |
| `registration_date` | Account registration date. | 2024-07-01 – 2026-06-01 |

## Ranks

| Rank | Players |
|---|---|
| Gold | 16 |
| Silver | 13 |
| Platinum | 9 |
| Bronze | 8 |
| Diamond | 3 |
| Master | 1 |

## Guilds

| Guild | Players |
|---|---|
| Черные Драконы Нигона | 8 |
| Грифоны Эрафии | 7 |
| Церберы Инферно | 6 |
| Фениксы Конфлюкса | 4 |
| Золотые Единороги Авли | 4 |
| Гидры Таталии | 3 |
| Мантикоры Подземелья | 2 |
| Громовые Птицы Крюлода | 2 |
| Древние Бегемоты | 1 |
| `NULL` (no guild) | 13 |

## Why some values are NULL

`guild`, `rank_title`, `win_rate` and `last_login` are nullable. In the actual
dataset only `guild` uses `NULL`, for players who have not joined a guild. This
is deliberate: it gives learners a real case for `IS NULL`, `IS NOT NULL` and
for the way aggregate functions ignore `NULL` values.

## Checking values

```sql
SELECT MIN(level), MAX(level), MIN(rating), MAX(rating) FROM players;
SELECT rank_title, COUNT(*) FROM players GROUP BY rank_title;
SELECT COUNT(*) FROM players WHERE guild IS NULL;
```

`python scripts/validate_database.py` checks these ranges, the rank
distribution and the aggregate results used in the book.

-- SQL Introduction Database — MySQL schema
-- Educational database «Players» used by the SQL Introduction book and course.
--
-- Usage:
--   mysql -u root -p < schema.sql
--   mysql -u root -p < seed.sql
-- or run full.sql, which contains both files.

CREATE TABLE IF NOT EXISTS players (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'Уникальный ID пользователя',
    nickname VARCHAR(50) NOT NULL COMMENT 'Игровой ник',
    email VARCHAR(100) NOT NULL COMMENT 'Email игрока',
    city VARCHAR(50) NOT NULL COMMENT 'Город России',
    country VARCHAR(50) NOT NULL DEFAULT 'Россия' COMMENT 'Страна',
    level INT NOT NULL COMMENT 'Уровень игрока',
    rating INT NOT NULL COMMENT 'Рейтинг игрока',
    rank_title VARCHAR(50) COMMENT 'Звание/ранг (Bronze, Silver, Gold и т.д.)',
    guild VARCHAR(50) COMMENT 'Гильдия или клан',
    wins INT NOT NULL DEFAULT 0 COMMENT 'Победы',
    losses INT NOT NULL DEFAULT 0 COMMENT 'Поражения',
    win_rate DECIMAL(5,2) COMMENT 'Процент побед',
    last_login DATE COMMENT 'Последний вход',
    registration_date DATE NOT NULL COMMENT 'Дата регистрации'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

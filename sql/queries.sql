-- Список игр с аренами
SELECT g.*, a.name AS arena_name, a.capacity, a.arena_kind
FROM games g
JOIN arenas a ON g.arena_id = a.id
ORDER BY g.start_date DESC;

-- Фильтр по минимальному числу игроков
SELECT g.*, a.name AS arena_name, a.capacity, a.arena_kind
FROM games g
JOIN arenas a ON g.arena_id = a.id
WHERE g.players >= ?
ORDER BY g.start_date DESC
LIMIT ?;

-- Одна игра по slug
SELECT g.*, a.name AS arena_name, a.capacity, a.arena_kind
FROM games g
JOIN arenas a ON g.arena_id = a.id
WHERE g.slug = ?;

-- Список арен
SELECT id, name, capacity, arena_kind FROM arenas ORDER BY name;

-- Статистика: количество игр по режиму (HAVING > 1)
SELECT game_mode, COUNT(*) AS cnt
FROM games
GROUP BY game_mode
HAVING COUNT(*) > 1;

-- Подсчёт игр
SELECT COUNT(*) AS cnt FROM games;

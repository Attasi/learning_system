"""Обёртка над SQLite (папка storage)."""
import sqlite3
from typing import Any, Iterable, List, Optional

СХЕМА = """
CREATE TABLE IF NOT EXISTS parents (
    id            TEXT PRIMARY KEY,
    name          TEXT NOT NULL,
    email         TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL DEFAULT '',
    settings      TEXT NOT NULL DEFAULT '{}'
);
CREATE TABLE IF NOT EXISTS children (
    id         TEXT PRIMARY KEY,
    parent_id  TEXT NOT NULL REFERENCES parents(id),
    name       TEXT NOT NULL,
    age        INTEGER NOT NULL,
    difficulty INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS subjects (
    id          TEXT PRIMARY KEY,
    name        TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS lessons (
    id          TEXT PRIMARY KEY,
    subject_id  TEXT NOT NULL REFERENCES subjects(id),
    title       TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    difficulty  INTEGER NOT NULL DEFAULT 1,
    order_num   INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS tasks (
    id             TEXT PRIMARY KEY,
    lesson_id      TEXT NOT NULL REFERENCES lessons(id),
    question       TEXT NOT NULL,
    task_type      TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    hint           TEXT NOT NULL DEFAULT '',
    options        TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS results (
    id             TEXT PRIMARY KEY,
    child_id       TEXT NOT NULL REFERENCES children(id),
    task_id        TEXT NOT NULL REFERENCES tasks(id),
    lesson_id      TEXT NOT NULL,
    answer         TEXT NOT NULL DEFAULT '',
    is_correct     INTEGER NOT NULL DEFAULT 0,
    created_at     INTEGER NOT NULL,
    attempts_count INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS attempts (
    id             TEXT PRIMARY KEY,
    result_id      TEXT NOT NULL REFERENCES results(id),
    attempt_number INTEGER NOT NULL,
    answer         TEXT NOT NULL DEFAULT '',
    created_at     INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS achievements (
    id          TEXT PRIMARY KEY,
    name        TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    icon        TEXT NOT NULL DEFAULT '',
    condition   TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS child_achievements (
    child_id       TEXT NOT NULL REFERENCES children(id),
    achievement_id TEXT NOT NULL REFERENCES achievements(id),
    PRIMARY KEY (child_id, achievement_id)
);
CREATE TABLE IF NOT EXISTS progress (
    id              TEXT PRIMARY KEY,
    child_id        TEXT NOT NULL UNIQUE REFERENCES children(id),
    lessons_done    INTEGER NOT NULL DEFAULT 0,
    correct_answers INTEGER NOT NULL DEFAULT 0,
    total_time      INTEGER NOT NULL DEFAULT 0,
    updated_at      INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS reports (
    id         TEXT PRIMARY KEY,
    period     TEXT NOT NULL,
    content    TEXT NOT NULL,
    created_at INTEGER NOT NULL
);
"""


class БазаДанных:
    """Тонкая обёртка над sqlite3: все запросы репозиториев идут через неё."""

    def __init__(self, путь: str = ":memory:") -> None:
        self._соединение = sqlite3.connect(путь)
        self._соединение.row_factory = sqlite3.Row
        self._соединение.execute("PRAGMA foreign_keys = ON")

    def инициализироватьСхему(self) -> None:
        self._соединение.executescript(СХЕМА)
        self._соединение.commit()

    def выполнитьСкрипт(self, sql: str) -> None:
        self._соединение.executescript(sql)
        self._соединение.commit()

    def выполнить(self, sql: str, параметры: Iterable[Any] = ()) -> sqlite3.Cursor:
        курсор = self._соединение.execute(sql, tuple(параметры))
        self._соединение.commit()
        return курсор

    def выполнитьМного(self, sql: str, наборы: Iterable[Iterable[Any]]) -> None:
        self._соединение.executemany(sql, [tuple(н) for н in наборы])
        self._соединение.commit()

    def получитьОдин(self, sql: str, параметры: Iterable[Any] = ()) -> Optional[sqlite3.Row]:
        return self._соединение.execute(sql, tuple(параметры)).fetchone()

    def получитьВсе(self, sql: str, параметры: Iterable[Any] = ()) -> List[sqlite3.Row]:
        return self._соединение.execute(sql, tuple(параметры)).fetchall()

    def закрыть(self) -> None:
        self._соединение.close()

"""Направление 1. Модель: данные и репозиторий рекомендаций."""
from dataclasses import dataclass, field
from typing import List

from model.entities import новыйИд, сейчас
from model.repositories import IРепозиторий
from storage.database import БазаДанных


@dataclass
class СтатистикаРебёнка:
    идСтатистики: str
    процентПравильных: float
    среднееВремя: int
    слабыеТемы: List[str] = field(default_factory=list)
    сильныеТемы: List[str] = field(default_factory=list)


@dataclass
class Рекомендация:
    идРекомендации: str
    типРекомендации: str
    целеваяТема: str
    приоритет: int
    датаСоздания: int
    идРебёнка: str = ""


class РепозиторийРекомендаций(IРепозиторий):
    def __init__(self, база: БазаДанных) -> None:
        self._база = база
        база.выполнитьСкрипт("""CREATE TABLE IF NOT EXISTS recommendations (
            id TEXT PRIMARY KEY, child_id TEXT NOT NULL, kind TEXT NOT NULL,
            topic TEXT NOT NULL, priority INTEGER NOT NULL, created_at INTEGER NOT NULL);""")

    @staticmethod
    def _из(с) -> Рекомендация:
        return Рекомендация(с["id"], с["kind"], с["topic"], с["priority"], с["created_at"], с["child_id"])

    def получитьПоИд(self, ид: str):
        с = self._база.получитьОдин("SELECT * FROM recommendations WHERE id=?", (ид,))
        return self._из(с) if с else None

    def сохранить(self, объект: Рекомендация) -> None:
        self._база.выполнить(
            "INSERT OR REPLACE INTO recommendations (id, child_id, kind, topic, priority, created_at) VALUES (?,?,?,?,?,?)",
            (объект.идРекомендации, объект.идРебёнка, объект.типРекомендации, объект.целеваяТема,
             объект.приоритет, объект.датаСоздания))

    def удалить(self, ид: str) -> None:
        self._база.выполнить("DELETE FROM recommendations WHERE id=?", (ид,))

    def получитьРекомендацииРебёнка(self, идРебёнка: str) -> List[Рекомендация]:
        return [self._из(с) for с in self._база.получитьВсе(
            "SELECT * FROM recommendations WHERE child_id=? ORDER BY priority DESC", (идРебёнка,))]

    def сохранитьРекомендацию(self, рекомендация: Рекомендация) -> None:
        self.сохранить(рекомендация)

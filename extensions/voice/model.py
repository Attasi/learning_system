from dataclasses import dataclass
from typing import List

from model.repositories import IРепозиторий
from storage.database import БазаДанных


@dataclass
class ГолосоваяНастройка:
    идНастройки: str
    язык: str
    громкость: float
    включена: bool


@dataclass
class ГолосовойОтвет:
    идОтвета: str
    распознанныйТекст: str
    уверенность: float
    датаВремя: int
    идРебёнка: str = ""


class РепозиторийГолосовыхОтветов(IРепозиторий):
    def __init__(self, база: БазаДанных) -> None:
        self._база = база
        база.выполнитьСкрипт("""CREATE TABLE IF NOT EXISTS voice_answers (
            id TEXT PRIMARY KEY, child_id TEXT NOT NULL DEFAULT '', text TEXT NOT NULL,
            confidence REAL NOT NULL, created_at INTEGER NOT NULL);""")

    def получитьПоИд(self, ид: str):
        с = self._база.получитьОдин("SELECT * FROM voice_answers WHERE id=?", (ид,))
        return ГолосовойОтвет(с["id"], с["text"], с["confidence"], с["created_at"], с["child_id"]) if с else None

    def сохранить(self, объект: ГолосовойОтвет) -> None:
        self._база.выполнить("INSERT OR REPLACE INTO voice_answers VALUES (?,?,?,?,?)",
                             (объект.идОтвета, объект.идРебёнка, объект.распознанныйТекст, объект.уверенность, объект.датаВремя))

    def удалить(self, ид: str) -> None:
        self._база.выполнить("DELETE FROM voice_answers WHERE id=?", (ид,))

    def сохранитьОтвет(self, ответ: ГолосовойОтвет) -> None:
        self.сохранить(ответ)

    def получитьОтветыРебёнка(self, идРебёнка: str) -> List[ГолосовойОтвет]:
        return [ГолосовойОтвет(с["id"], с["text"], с["confidence"], с["created_at"], с["child_id"])
                for с in self._база.получитьВсе("SELECT * FROM voice_answers WHERE child_id=? ORDER BY created_at", (идРебёнка,))]

from dataclasses import dataclass
from typing import Optional

from model.repositories import IРепозиторий
from storage.database import БазаДанных


@dataclass
class НастройкиДоступности:
    идНастройки: str
    размерШрифта: int
    высокийКонтраст: bool
    озвучкаИнтерфейса: bool
    упрощениеЗаданий: bool
    режимВвода: str
    идРебёнка: str = ""


@dataclass
class УпрощённоеЗадание:
    идУпрощённогоЗадания: str
    исходноеЗадание: str
    упрощённыйВопрос: str
    упрощённаяПодсказка: str


class РепозиторийНастроек(IРепозиторий):
    def __init__(self, база: БазаДанных) -> None:
        self._база = база
        база.выполнитьСкрипт("""CREATE TABLE IF NOT EXISTS accessibility_settings (
            id TEXT PRIMARY KEY, child_id TEXT NOT NULL UNIQUE, font_size INTEGER, high_contrast INTEGER,
            voice_ui INTEGER, simplify INTEGER, input_mode TEXT);""")

    @staticmethod
    def _из(с) -> НастройкиДоступности:
        return НастройкиДоступности(с["id"], с["font_size"], bool(с["high_contrast"]), bool(с["voice_ui"]),
                                    bool(с["simplify"]), с["input_mode"], с["child_id"])

    def получитьПоИд(self, ид: str) -> Optional[НастройкиДоступности]:
        с = self._база.получитьОдин("SELECT * FROM accessibility_settings WHERE id=?", (ид,))
        return self._из(с) if с else None

    def сохранить(self, о: НастройкиДоступности) -> None:
        self._база.выполнить(
            "INSERT INTO accessibility_settings VALUES (?,?,?,?,?,?,?) ON CONFLICT(child_id) DO UPDATE SET "
            "font_size=excluded.font_size, high_contrast=excluded.high_contrast, voice_ui=excluded.voice_ui, "
            "simplify=excluded.simplify, input_mode=excluded.input_mode",
            (о.идНастройки, о.идРебёнка, о.размерШрифта, int(о.высокийКонтраст), int(о.озвучкаИнтерфейса),
             int(о.упрощениеЗаданий), о.режимВвода))

    def удалить(self, ид: str) -> None:
        self._база.выполнить("DELETE FROM accessibility_settings WHERE id=?", (ид,))

    def получитьНастройки(self, идРебёнка: str) -> Optional[НастройкиДоступности]:
        с = self._база.получитьОдин("SELECT * FROM accessibility_settings WHERE child_id=?", (идРебёнка,))
        return self._из(с) if с else None

    def сохранитьНастройки(self, настройки: НастройкиДоступности) -> None:
        self.сохранить(настройки)

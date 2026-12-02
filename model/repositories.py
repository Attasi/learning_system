"""Интерфейс IРепозиторий и девять репозиториев на SQLite."""
from abc import ABC, abstractmethod
from typing import Any, List, Optional

from model.entities import (Достижение, Задание, Попытка, Предмет, Прогресс, Ребёнок, Родитель,
                            Результат, Урок, Отчёт)
from storage.database import БазаДанных


class IРепозиторий(ABC):
    @abstractmethod
    def получитьПоИд(self, ид: str) -> Any: ...

    @abstractmethod
    def сохранить(self, объект: Any) -> None: ...

    @abstractmethod
    def удалить(self, ид: str) -> None: ...


class _РепозиторийSQLite(IРепозиторий):
    """Общая часть: CRUD по таблице. _поля — пары (атрибут, колонка); первая пара — ключ."""
    _таблица: str = ""
    _класс: type = object
    _поля: tuple = ()

    def __init__(self, база: БазаДанных) -> None:
        self._база = база

    def _изСтроки(self, строка) -> Any:
        return self._класс(**{а: строка[к] for а, к in self._поля})

    def получитьПоИд(self, ид: str) -> Optional[Any]:
        ключ = self._поля[0][1]
        строка = self._база.получитьОдин(f"SELECT * FROM {self._таблица} WHERE {ключ} = ?", (ид,))
        return None if строка is None else self._изСтроки(строка)

    def сохранить(self, объект: Any) -> None:
        колонки = [к for _, к in self._поля]
        ключ = колонки[0]
        обновление = ", ".join(f"{к}=excluded.{к}" for к in колонки[1:])
        sql = (f"INSERT INTO {self._таблица} ({', '.join(колонки)}) VALUES ({', '.join('?' * len(колонки))}) "
               f"ON CONFLICT({ключ}) DO UPDATE SET {обновление}")
        self._база.выполнить(sql, [getattr(объект, а) for а, _ in self._поля])

    def удалить(self, ид: str) -> None:
        self._база.выполнить(f"DELETE FROM {self._таблица} WHERE {self._поля[0][1]} = ?", (ид,))

    def _список(self, условие: str, параметры=(), порядок: str = "") -> List[Any]:
        sql = f"SELECT * FROM {self._таблица} {условие} {порядок}"
        return [self._изСтроки(с) for с in self._база.получитьВсе(sql, параметры)]


class РепозиторийРодителей(_РепозиторийSQLite):
    _таблица = "parents"
    _класс = Родитель
    _поля = (("идПользователя", "id"), ("имя", "name"), ("email", "email"), ("настройки", "settings"))

    def получитьРодителя(self, ид: str) -> Optional[Родитель]:
        return self.получитьПоИд(ид)

    def сохранитьРодителя(self, родитель: Родитель, хэшПароля: Optional[str] = None) -> None:
        if хэшПароля is not None:
            self._база.выполнить(
                "INSERT INTO parents (id, name, email, password_hash, settings) VALUES (?,?,?,?,?) "
                "ON CONFLICT(id) DO UPDATE SET name=excluded.name, email=excluded.email, "
                "password_hash=excluded.password_hash, settings=excluded.settings",
                (родитель.идПользователя, родитель.имя, родитель.email, хэшПароля, родитель.настройки))
        else:
            self.сохранить(родитель)

    def получитьПоEmail(self, email: str) -> Optional[Родитель]:
        строка = self._база.получитьОдин("SELECT * FROM parents WHERE lower(email) = lower(?)", (email,))
        return None if строка is None else self._изСтроки(строка)

    def получитьХэшПароля(self, ид: str) -> str:
        строка = self._база.получитьОдин("SELECT password_hash FROM parents WHERE id = ?", (ид,))
        return "" if строка is None else строка["password_hash"]


class РепозиторийДетей(_РепозиторийSQLite):
    _таблица = "children"
    _класс = Ребёнок
    _поля = (("идПользователя", "id"), ("идРодителя", "parent_id"), ("имя", "name"),
             ("возраст", "age"), ("уровеньСложности", "difficulty"))

    def получитьРебёнка(self, ид: str) -> Optional[Ребёнок]:
        return self.получитьПоИд(ид)

    def получитьДетейРодителя(self, идРодителя: str) -> List[Ребёнок]:
        return self._список("WHERE parent_id = ?", (идРодителя,), "ORDER BY name")

    def получитьВсехДетей(self) -> List[Ребёнок]:
        return self._список("", (), "ORDER BY name")

    def сохранитьРебёнка(self, ребёнок: Ребёнок) -> None:
        self.сохранить(ребёнок)


class РепозиторийПредметов(_РепозиторийSQLite):
    _таблица = "subjects"
    _класс = Предмет
    _поля = (("идПредмета", "id"), ("название", "name"), ("описание", "description"))

    def получитьВсеПредметы(self) -> List[Предмет]:
        return self._список("", (), "ORDER BY rowid")


class РепозиторийУроков(_РепозиторийSQLite):
    _таблица = "lessons"
    _класс = Урок
    _поля = (("идУрока", "id"), ("идПредмета", "subject_id"), ("название", "title"),
             ("описание", "description"), ("уровеньСложности", "difficulty"), ("порядковыйНомер", "order_num"))

    def получитьУрокиПредмета(self, идПредмета: str) -> List[Урок]:
        return self._список("WHERE subject_id = ?", (идПредмета,), "ORDER BY order_num")

    def получитьУрок(self, идУрока: str) -> Optional[Урок]:
        return self.получитьПоИд(идУрока)


class РепозиторийЗаданий(_РепозиторийSQLite):
    _таблица = "tasks"
    _класс = Задание
    _поля = (("идЗадания", "id"), ("идУрока", "lesson_id"), ("вопрос", "question"), ("типЗадания", "task_type"),
             ("правильныйОтвет", "correct_answer"), ("подсказка", "hint"), ("варианты", "options"))

    def получитьЗаданияУрока(self, идУрока: str) -> List[Задание]:
        return self._список("WHERE lesson_id = ?", (идУрока,), "ORDER BY rowid")

    def получитьЗадание(self, идЗадания: str) -> Optional[Задание]:
        return self.получитьПоИд(идЗадания)


class РепозиторийРезультатов(_РепозиторийSQLite):
    _таблица = "results"
    _класс = Результат
    _поля = (("идРезультата", "id"), ("идРебёнка", "child_id"), ("идЗадания", "task_id"), ("идУрока", "lesson_id"),
             ("ответРебёнка", "answer"), ("правильность", "is_correct"), ("датаВремя", "created_at"),
             ("количествоПопыток", "attempts_count"))

    def _изСтроки(self, строка) -> Результат:
        р = super()._изСтроки(строка)
        р.правильность = bool(р.правильность)
        р.попытки = [Попытка(с["id"], с["attempt_number"], с["answer"], с["created_at"]) for с in
                     self._база.получитьВсе("SELECT * FROM attempts WHERE result_id = ? ORDER BY attempt_number",
                                            (р.идРезультата,))]
        return р

    def сохранить(self, объект: Результат) -> None:
        super().сохранить(объект)
        self._база.выполнить("DELETE FROM attempts WHERE result_id = ?", (объект.идРезультата,))
        self._база.выполнитьМного(
            "INSERT INTO attempts (id, result_id, attempt_number, answer, created_at) VALUES (?,?,?,?,?)",
            [(п.идПопытки, объект.идРезультата, п.номерПопытки, п.ответ, п.датаВремя) for п in объект.попытки])

    def удалить(self, ид: str) -> None:
        self._база.выполнить("DELETE FROM attempts WHERE result_id = ?", (ид,))
        super().удалить(ид)

    def получитьРезультатыРебёнка(self, идРебёнка: str) -> List[Результат]:
        return self._список("WHERE child_id = ?", (идРебёнка,), "ORDER BY created_at")

    def сохранитьРезультат(self, результат: Результат) -> None:
        self.сохранить(результат)

    def удалитьРезультатыУрока(self, идРебёнка: str, идУрока: str) -> None:
        for р in self._список("WHERE child_id = ? AND lesson_id = ?", (идРебёнка, идУрока)):
            self.удалить(р.идРезультата)


class РепозиторийПрогресса(_РепозиторийSQLite):
    _таблица = "progress"
    _класс = Прогресс
    _поля = (("идПрогресса", "id"), ("идРебёнка", "child_id"), ("пройденоУроков", "lessons_done"),
             ("правильныхОтветов", "correct_answers"), ("общееВремя", "total_time"), ("датаОбновления", "updated_at"))

    def получитьПрогресс(self, идРебёнка: str) -> Optional[Прогресс]:
        строка = self._база.получитьОдин("SELECT * FROM progress WHERE child_id = ?", (идРебёнка,))
        return None if строка is None else self._изСтроки(строка)

    def сохранитьПрогресс(self, прогресс: Прогресс) -> None:
        self.сохранить(прогресс)


class РепозиторийДостижений(_РепозиторийSQLite):
    _таблица = "achievements"
    _класс = Достижение
    _поля = (("идДостижения", "id"), ("название", "name"), ("описание", "description"),
             ("иконка", "icon"), ("условие", "condition"))

    def получитьВсеДостижения(self) -> List[Достижение]:
        return self._список("", (), "ORDER BY rowid")

    def получитьДостиженияРебёнка(self, идРебёнка: str) -> List[Достижение]:
        строки = self._база.получитьВсе(
            "SELECT a.* FROM achievements a JOIN child_achievements ca ON ca.achievement_id = a.id "
            "WHERE ca.child_id = ? ORDER BY a.rowid", (идРебёнка,))
        return [self._изСтроки(с) for с in строки]

    def сохранитьДостижение(self, достижение: Достижение, идРебёнка: Optional[str] = None) -> None:
        self.сохранить(достижение)
        if идРебёнка:
            self._база.выполнить("INSERT OR IGNORE INTO child_achievements (child_id, achievement_id) VALUES (?,?)",
                                 (идРебёнка, достижение.идДостижения))


class РепозиторийОтчётов(_РепозиторийSQLite):
    _таблица = "reports"
    _класс = Отчёт
    _поля = (("идОтчёта", "id"), ("период", "period"), ("содержание", "content"), ("датаФормирования", "created_at"))

    def получитьОтчёты(self, период: str) -> List[Отчёт]:
        return self._список("WHERE period = ?", (период,), "ORDER BY created_at")

    def получитьВсеОтчёты(self) -> List[Отчёт]:
        return self._список("", (), "ORDER BY created_at")

    def создатьОтчёт(self, отчёт: Отчёт) -> None:
        self.сохранить(отчёт)

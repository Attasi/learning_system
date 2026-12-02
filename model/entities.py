"""Пакет «Модель»: классы данных и пользователи."""
import time
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List


def сейчас() -> int:
    """Текущее время в миллисекундах (тип Long из диаграммы)."""
    return int(time.time() * 1000)


def новыйИд(префикс: str = "") -> str:
    return f"{префикс}{uuid.uuid4().hex[:10]}"


# ---------- пользователи ----------

@dataclass
class Пользователь(ABC):
    идПользователя: str
    имя: str
    email: str = ""

    @abstractmethod
    def получитьРоль(self) -> str:
        ...


@dataclass
class Родитель(Пользователь):
    настройки: str = "{}"
    дети: List["Ребёнок"] = field(default_factory=list)  # ассоциация 1..*

    def получитьРоль(self) -> str:
        return "родитель"


@dataclass
class Ребёнок(Пользователь):
    возраст: int = 7
    уровеньСложности: int = 1
    идРодителя: str = ""  # внешний ключ таблицы children

    def получитьРоль(self) -> str:
        return "ребёнок"


# ---------- классы данных (<<data>>) ----------

@dataclass
class Предмет:
    идПредмета: str
    название: str
    описание: str = ""


@dataclass
class Урок:
    идУрока: str
    название: str
    описание: str
    уровеньСложности: int
    порядковыйНомер: int
    идПредмета: str = ""


@dataclass
class Задание:
    идЗадания: str
    вопрос: str
    типЗадания: str
    правильныйОтвет: str
    подсказка: str
    идУрока: str = ""
    варианты: str = ""  # варианты ответа через запятую (для «выбор варианта»)


@dataclass
class Попытка:
    идПопытки: str
    номерПопытки: int
    ответ: str
    датаВремя: int


@dataclass
class Результат:
    идРезультата: str
    ответРебёнка: str
    правильность: bool
    датаВремя: int
    количествоПопыток: int
    идРебёнка: str = ""
    идЗадания: str = ""
    идУрока: str = ""
    попытки: List[Попытка] = field(default_factory=list)


@dataclass
class Прогресс:
    идПрогресса: str
    пройденоУроков: int
    правильныхОтветов: int
    общееВремя: int
    датаОбновления: int
    идРебёнка: str = ""


@dataclass
class Достижение:
    идДостижения: str
    название: str
    описание: str
    иконка: str
    условие: str


@dataclass
class Отчёт:
    идОтчёта: str
    период: str
    содержание: str
    датаФормирования: int


@dataclass
class Экран:
    идЭкрана: str
    название: str
    типЭкрана: str

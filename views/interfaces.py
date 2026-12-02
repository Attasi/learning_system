"""Пакет «Представление»: интерфейсы (без привязки к библиотеке UI)."""
from abc import ABC, abstractmethod
from typing import Any, List

from model.entities import Достижение, Задание, Отчёт, Предмет, Прогресс, Урок


class IПредставление(ABC):
    @abstractmethod
    def отобразить(self, данные: Any) -> None: ...

    @abstractmethod
    def обновить(self, данные: Any) -> None: ...


class IПредставлениеМеню(IПредставление):
    @abstractmethod
    def показатьГлавноеМеню(self) -> None: ...

    @abstractmethod
    def показатьСписокПредметов(self, предметы: List[Предмет]) -> None: ...

    @abstractmethod
    def показатьСписокУроков(self, уроки: List[Урок]) -> None: ...


class IПредставлениеУрока(IПредставление):
    @abstractmethod
    def показатьЗадание(self, задание: Задание) -> None: ...

    @abstractmethod
    def показатьПодсказку(self, подсказка: str) -> None: ...

    @abstractmethod
    def показатьРезультат(self, верно: bool) -> None: ...

    @abstractmethod
    def показатьИтоговыйЭкран(self, отчёт: Отчёт) -> None: ...


class IПредставлениеПрогресса(IПредставление):
    @abstractmethod
    def показатьПрогресс(self, прогресс: Прогресс) -> None: ...

    @abstractmethod
    def показатьДостижения(self, достижения: List[Достижение]) -> None: ...

    @abstractmethod
    def выделитьНовыеДостижения(self, достижения: List[Достижение]) -> None: ...


class IПредставлениеРодителя(IПредставление):
    @abstractmethod
    def показатьСтатистикуРебёнка(self, статистика: Прогресс) -> None: ...

    @abstractmethod
    def показатьОтчёт(self, отчёт: Отчёт) -> None: ...

    @abstractmethod
    def экспортироватьОтчёт(self, отчёт: Отчёт, формат: str) -> None: ...

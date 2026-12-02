from abc import ABC, abstractmethod
from typing import List

from extensions.ai.model import СтатистикаРебёнка
from model.entities import Задание


class IАдаптивнаяСтратегия(ABC):
    @abstractmethod
    def выбратьСледующееЗадание(self, доступные: List[Задание], статистика: СтатистикаРебёнка) -> Задание: ...

    @abstractmethod
    def получитьНазвание(self) -> str: ...


def _по_сложности(задания: List[Задание]) -> List[Задание]:
    return sorted(задания, key=lambda з: (len(з.вопрос), з.идЗадания))


class СтратегияЛёгкая(IАдаптивнаяСтратегия):
    def выбратьСледующееЗадание(self, доступные, статистика):
        return _по_сложности(доступные)[0]

    def получитьНазвание(self) -> str: return "Лёгкая"


class СтратегияСредняя(IАдаптивнаяСтратегия):
    def выбратьСледующееЗадание(self, доступные, статистика):
        return _по_сложности(доступные)[len(доступные) // 2]

    def получитьНазвание(self) -> str: return "Средняя"


class СтратегияСложная(IАдаптивнаяСтратегия):
    def выбратьСледующееЗадание(self, доступные, статистика):
        return _по_сложности(доступные)[-1]

    def получитьНазвание(self) -> str: return "Сложная"

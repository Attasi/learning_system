"""Наблюдаемый контроллер: связь «уведомляет» с IПредставление."""
from typing import Any, List


class Наблюдаемый:
    def __init__(self) -> None:
        self._представления: List[Any] = []

    def подписать(self, представление: Any) -> None:
        if представление not in self._представления:
            self._представления.append(представление)

    def отписать(self, представление: Any) -> None:
        if представление in self._представления:
            self._представления.remove(представление)

    def _уведомить(self, данные: Any) -> None:
        for п in list(self._представления):
            п.обновить(данные)

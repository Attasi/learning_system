"""Паттерн Strategy: способы проверки ответа."""
from abc import ABC, abstractmethod


class IСтратегияПроверки(ABC):
    @abstractmethod
    def проверить(self, ответ: str, правильныйОтвет: str) -> bool: ...


class СтратегияТочногоСравнения(IСтратегияПроверки):
    def проверить(self, ответ: str, правильныйОтвет: str) -> bool:
        return ответ == правильныйОтвет


class СтратегияБезУчётаРегистра(IСтратегияПроверки):
    def проверить(self, ответ: str, правильныйОтвет: str) -> bool:
        return ответ.strip().casefold() == правильныйОтвет.strip().casefold()


class СтратегияЧисленногоСравнения(IСтратегияПроверки):
    def проверить(self, ответ: str, правильныйОтвет: str) -> bool:
        try:
            return float(ответ.strip().replace(",", ".")) == float(правильныйОтвет.strip().replace(",", "."))
        except ValueError:
            return False

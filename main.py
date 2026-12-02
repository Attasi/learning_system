"""Точка входа: python main.py"""
import sys
from typing import List

from configurator import КонфигураторСистемы
from infrastructure.container import КонтейнерЗависимостей
from views.screens import ЗАГРУЗКА


class ПриложениеСистемыОбучения:  # <<application>>
    def __init__(self, путьБД: str = "learning.db") -> None:
        self._путьБД = путьБД
        self._qt = None
        self.контейнер = КонтейнерЗависимостей()
        self.конфигуратор: КонфигураторСистемы = None
        self.контроллеры: List = []
        self.представления: List = []

    @staticmethod
    def main(args: List[str]) -> int:
        приложение = ПриложениеСистемыОбучения()
        приложение.инициализироватьСистему(args)
        return приложение.запуститьПриложение()

    def инициализироватьСистему(self, args: List[str] = None) -> None:
        from PyQt5.QtWidgets import QApplication
        self._qt = QApplication.instance() or QApplication(args if args is not None else sys.argv)
        self.конфигуратор = КонфигураторСистемы(self._путьБД)
        self.конфигуратор.настроитьЗависимости(self.контейнер)
        репозитории = self.конфигуратор.создатьРепозитории()
        self.контроллеры = self.конфигуратор.создатьКонтроллеры(репозитории)
        self.представления = self.конфигуратор.создатьПредставления(self.контроллеры)
        self.конфигуратор.связатьКомпоненты()

    def запуститьПриложение(self) -> int:
        окно = self.конфигуратор.окно
        окно.show()
        окно.перейти(ЗАГРУЗКА)
        код = self._qt.exec_()
        self.остановитьПриложение()
        return код

    def остановитьПриложение(self) -> None:
        if self.конфигуратор and self.конфигуратор.база:
            self.конфигуратор.база.закрыть()
            self.конфигуратор.база = None


if __name__ == "__main__":
    sys.exit(ПриложениеСистемыОбучения.main(sys.argv))

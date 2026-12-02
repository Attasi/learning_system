"""Состояние пользовательского интерфейса (кто вошёл, что выбрано)."""
from typing import List, Optional

from model.entities import Задание, Предмет, Ребёнок, Родитель, Урок


class Сессия:
    def __init__(self) -> None:
        self.родитель: Optional[Родитель] = None
        self.ребёнок: Optional[Ребёнок] = None       # профиль, который занимается
        self.выбранныйРебёнок: Optional[Ребёнок] = None  # ребёнок, чью статистику смотрит родитель
        self.предмет: Optional[Предмет] = None
        self.уроки: List[Урок] = []
        self.урок: Optional[Урок] = None
        self.задания: List[Задание] = []
        self.индекс: int = 0
        self.последнийВерно: bool = False
        self.отчёт = None
        self.новыеДостижения = []

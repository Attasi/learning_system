from abc import abstractmethod
from typing import Any, Callable, Dict, List

from views.interfaces import IПредставление


class БазовоеПредставление(IПредставление):
    """Абстрактная основа: выбирает обработчик экрана по данным["экран"]."""

    def __init__(self, окно: Any, сессия: Any, идПредставления: str = "") -> None:
        self.идПредставления = идПредставления or type(self).__name__
        self._окно = окно
        self._сессия = сессия
        self.последниеДанные: Any = None

    @abstractmethod
    def _таблицаЭкранов(self) -> Dict[str, Callable[[dict], None]]:
        """Соответствие идЭкрана -> метод, строящий экран."""

    def получитьЭкраны(self) -> List[str]:
        return list(self._таблицаЭкранов().keys())

    def отобразить(self, данные: Any) -> None:
        обработчик = self._таблицаЭкранов().get(данные.get("экран"))
        if обработчик is None:
            raise KeyError(f"Экран {данные.get('экран')} не поддерживается {self.идПредставления}")
        обработчик(данные)

    def обновить(self, данные: Any) -> None:
        # Контроллеры уведомляют представление об изменениях; экраны перерисовываются при переходе.
        self.последниеДанные = данные

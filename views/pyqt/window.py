"""Главное окно (<<UI>>): хранит стек экранов и маршрутизирует переходы."""
import traceback
from typing import Any, Dict, Optional

from PyQt5.QtWidgets import QMainWindow, QStackedWidget, QWidget

from views.pyqt.widgets import СТИЛЬ
from views.screens import ЭКРАНЫ, ОШИБКА


class ГлавноеОкно(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Интерактивная система для детского обучения")
        self.resize(980, 720)
        self.setStyleSheet(СТИЛЬ)
        self._стек = QStackedWidget()
        self.setCentralWidget(self._стек)
        self._представления: Dict[str, Any] = {}
        self._описания = {э.идЭкрана: э for э in ЭКРАНЫ}
        self.текущийЭкран: Optional[str] = None

    def зарегистрировать(self, идЭкрана: str, представление: Any) -> None:
        self._представления[идЭкрана] = представление

    def перейти(self, идЭкрана: str, данные: Optional[dict] = None) -> None:
        представление = self._представления.get(идЭкрана)
        if представление is None:
            raise KeyError(f"Экран {идЭкрана} не зарегистрирован")
        аргументы = dict(данные or {})
        аргументы["экран"] = идЭкрана
        try:
            self.текущийЭкран = идЭкрана
            представление.отобразить(аргументы)
        except Exception as ошибка:  # любой сбой -> экран ошибки (по диаграмме состояний)
            if идЭкрана == ОШИБКА:
                raise
            traceback.print_exc()
            self.перейти(ОШИБКА, {"сообщение": str(ошибка) or "Что-то пошло не так"})

    def показатьСтраницу(self, страница: QWidget) -> None:
        старая = self._стек.currentWidget()
        self._стек.addWidget(страница)
        self._стек.setCurrentWidget(страница)
        if старая is not None:
            self._стек.removeWidget(старая)
            старая.deleteLater()
        описание = self._описания.get(self.текущийЭкран)
        self.setWindowTitle("Интерактивная система для детского обучения"
                            + (f" — {описание.название}" if описание else ""))

"""Общие виджеты и стиль (по макетам: розовая шапка, белая карточка)."""
from typing import Callable, Optional

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QFrame, QHBoxLayout, QLabel, QProgressBar, QPushButton, QVBoxLayout, QWidget)

СТИЛЬ = """
QMainWindow, QWidget#page { background: #fdeff4; }
QFrame#card { background: white; border-radius: 18px; }
QFrame#header {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1, stop:0 #d96a9b, stop:1 #f09cbc);
    border-top-left-radius: 18px; border-top-right-radius: 18px;
}
QLabel#headerTitle { color: white; font-size: 22px; font-weight: bold; }
QLabel#chip { color: white; background: rgba(255,255,255,0.35); border-radius: 12px; padding: 4px 14px; font-size: 14px; }
QLabel#h1 { font-size: 26px; font-weight: bold; color: #2b2b2b; }
QLabel#muted { color: #8a8a8a; font-size: 14px; }
QLabel#big { font-size: 34px; color: #000; }
QLabel#accent { font-size: 28px; font-weight: bold; color: #d96a9b; }
QLabel#text { font-size: 16px; color: #333; }
QLabel#stat { font-size: 28px; font-weight: bold; color: #2b2b2b; }
QFrame#tile { background: #fdf1f5; border: 2px solid #f6d3e0; border-radius: 14px; }
QFrame#tile:hover { border-color: #d96a9b; }
QFrame#tileOff { background: #f3f3f3; border: 2px solid #e5e5e5; border-radius: 14px; }
QFrame#panel { background: #fdf1f5; border-radius: 14px; }
QFrame#ok { background: #e8f5e9; border-radius: 14px; }
QFrame#bad { background: #fce8e6; border-radius: 14px; }
QFrame#medal { background: #fff3cd; border: 2px dashed #f5c518; border-radius: 12px; }
QLabel#badge_done { background: #d4f5d9; color: #2e7d32; border-radius: 10px; padding: 2px 12px; }
QLabel#badge_open { background: #ffe0b2; color: #e65100; border-radius: 10px; padding: 2px 12px; }
QLabel#badge_lock { background: #e0e0e0; color: #888; border-radius: 10px; padding: 2px 12px; }
QPushButton#primary { background: #d96a9b; color: white; font-weight: bold; font-size: 15px; border: none; border-radius: 10px; padding: 10px 22px; }
QPushButton#primary:hover { background: #c4578a; }
QPushButton#secondary { background: #f6d3e0; color: #b03a6b; font-weight: bold; font-size: 15px; border: none; border-radius: 10px; padding: 10px 22px; }
QPushButton#secondary:hover { background: #f1bdd2; }
QPushButton#option { background: white; color: #d96a9b; font-weight: bold; font-size: 22px; border: 2px solid #d96a9b; border-radius: 12px; min-width: 70px; min-height: 60px; }
QPushButton#option:hover { background: #fdf1f5; }
QLineEdit, QComboBox, QSpinBox { background: white; border: 2px solid #f6d3e0; border-radius: 10px; padding: 8px; font-size: 16px; min-height: 24px; }
QProgressBar { background: #f6d3e0; border: none; border-radius: 4px; max-height: 8px; }
QProgressBar::chunk { background: #d96a9b; border-radius: 4px; }
"""


def метка(текст: str, имя: str = "text", центр: bool = False, перенос: bool = True) -> QLabel:
    м = QLabel(текст)
    м.setObjectName(имя)
    м.setWordWrap(перенос)
    if центр:
        м.setAlignment(Qt.AlignCenter)
    return м


def кнопка(текст: str, действие: Callable[[], None], основная: bool = True) -> QPushButton:
    к = QPushButton(текст)
    к.setObjectName("primary" if основная else "secondary")
    к.setCursor(Qt.PointingHandCursor)
    к.clicked.connect(lambda _=False: действие())
    return к


def строкаКнопок(*кнопки: QPushButton) -> QHBoxLayout:
    р = QHBoxLayout()
    р.addStretch(1)
    for к in кнопки:
        р.addWidget(к)
    return р


def полоса(процент: int) -> QProgressBar:
    п = QProgressBar()
    п.setRange(0, 100)
    п.setValue(max(0, min(100, int(процент))))
    п.setTextVisible(False)
    return п


class Карточка(QFrame):
    """Кликабельная плитка (предмет, урок, профиль)."""

    def __init__(self, действие: Optional[Callable[[], None]] = None, включена: bool = True,
                 горизонтальная: bool = False) -> None:
        super().__init__()
        self.setObjectName("tile" if включена else "tileOff")
        self._действие = действие if включена else None
        if self._действие:
            self.setCursor(Qt.PointingHandCursor)
        self.раскладка = QHBoxLayout(self) if горизонтальная else QVBoxLayout(self)
        self.раскладка.setContentsMargins(18, 14, 18, 14)

    def добавить(self, виджет) -> None:
        if isinstance(виджет, QLabel):
            виджет.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.раскладка.addWidget(виджет)

    def mousePressEvent(self, событие) -> None:
        if self._действие:
            self._действие()
        else:
            super().mousePressEvent(событие)


class Страница(QWidget):
    """Шаблон экрана: шапка с заголовком (и «чипом») + белое тело."""

    def __init__(self, заголовок: str, чип: str = "") -> None:
        super().__init__()
        self.setObjectName("page")
        корень = QVBoxLayout(self)
        корень.setContentsMargins(24, 24, 24, 24)
        карта = QFrame()
        карта.setObjectName("card")
        внутри = QVBoxLayout(карта)
        внутри.setContentsMargins(0, 0, 0, 0)
        внутри.setSpacing(0)
        шапка = QFrame()
        шапка.setObjectName("header")
        строка = QHBoxLayout(шапка)
        строка.setContentsMargins(28, 18, 28, 18)
        строка.addWidget(метка(заголовок, "headerTitle", перенос=False))
        строка.addStretch(1)
        if чип:
            строка.addWidget(метка(чип, "chip", перенос=False))
        тело = QFrame()
        self.тело = QVBoxLayout(тело)
        self.тело.setContentsMargins(32, 24, 32, 24)
        self.тело.setSpacing(12)
        внутри.addWidget(шапка)
        внутри.addWidget(тело, 1)
        корень.addWidget(карта)

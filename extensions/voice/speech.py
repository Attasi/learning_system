"""Распознавание и синтез речи. Внешние библиотеки подключаются лениво и необязательны."""
from abc import ABC, abstractmethod

from extensions.voice.model import ГолосовойОтвет
from model.entities import новыйИд, сейчас


class IРаспознавательРечи(ABC):
    @abstractmethod
    def распознать(self, аудио: bytes) -> ГолосовойОтвет: ...

    @abstractmethod
    def доступен(self) -> bool: ...

    @abstractmethod
    def получитьНазвание(self) -> str: ...


def _модуль(имя: str):
    try:
        return __import__(имя)
    except ImportError:
        return None


class _РаспознавательSR(IРаспознавательРечи):
    _офлайн = False
    _название = ""

    def доступен(self) -> bool:
        return _модуль("speech_recognition") is not None

    def получитьНазвание(self) -> str:
        return self._название

    def распознать(self, аудио: bytes) -> ГолосовойОтвет:
        sr = _модуль("speech_recognition")
        if sr is None:
            raise RuntimeError("Библиотека SpeechRecognition не установлена")
        import io
        р = sr.Recognizer()
        with sr.AudioFile(io.BytesIO(аудио)) as источник:
            данные = р.record(источник)
        try:
            текст = (р.recognize_sphinx(данные, language="ru-RU") if self._офлайн
                     else р.recognize_google(данные, language="ru-RU"))
            уверенность = 0.8
        except Exception:
            текст, уверенность = "", 0.0
        return ГолосовойОтвет(новыйИд("v"), текст, уверенность, сейчас())


class ОблачныйРаспознаватель(_РаспознавательSR):
    _название = "Облачный (Google)"


class ЛокальныйРаспознаватель(_РаспознавательSR):
    _офлайн = True
    _название = "Локальный (Sphinx)"


class IСинтезаторРечи(ABC):
    @abstractmethod
    def произнести(self, текст: str) -> None: ...

    @abstractmethod
    def остановить(self) -> None: ...

    def установитьГромкость(self, громкость: float) -> None:  # используется режимом ОВЗ
        self.громкость = max(0.0, min(1.0, громкость))


class ЛокальныйСинтезатор(IСинтезаторРечи):
    def __init__(self) -> None:
        self.громкость = 1.0
        self._движок = None

    def произнести(self, текст: str) -> None:
        pyttsx3 = _модуль("pyttsx3")
        if pyttsx3 is None:
            print(f"[озвучка] {текст}")  # запасной вариант без библиотеки
            return
        self._движок = self._движок or pyttsx3.init()
        self._движок.setProperty("volume", self.громкость)
        self._движок.say(текст)
        self._движок.runAndWait()

    def остановить(self) -> None:
        if self._движок is not None:
            self._движок.stop()


class ОблачныйСинтезатор(IСинтезаторРечи):
    def __init__(self) -> None:
        self.громкость = 1.0

    def произнести(self, текст: str) -> None:
        gtts = _модуль("gtts")
        if gtts is None:
            print(f"[озвучка] {текст}")
            return
        import os, tempfile
        путь = os.path.join(tempfile.gettempdir(), "tts_output.mp3")
        gtts.gTTS(текст, lang="ru").save(путь)  # воспроизведение файла — на усмотрение платформы

    def остановить(self) -> None:
        pass

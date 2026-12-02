from abc import abstractmethod

from views.interfaces import IПредставление


class IПредставлениеГолоса(IПредставление):
    @abstractmethod
    def показатьИндикаторЗаписи(self) -> None: ...

    @abstractmethod
    def показатьРаспознанныйТекст(self, текст: str) -> None: ...

    @abstractmethod
    def показатьОшибкуРаспознавания(self) -> None: ...

    @abstractmethod
    def включитьМикрофон(self) -> None: ...

    @abstractmethod
    def выключитьМикрофон(self) -> None: ...

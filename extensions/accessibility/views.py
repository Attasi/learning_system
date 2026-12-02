from abc import abstractmethod

from views.interfaces import IПредставление


class IПредставлениеДоступности(IПредставление):
    @abstractmethod
    def применитьКрупныйШрифт(self, размер: int) -> None: ...

    @abstractmethod
    def включитьВысокийКонтраст(self) -> None: ...

    @abstractmethod
    def выключитьВысокийКонтраст(self) -> None: ...

    @abstractmethod
    def показатьНастройкиОВЗ(self, настройки) -> None: ...

    @abstractmethod
    def показатьУпрощённоеЗадание(self, задание) -> None: ...

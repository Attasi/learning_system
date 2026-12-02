from abc import abstractmethod

from views.interfaces import IПредставление


class IПредставлениеРекомендаций(IПредставление):
    @abstractmethod
    def отобразитьРекомендацию(self, рекомендация) -> None: ...

    @abstractmethod
    def показатьПрогрессАдаптации(self, статистика) -> None: ...

    @abstractmethod
    def выделитьНовуюТему(self, тема: str) -> None: ...

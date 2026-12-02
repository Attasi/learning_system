from extensions.accessibility.controllers import КонтроллерДоступности
from extensions.accessibility.factory import ФабрикаКомпонентовДоступности
from extensions.accessibility.model import НастройкиДоступности, РепозиторийНастроек, УпрощённоеЗадание
from extensions.accessibility.strategies import (IСтратегияУпрощения, СтратегияДляЗПР, СтратегияДляЗрения,
                                                 СтратегияДляСлуха)
from extensions.accessibility.views import IПредставлениеДоступности

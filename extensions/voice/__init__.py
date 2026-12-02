from extensions.voice.controllers import ГолосовойКонтроллер, КонтроллерОзвучки
from extensions.voice.factory import ФабрикаГолосовыхКомпонентов
from extensions.voice.model import ГолосоваяНастройка, ГолосовойОтвет, РепозиторийГолосовыхОтветов
from extensions.voice.speech import (IРаспознавательРечи, IСинтезаторРечи, ЛокальныйРаспознаватель,
                                     ЛокальныйСинтезатор, ОблачныйРаспознаватель, ОблачныйСинтезатор)
from extensions.voice.views import IПредставлениеГолоса

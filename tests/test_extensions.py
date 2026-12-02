import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from extensions.accessibility import ФабрикаКомпонентовДоступности
from extensions.ai import ФабрикаИИКомпонентов
from extensions.voice import ФабрикаГолосовыхКомпонентов
from infrastructure.factories import ФабрикаРепозиториев
from controllers.tasks import КонтроллерЗаданий
from controllers.strategies import СтратегияБезУчётаРегистра
from storage.database import БазаДанных
from storage.seed import заполнитьНачальнымиДанными


class Расширения(unittest.TestCase):
    def setUp(self):
        self.база = БазаДанных()
        self.база.инициализироватьСхему()
        заполнитьНачальнымиДанными(self.база)
        self.репо = ФабрикаРепозиториев(self.база).создатьВсе()

    def test_ии(self):
        ф = ФабрикаИИКомпонентов(self.база, self.репо)
        к = ф.создатьКонтроллерАдаптации()
        задание = к.получитьСледующееЗадание("c1", "l_math_3")
        self.assertTrue(задание.идЗадания.startswith("t_l_math_3"))
        self.assertEqual(к.получитьРекомендации("c1")[0].типРекомендации, "продолжение")

    def test_голос(self):
        ф = ФабрикаГолосовыхКомпонентов(self.база)
        голос = ф.создатьГолосовойКонтроллер()
        self.assertEqual(голос.получитьРаспознанныйТекст(), "")
        ф.создатьКонтроллерОзвучки()

    def test_доступность(self):
        ф = ФабрикаКомпонентовДоступности(self.база)
        к = ф.создатьКонтроллерДоступности("зпр")
        н = ф.создатьНастройкиПоУмолчанию()
        к.включитьРежимОВЗ("c1", н)
        з = next(з for з in __import__("model.repositories", fromlist=["x"]).РепозиторийЗаданий(self.база)
                 .получитьЗаданияУрока("l_math_3"))
        self.assertTrue(к.получитьУпрощённоеЗадание(з).упрощённыйВопрос)
        self.assertEqual(к.репозиторийНастроек.получитьНастройки("c1").размерШрифта, 28)


if __name__ == "__main__":
    unittest.main()

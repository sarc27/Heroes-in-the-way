import random
from enum import IntEnum


class Skills:
   def __init__(self, quality, type_of_skill):
       self.quality = quality
       self.type_of_skill = type_of_skill


class Effect:
   def __init__(self, name, description, duration, type_of_skill=None, **modifiers):
       self.name = name
       self.description = description
       self.duration = duration
       self.type_of_skill = type_of_skill # "heal", "damage", "dodge", "curse"
       self.damage_mult = modifiers.get('damage_mult', 1.0)
       self.heal_mult = modifiers.get('heal_mult', 1.0)
       self.heal = modifiers.get('heal', 0)
       self.defence = modifiers.get('defence', 0)
       self.miss_chance = modifiers.get('miss_chance', 0)
       self.dodge_bonus = modifiers.get('dodge_mult', 0)
       self.self_damage_chance = modifiers.get('self_damage_chance', 0)
       self.self_damage = modifiers.get('self_damage', 0)
       self.stamina_loose = modifiers.get('stamina_loose', 0)
       self.special = modifiers.get('special', 0)


def cuprum_skill_help():
   card = random.randint(1, 500)
   percent = random.randrange(5, 30, 5)
   if card <= 100:
       return Skills(percent, "heal")
   elif (card > 100) and (card <= 200):
       return Skills(percent, "damage")
   elif (card > 200) and (card <= 300):
       return Skills(percent, "dodge")
   else:
       return Skills(percent, "curse")


def cuprum_skill():
   var = cuprum_skill_help()
   if (var.type_of_skill == "heal") and (var.quality == 5):
       return Effect("Маслята", "Как это вообще может помочь?"
                     "Восстанавливает 5% HP", 1, type_of_skill="heal", heal=5)
   elif (var.type_of_skill == "heal") and (var.quality == 10):
       return Effect("Яблоко", "- Сколько будет яблоко плюс ещё одно? -"
                     "- Одно яблоко -"
                     "- У тебя JavaScript родной язык?"
                     "Восстанавливает 10% HP", 1, type_of_skill="heal", heal=10)
   elif (var.type_of_skill == "heal") and (var.quality == 15):
       return Effect("Рыба", "Жаль, что не здоровенный язь... "
                     "Восстанавливает 15% HP", 1, type_of_skill="heal", heal=15)
   elif (var.type_of_skill == "heal") and (var.quality == 20):
       return Effect("Сырная тарелка", "Почему на них всех плесень? "
                     "Восстанавливает 20% HP", 1, type_of_skill="heal", heal=20)
   elif (var.type_of_skill == "heal") and (var.quality == 25):
       return Effect("Мясо кабана", "Рекомендуется термическая обработка. "
                     "Восстанавливает 25% HP", 1, type_of_skill="heal", heal=25)
   elif (var.type_of_skill == "damage") and (var.quality == 5):
       return Effect("Ветка", "Она похожа на мушкет. "
                     "Увеличивает твой урон на 5%", -1, type_of_skill="damage", damage_mult=5.0)
   elif (var.type_of_skill == "damage") and (var.quality == 10):
       return Effect("Камень", "Вот мы и вернулись в каменный век. "
                     "Увеличивает твой урон на 10%", -1, type_of_skill="damage", damage_mult=10.0)
   elif (var.type_of_skill == "damage") and (var.quality == 15):
       return Effect("Рогатка", "Целься по глазам. "
                     "Увеличивает твой урон на 15%", -1, type_of_skill="damage", damage_mult=15)
   elif (var.type_of_skill == "damage") and (var.quality == 20):
       return Effect("Самодельная дубинка", "Серьёзно, взял палку побольше и думаешь, что это дубинка?. "
                     "Увеличивает твой урон на 20%", -1, type_of_skill="damage", damage_mult=20)
   elif (var.type_of_skill == "damage") and (var.quality == 25):
       return Effect("Самодельное копьё", "На мамонта идёшь охотиться? "
                     "Увеличивает твой урон на 25%", -1, type_of_skill="damage", damage_mult=25)
   elif (var.type_of_skill == "dodge") and (var.quality == 5):
       return Effect("Записка с поддержкой", "Тут комментарии излишни. "
                     "Увеличивает шанс уворота на 5%", 1, type_of_skill="dodge", dodge_mult=5.0)
   elif (var.type_of_skill == "dodge") and (var.quality == 10):
       return Effect("Напутствие от союзников", "Представим, что они у тебя есть. "
                     "Увеличивает шанс уворота на 10%", 1, type_of_skill="dodge", dodge_mult=10.0)
   elif (var.type_of_skill == "dodge") and (var.quality == 15):
       return Effect("Красная повязка", "Где-то я её уже видел. "
                     "Увеличивает шанс уворота на 15%", 3, type_of_skill="dodge", dodge_mult=15.0)
   elif (var.type_of_skill == "dodge") and (var.quality == 20):
       return Effect("Благословение барда", "Его пение замотивирует любого."
                     "Увеличивает шанс уворота на 20%", 3, type_of_skill="dodge", dodge_mult=20.0)
   elif (var.type_of_skill == "dodge") and (var.quality == 25):
       return Effect("Набор мастера ниндзя", "Представим, что это не пасхалка."
                     "Увеличивает шанс уворота на 25%", 3, type_of_skill="dodge", dodge_mult=25.0)
   elif (var.type_of_skill == "curse") and (var.quality == 5):
       return Effect("Паразиты", "Стоило всё-таки жарить мясо."
                     "Каждый раунд понижает твоё здоровье на 5", -1, type_of_skill="curse", self_damage=5)
   elif (var.type_of_skill == "curse") and (var.quality == 10):
       return Effect("Мягкие кости", "Почти как хрусталь. "
                     "Каждый удар имеет шанс 50% нанести урон и самому себе", -1, type_of_skill="curse", self_damage_chance=500)
   elif (var.type_of_skill == "curse") and (var.quality == 15):
       return Effect("Потерянная игрушка", "Грязная страшная игрушка. "
                     "Ничего не делает...", -1, type_of_skill="curse")
   elif (var.type_of_skill == "curse") and (var.quality == 20):
       return Effect("Странный магический камень", "Вроде филосовский. Хотя кто знает"
                     "С шансом 1% сделает вас бессмертным, в противном случае накладывает проклятие", 1, type_of_skill="curse", special=1)
   elif (var.type_of_skill == "curse") and (var.quality == 25):
       return Effect("Скользкие руки", "Я не буду шутить про вазелин"
                     "С шансом 60% оружие вылетит из ваших рук и вы промахнётесь", -1, type_of_skill="curse", miss_chance=600)


def silver_skill_help():
   card = random.randint(1, 400)
   percent = random.randrange(30, 70, 5)
   if card <= 150:
       return Skills(percent, "heal")
   elif (card > 150) and (card <= 300):
       return Skills(percent, "damage")
   else:
       return Skills(percent, "curse")


def silver_skill():
   var = silver_skill_help()
   if (var.type_of_skill == "heal") and (var.quality == 30):
       return Effect("Самбреро", "Вкусно и защищает от солнца"
                     "В течение трёх раундов восстанавливает тебе 30% HP", 3, type_of_skill="heal", heal=30)
   elif (var.type_of_skill == "heal") and (var.quality == 35):
       return Effect("Шашлык", "Пища богов и богинь"
                     "Восстанавливает 35% HP", 1, type_of_skill="heal", heal=35)
   elif (var.type_of_skill == "heal") and (var.quality == 40):
       return Effect("Шаурма", "Это точно фэнтези?"
                     "Восстанавливает 40% HP", 1, type_of_skill="heal", heal=40)
   elif (var.type_of_skill == "heal") and (var.quality == 45):
       return Effect("Крепкий алкоголь", "Чрезмерное употребление вредит здоровью"
                     "Снижает получаемый урон на 15%, однако снижает шанс попадания на 15%", -1, type_of_skill="heal", miss_chance=150, defence=15)
   elif (var.type_of_skill == "heal") and (var.quality == 50):
       return Effect("Заморские специи", "Что ж, хотя бы вкуснее будет"
                     "Увеличивает всё исцеление на 10%", -1, type_of_skill="heal", heal_mult=10)
   elif (var.type_of_skill == "heal") and (var.quality == 55):
       return Effect("Бутерброд", "Он мне всё рассказал"
                     "Восстанавливает 55% HP, но уменьшает всё лечение на 15%", -1, type_of_skill="heal", heal=55, heal_mult=-15)
   elif (var.type_of_skill == "heal") and (var.quality == 60):
       return Effect("Варенники", "Простой рецепт, огромный потенциал"
                     "Восстанавливает 60% HP", 1, type_of_skill="heal", heal=60)
   elif (var.type_of_skill == "heal") and (var.quality == 65):
       return Effect("Мясное ассорти", "Чёрт возьми, давно я столько мяса не видел"
                     "Восстанавливает 65% HP", 1, type_of_skill="heal", heal=65)
   elif (var.type_of_skill == "damage") and (var.quality == 30):
       return Effect("Мясная дубинка", "Я промолчу..."
                     "Увеличивает твой урон на 30%", -1, type_of_skill="damage", damage_mult=30)
   elif (var.type_of_skill == "damage") and (var.quality == 35):
       return Effect("Нунчаки", "Ты точно умеешь ими управлять?"
                     "Увеличивает твой урон на 35%, но с шансом 20% ты нанесёшь урон сам себе", -1, type_of_skill="damage", damage_mult=35, self_damage_chance=20)
   elif (var.type_of_skill == "damage") and (var.quality == 40):
       return Effect("Сабля", "Ты типо пират? Капитан Джек Воробей?"
                     "Увеличивает твой урон на 40%", -1, type_of_skill="damage", damage_mult=40)
   elif (var.type_of_skill == "damage") and (var.quality == 45):
       return Effect("Шашка", "Терпи, казак, атаманом будешь"
                     "Увеличивает твой урон на 45%", -1, type_of_skill="damage", damage_mult=45)
   elif (var.type_of_skill == "damage") and (var.quality == 50):
       return Effect("Катана", "Стандартный выбор новичков"
                     "Увеличивает твой урон на 50%", -1, type_of_skill="damage", damage_mult=50)
   elif (var.type_of_skill == "damage") and (var.quality == 55):
       return Effect("Кинжал крови", "Он требует крови..."
                     "Увеличивает твой урон вдвое, однако каждый раунд требует кровь", -1, type_of_skill="damage", damage_mult=100, self_damage=10)
   elif (var.type_of_skill == "damage") and (var.quality == 60):
       return Effect("Свиток дракона (явно подделка)", "Представим, что он настоящий"
                     "Увеличивает твой урон на 60%", -1, type_of_skill="damage", damage_mult=60)
   elif (var.type_of_skill == "damage") and (var.quality == 65):
       return Effect("Кристальный меч", "Острый и блестящий"
                     "Увеличивает твой урон на 65%", -1, type_of_skill="damage", damage_mult=65)
   elif (var.type_of_skill == "curse") and (var.quality == 30):
       return Effect("Водка", "Вот это правильно, это по-нашему"
                     "Уменьшает шанс попасть на 15%, зато ты становишься смелее", -1, type_of_skill="curse", miss_chance=15)
   elif (var.type_of_skill == "curse") and (var.quality == 35):
       return Effect("Умственная деградация", "А вот стоило книжки читать"
                     "Ты лишаешься возможности увернуться, но зато тебя нельзя напугать", -1, type_of_skill="curse", dodge_mult=-10000)
   elif (var.type_of_skill == "curse") and (var.quality == 40):
       return Effect("Повязка на глаза", "Ты не сильнейший"
                     "Уменьшает шанс попасть на 90%", 5, type_of_skill="curse", miss_chance=90)
   elif (var.type_of_skill == "curse") and (var.quality == 45):
       return Effect("Астма", "Здесь так красиво, я перестаю дышать"
                     "Уменьшает твою стамину на 90%", -1, type_of_skill="curse", stamina_loose=90)
   elif (var.type_of_skill == "curse") and (var.quality == 50):
       return Effect("Лёгкость", "Хочешь стать самым быстрым?"
                     "Увеличивает стамину и шанс увернуться вдвое, но любое попадание будет смертельным", -1, type_of_skill="curse", stamina_loose=100, dodge_mult=100, defence=-10000)
   elif (var.type_of_skill == "curse") and (var.quality == 55):
       return Effect("Доброта", "Доброта должна быть в мире, быть она должна везде"
                     "Ты больше не можешь драться, однако через семь раундов босс сдастся", 7, type_of_skill="curse", miss_chance=10000)
   elif (var.type_of_skill == "curse") and (var.quality == 60):
       return Effect("Проклятие", "Вы разгневали богов... Стоп, это точно из той игры?"
                     "Любой удар смертелен, однако ваша удача каждый раунд увеличивается на 40 единиц", -1, type_of_skill="curse", defence=-1000, special=2)
   elif (var.type_of_skill == "curse") and (var.quality == 65):
       return Effect("Оковы", "Стой, ты серьёзно хочешь заковать сам себя?"
                     "Ты не можешь увернуться или атаковать босса... Больше ничего", -1, type_of_skill="curse", miss_chance=10000)


def diamond_skill_help():
   card = random.randint(1, 500)
   percent = random.randrange(70, 105, 5)
   if card <= 200:
       return Skills(percent, "heal")
   elif (card > 200) and (card <= 400):
       return Skills(percent, "damage")
   else:
       return Skills(percent, "curse")


def diamond_skill():
   var = diamond_skill_help()
   if (var.type_of_skill == "heal") and (var.quality == 70):
       return Effect("Рог изобилия", "Буквально бесконечный источник пищи"
                     "Каждый раунд восстанавливает 15% HP", -1, type_of_skill="heal", heal=15)
   elif (var.type_of_skill == "heal") and (var.quality == 75):
       return Effect("Зелье восстановления", "Наконец-то что-то знакомое"
                     "Восстанавливает 75% HP", 1, type_of_skill="heal", heal=75)
   elif (var.type_of_skill == "heal") and (var.quality == 80):
       return Effect("Зелье выносливости", "Кофе, гейнер, энергетик - называй как хочешь"
                     "Увеличивает стамину вдвое на один раунд", 1, type_of_skill="heal", stamina_loose=-100)
   elif (var.type_of_skill == "heal") and (var.quality == 85):
       return Effect("Бинты", "Самое главное в любой аптечке"
                     "Восстанавливает 85% здоровья, а также увеличивает защиту на 15% на один раунд", 1, type_of_skill="heal", heal=85, defence=15)
   elif (var.type_of_skill == "heal") and (var.quality == 90):
       return Effect("Филосовский камень", "На этот раз всё по-настоящему. Советую избавиться от него"
                     "Сделает вас бессмертным, но лишит вас человеческого облика", -1, type_of_skill="heal", defence=10000, heal=10000, special=3)
   elif (var.type_of_skill == "heal") and (var.quality == 95):
       return Effect("Чай Улун", "Один из самых лучших и вкусных чаев"
                     "Восстанавливает: "
                     "-15% HP"
                     "-30% стамины"
                     "-уверенность", 1, type_of_skill="heal", heal=15, stamina_loose=-30)
   elif (var.type_of_skill == "heal") and (var.quality == 100):
       return Effect("Подорожник", "Лучшее лечение"
                     "Восстанавливает 100% HP", 1, type_of_skill="heal", heal=100)
   elif (var.type_of_skill == "damage") and (var.quality == 70):
       return Effect("Кастеты", "Ты, я погляжу, бессмертный"
                     "Увеличивает твой урон на 70%", -1, type_of_skill="damage", damage_mult=70)
   elif (var.type_of_skill == "damage") and (var.quality == 75):
       return Effect("Лазерный меч", "Так, стоп, это звучит нечестно"
                     "Увеличивает урон на 75%", -1, type_of_skill="damage", damage_mult=75)
   elif (var.type_of_skill == "damage") and (var.quality == 80):
       return Effect("Пластинчатый меч", "Каждый человек хотел бы такое оружие"
                     "Увеличивает твой урон на 80%", -1, type_of_skill="damage", damage_mult=80)
   elif (var.type_of_skill == "damage") and (var.quality == 85):
       return Effect("Зенит", "Ты точно не хочешь играть честно"
                     "Увеличивает твой урон на 85%", -1, type_of_skill="damage", damage_mult=85)
   elif (var.type_of_skill == "damage") and (var.quality == 90):
       return Effect("Ямато", "Вот это есть сила"
                     "Увеличивает твой урон на 90%", -1, type_of_skill="damage", damage_mult=90)
   elif (var.type_of_skill == "damage") and (var.quality == 95):
       return Effect("Зелье силы", "Вот это неплохо"
                     "Навсегда увеличивает твой урон на 70%", -1, type_of_skill="damage", damage_mult=70)
   elif (var.type_of_skill == "damage") and (var.quality == 100):
       return Effect("Истинный свиток дракона", "Неужели ты достоин этого?"
                     "Увеличивает твой урон на 100%, но уменьшает шанс увернуться на 30%", -1, type_of_skill="damage", damage_mult=100, dodge_mult=-30)
   elif (var.type_of_skill == "curse") and (var.quality == 70):
       return Effect("Обратный капкан", "Я хочу сыграть с тобой в игру"
                     "Увеличивает урон вдвое, но при трёх промахах гарантирует твою смерть", -1, type_of_skill="curse", damage_mult=100, special=4)
   elif (var.type_of_skill == "curse") and (var.quality == 75):
       return Effect("Абсолютная деградация", "Тут уже ничто не поможет"
                     "Уменьшает буквально всё до единицы, но увеличивает удачу до 9999 единиц", 1, type_of_skill="curse", special=5)
   elif (var.type_of_skill == "curse") and (var.quality == 80):
       return Effect("Казино", "Даже не думай, ты не можешь поставить квартиру"
                     "Шансы:"
                     "5%: добавить 30% к каждому атрибуту"
                     "25%: поменять здоровье и удачу местами"
                     "70%: проиграть свою жизнь", 1, type_of_skill="curse", special=6)
   elif (var.type_of_skill == "curse") and (var.quality == 85):
       return Effect("Рак всех органов", "Ты почти как дэтпул, только смертный"
                     "Уменьшает всё на 90%, но с бессмертием имеет интересный эффект", 1, type_of_skill="curse", special=7)
   elif (var.type_of_skill == "curse") and (var.quality == 90):
       return Effect("Пояс со взрывчаткой", "Мои соболезнования"
                     "Я не буду про это шутить", 5, type_of_skill="curse", special=8)
   elif (var.type_of_skill == "curse") and (var.quality == 95):
       return Effect("Пацифизм", "Это абсолютная доброта"
                     "Мне стоит ещё что-то говорить?", -1, type_of_skill="curse", miss_chance=10000, special=9)
   elif (var.type_of_skill == "curse") and (var.quality == 100):
       return Effect("Порча", "Ну, тут только Alt + F4"
                     "Любой удар и урон смертельны", -1, type_of_skill="curse", self_damage_chance=10000, defence=-1000)


def only_curses():
   percent = random.randrange(5, 105, 5)
   var = Skills(percent, "curse")
   if (var.type_of_skill == "curse") and (var.quality == 5):
       return Effect("Паразиты", "Стоило всё-таки жарить мясо."
                     "Каждый раунд понижает твоё здоровье на 5", -1, type_of_skill="curse", self_damage=5)
   elif (var.type_of_skill == "curse") and (var.quality == 10):
       return Effect("Мягкие кости", "Почти как хрусталь. "
                     "Каждый удар имеет шанс 50% нанести урон и самому себе", -1, type_of_skill="curse", self_damage_chance=500)
   elif (var.type_of_skill == "curse") and (var.quality == 15):
       return Effect("Потерянная игрушка", "Грязная страшная игрушка. "
                     "Ничего не делает...", -1, type_of_skill="curse")
   elif (var.type_of_skill == "curse") and (var.quality == 20):
       return Effect("Странный магический камень", "Вроде филосовский. Хотя кто знает"
                     "С шансом 1% сделает вас бессмертным, в противном случае накладывает проклятие", 1, type_of_skill="curse", special=1)
   elif (var.type_of_skill == "curse") and (var.quality == 25):
       return Effect("Скользкие руки", "Я не буду шутить про вазелин"
                     "С шансом 60% оружие вылетит из ваших рук и вы промахнётесь", -1, type_of_skill="curse", miss_chance=600)
   elif (var.type_of_skill == "curse") and (var.quality == 30):
       return Effect("Водка", "Вот это правильно, это по-нашему"
                     "Уменьшает шанс попасть на 15%, зато ты становишься смелее", -1, type_of_skill="curse", miss_chance=15)
   elif (var.type_of_skill == "curse") and (var.quality == 35):
       return Effect("Умственная деградация", "А вот стоило книжки читать"
                     "Ты лишаешься возможности увернуться, но зато тебя нельзя напугать", -1, type_of_skill="curse", dodge_mult=-10000)
   elif (var.type_of_skill == "curse") and (var.quality == 40):
       return Effect("Повязка на глаза", "Ты не сильнейший"
                     "Уменьшает шанс попасть на 90%", 5, type_of_skill="curse", miss_chance=90)
   elif (var.type_of_skill == "curse") and (var.quality == 45):
       return Effect("Астма", "Здесь так красиво, я перестаю дышать"
                     "Уменьшает твою стамину на 90%", -1, type_of_skill="curse", stamina_loose=90)
   elif (var.type_of_skill == "curse") and (var.quality == 50):
       return Effect("Лёгкость", "Хочешь стать самым быстрым?"
                     "Увеличивает стамину и шанс увернуться вдвое, но любое попадание будет смертельным", -1, type_of_skill="curse", stamina_loose=100, dodge_mult=100, defence=-10000)
   elif (var.type_of_skill == "curse") and (var.quality == 55):
       return Effect("Доброта", "Доброта должна быть в мире, быть она должна везде"
                     "Ты больше не можешь драться, однако через семь раундов босс сдастся", 7, type_of_skill="curse", miss_chance=10000)
   elif (var.type_of_skill == "curse") and (var.quality == 60):
       return Effect("Проклятие", "Вы разгневали богов... Стоп, это точно из той игры?"
                     "Любой удар смертелен до смерти босса, однако ваша удача увеличивается на 80 единиц", -1, type_of_skill="curse", defence=-10000, special=2)
   elif (var.type_of_skill == "curse") and (var.quality == 65):
       return Effect("Оковы", "Стой, ты серьёзно хочешь заковать сам себя?"
                     "Ты не можешь увернуться или атаковать босса... Больше ничего", -1, type_of_skill="curse", miss_chance=10000)
   elif (var.type_of_skill == "curse") and (var.quality == 70):
       return Effect("Обратный капкан", "Я хочу сыграть с тобой в игру"
                     "Увеличивает урон вдвое, но при трёх промахах гарантирует твою смерть", -1, type_of_skill="curse", damage_mult=100, special=4)
   elif (var.type_of_skill == "curse") and (var.quality == 75):
       return Effect("Абсолютная деградация", "Тут уже ничто не поможет"
                     "Уменьшает буквально всё до единицы, но увеличивает удачу на 9999 единиц", 1, type_of_skill="curse", special=5)
   elif (var.type_of_skill == "curse") and (var.quality == 80):
       return Effect("Казино", "Даже не думай, ты не можешь поставить квартиру"
                     "Шансы:"
                     "5%: добавить 30% к каждому атрибуту"
                     "25%: поменять здоровье и удачу местами"
                     "70%: проиграть свою жизнь", 1, type_of_skill="curse", special=6)
   elif (var.type_of_skill == "curse") and (var.quality == 85):
       return Effect("Рак всех органов", "Ты почти как дэтпул, только смертный"
                     "Уменьшает всё на 90%, но с филосовским камнем имеет интересный эффект", 1, type_of_skill="curse", special=7)
   elif (var.type_of_skill == "curse") and (var.quality == 90):
       return Effect("Пояс со взрывчаткой", "Мои соболезнования"
                     "Через пять раундов ты взорвёшься", 5, type_of_skill="curse", special=8)
   elif (var.type_of_skill == "curse") and (var.quality == 95):
       return Effect("Пацифизм", "Это абсолютная доброта"
                     "Мне стоит ещё что-то говорить?", -1, type_of_skill="curse", miss_chance=10000, special=9)
   elif (var.type_of_skill == "curse") and (var.quality == 100):
       return Effect("Порча", "Ну, тут только Alt + F4"
                     "Любой удар и урон смертельны", -1, type_of_skill="curse", self_damage_chance=10000, defence=-100000)


def strange_stone():
   check = random.randint(1, 100)
   if check == 1:
       return Effect("Бессмертие", "Поздравляю, вы выиграли эту жизнь", -1, type_of_skill="curse", defence=10000, heal=10000, special="i")
   else:
       return Effect("Проклятие", "Вы разгневали богов... Стоп, это точно из той игры?"
                     "Любой удар смертелен", -1, type_of_skill="curse", defence=-1000)


def casino():
   check = random.randint(1, 1000)
   if check <= 50:
       return 1
   elif (check > 50) and (check <= 250):
       return 2
   else:
       return 3
import random


class Boss:
    def __init__(self, boss_name,  hp, damage, mechanics):
        self.boss_name = boss_name
        self.boss_hp = hp
        self.boss_damage = damage
        self.boss_mechanics = mechanics


def choice_bosses():
    boss_list = []
    for n in range(1, 3):
        boss = random.randint(1, 4)
        if boss == 1:
            choice = Boss("Кальмар переросток", 2400*n, 40*n, 1)
            boss_list.append(choice)
        elif boss == 2:
            choice = Boss("Дух казино", 1700*n, 35*n, 2)
            boss_list.append(choice)
        elif boss == 3:
            choice = Boss("Виелон", 2100*n, 20*n, 3)
            boss_list.append(choice)
        elif boss == 4:
            choice = Boss("Шипастая черепаха", 1700*n, 35*n, 4)
            boss_list.append(choice)
    choice = Boss("Король демонов (как оригинально)", 6400, 50, 5)
    boss_list.append(choice)
    return boss_list


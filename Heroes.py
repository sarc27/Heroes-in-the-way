import random
import skills as s
import bosses as b


class Hero:
    def __init__(self, hp, base_damage, dodge_chance, luck, stamina):
        self.hp = hp
        self.max_hp = hp
        self.base_damage = base_damage
        self.dodge_chance = dodge_chance
        self.luck = luck
        self.max_stamina = stamina
        self.stamina = stamina
        self.effect = []
        self.inventory = []
        self.ending = 0
        self.miss_count = 1000000000


    def add_effect(self, effect):
        self.effect.append(effect)


    def add_card(self, card_effect):
        """Добавляет карту (эффект) в инвентарь."""
        self.inventory.append(card_effect)


    def use_card(self, index):
        """Разыгрывает карту из инвентаря: применяет эффект и удаляет карту."""
        if 0 <= index < len(self.inventory):
            card = self.inventory.pop(index)
            self.add_effect(card)
            return card
        return None


    def remove_effect(self):
        self.effect = [e for e in self.effect if e.duration != 0]
        for e in self.effect:
            if e.duration > 0:
                e.duration -= 1


    def loose_stamina(self):
        stamina_loose = 0
        for e in self.effect:
            stamina_loose += e.stamina_loose
        self.stamina -= stamina_loose


    def stamina_recover(self):
        stamina_loose = 0
        for e in self.effect:
            stamina_loose += e.stamina_loose
        self.stamina = self.max_stamina - stamina_loose


    def dealing_damage(self, boss):
        base = self.base_damage
        mult = 1.0
        for e in self.effect:
            mult += e.damage_mult
        total = base * mult
        #self_damage_cheak
        chance = 0
        for e in self.effect:
            chance += e.self_damage_chance
        if chance > 0:
            defence = 0
            for e in self.effect:
                defence += e.defence
            self_damage = base - (base * (defence / 100))
            if random.randint(1, 1000) < chance:
                self.hp -= self_damage
        #miss_chance_cheak
        miss_chance = 0
        for e in self.effect:
            miss_chance += e.miss_chance
        if miss_chance > 0:
            if random.randint(1, 1000) > miss_chance:
                boss.boss_hp -= total
            else:
                self.miss_count -= 1
                if self.miss_count == 0:
                    self.hp = 0
        else:
            boss.boss_hp -= total


    def taking_damage(self, boss):
        defence = 0
        for e in self.effect:
            defence += e.defence
        base = boss.boss_damage
        total = base - (base * (defence / 100))
        self.hp -= total


    def healing(self):
        mult = 1.0
        for e in self.effect:
            mult += e.heal_mult
        for e in self.effect:
            heal = e.heal + mult
            self.hp += self.max_hp * (heal / 100)


    def dodge(self, hard):
        mult = 0
        for e in self.effect:
            mult += e.dodge_bonus
        probability = self.dodge_chance * (mult / 100)
        chance = random.randint(1, probability)
        return 1 if chance > hard else 0


    def drawing_card(self):
        cuprum_probability = 500
        silver_probability = cuprum_probability + 200
        probability = 10 * self.luck
        chance = random.randint(1, probability)
        if chance <= cuprum_probability:
            return s.cuprum_skill()
        elif (cuprum_probability < chance) and (chance <= silver_probability):
            return s.silver_skill()
        else:
            return s.diamond_skill()


    def ending_return(self):
        return self.ending


    def check_special_effect(self):
        for e in self.effect:
            if e.special > 0:
                check = e.special
                if check == 1:
                    effect = s.strange_stone()
                    self.add_effect(self, effect)
                elif check == 2:
                    self.luck += 40
                elif check == 3:
                    self.ending = 2
                elif check == 4:
                    self.miss_count = 3
                elif check == 5:
                    self.hp = 1
                    self.max_hp = 1
                    self.base_damage = 1
                    self.dodge_chance = 1
                    self.luck = 9999
                elif check == 6:
                    casino_result = s.casino()
                    if casino_result == 1:
                        self.hp += self.hp * 0.3
                        self.max_hp += self.max_hp * 0.3
                        self.luck += self.luck * 0.3
                        self.base_damage += self.base_damage * 0.3
                        self.dodge_chance += self.dodge_chance * 0.3
                        self.stamina += self.stamina * 0.3
                    elif casino_result == 2:
                        luck = self.luck
                        hp = self.hp
                        self.hp = luck
                        self.luck = hp
                    elif casino_result == 3:
                        self.hp = 0
                        self.max_hp = 0
                elif check == 7:
                    self.hp -= self.hp * 0.9
                    self.max_hp -= self.max_hp * 0.9
                    self.luck -= self.luck * 0.9
                    self.base_damage -= self.base_damage * 0.9
                    self.dodge_chance -= self.dodge_chance * 0.9
                    self.stamina -= self.stamina * 0.9
                    for eff in self.effect:
                        if eff.special == "i":
                            self.ending = 3
                elif check == 8:
                    self.hp = 0
                    self.max_hp = 0
                    self.ending = 4
                elif check == 9:
                    self.ending = 5
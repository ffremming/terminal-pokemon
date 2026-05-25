from random import randint


class Pokemon:
    def __init__(self, name, move_1, move_2, hp, attack, defense, sp_attack, sp_defense, speed, pokedex, lvl):
        self.name = name
        self.move_1 = move_1
        self.move_1_uses = 15
        self.move_2 = move_2
        self.move_2_uses = 5
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed
        self.pokedex = pokedex
        self.lvl = lvl
        self.current_hp = self.hp / 100 * self.lvl

    def get_speed(self):
        return self.speed

    def get_move_uses(self, slot):
        return self.move_1_uses if slot == 1 else self.move_2_uses

    def get_hp(self):
        return float(self.hp / 100 * self.lvl)

    def change_hp(self, delta):
        self.current_hp += delta

    def get_current_hp(self):
        return float(self.current_hp)

    def get_attack(self):
        return self.attack / 100 * self.lvl

    def get_move_1(self):
        return self.move_1

    def get_move_2(self):
        return self.move_2

    def set_move_1(self, move):
        self.move_1 = move

    def set_move_2(self, move):
        self.move_2 = move

    def random_attack(self):
        if randint(0, 1) == 1:
            if randint(0, 2) != 0:
                print(f"{self} uses {self.move_2}!")
                return self.get_attack() * 1.5
            print(f"{self.name} missed!")
            return 0
        return self.get_attack()

    def __str__(self):
        return self.name

    def get_pokedex(self):
        return self.pokedex

    def get_name(self):
        return self.name

    def get_lvl(self):
        return self.lvl

    def gain_xp(self):
        self.lvl += 1

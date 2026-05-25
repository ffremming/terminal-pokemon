from random import randint

from pokemon import Pokemon


class OtherTrainer:
    def __init__(self, x, y, player, grid):
        self.x = x
        self.y = y
        self.player = player
        self.grid = grid
        self.pokemons = []
        self._add_pokemon()
        self._add_pokemon()

    def _add_pokemon(self):
        target = randint(1, 151)
        pokedex = None
        name = ability_1 = ability_2 = None
        hp = att = defense = sp_att = sp_def = speed = 0
        counter = 0
        section = 0

        with open("pokemon.txt") as f:
            for line in f:
                if counter == target:
                    if section == 1:
                        parts = line.split()
                        name = parts[0]
                        ability_1 = parts[1]
                    elif section == 2:
                        parts = line.split()
                        ability_2 = parts[0]
                        hp, att, defense, sp_att, sp_def, speed = parts[1:7]
                    section += 1

                if line[0] == "#":
                    counter += 1
                    pokedex = int(line.strip("#").strip("\n").strip("\t"))

                if counter > target:
                    break

        lvl = randint(1, 9)
        self.pokemons.append(
            Pokemon(name, ability_1, ability_2, int(hp), int(att), defense, sp_att, sp_def, speed, pokedex, lvl)
        )

    def attack_player(self):
        print("Trainer challenges you!")
        if self.player.attack_pokemon(self.pokemons[0]):
            if self.player.attack_pokemon(self.pokemons[1]):
                reward = randint(30, 130)
                print(f"\n\n {reward} pokecoins awarded")
                self.player.add_money(reward)

    def check_for_player(self):
        for y in range(self.y - 1, self.y + 2):
            for x in range(self.x - 1, self.x + 2):
                if self.player.get_position() == [x, y]:
                    self.attack_player()

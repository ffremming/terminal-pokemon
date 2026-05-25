from random import randint

from colorama import Fore, Back, Style


class Player:
    def __init__(self, x, y, grid):
        self.x = x
        self.y = y
        self.grid = grid
        self.pokemon_collection = []
        self.pokedex = {}
        self.battle_pokemon = []
        self.items = {"pokeball": 50, "potion": 0, "repel": 0}
        self.repel = False
        self.money = 0
        self.house_x = 0
        self.house_y = 0
        self.in_house = False
        self.moves = {"rock_smash": 1, "cut": 1}
        self.direction = None

    def get_position(self):
        return [self.x, self.y]

    def right(self):
        self.x += 1

    def left(self):
        self.x -= 1

    def down(self):
        self.y += 1

    def up(self):
        self.y -= 1

    def catch_pokemon(self, pokemon):
        caught = False
        choice = ""
        while not caught and choice != "q":
            print(Back.WHITE, Fore.RED, f"\n\n\n\n\n\n\n\n\n\nPokeballs: {self.items['pokeball']}")
            if self.items["pokeball"] <= 0:
                break
            self.items["pokeball"] -= 1
            print("You threw a ball")
            print(self.items["pokeball"], " balls left")
            if randint(1, 6) == 3:
                print(f"{pokemon} caught!{Style.RESET_ALL}")
                if pokemon.get_pokedex() not in self.pokedex:
                    self.pokedex[pokemon.get_pokedex()] = pokemon
                self.pokemon_collection.append(pokemon)
                if len(self.battle_pokemon) < 6:
                    self.battle_pokemon.append(pokemon)
                caught = True
            else:
                choice = input("\n(q) to quit, enter to continue")

    def open_bag(self):
        choice = ""
        while choice != "q":
            choice = input(
                Back.WHITE + Fore.RED
                + "BAG:\n|battle pokemon: (b)|\n|items:          (i)|\n|pokedex:        (p)|\n|exit:           (q)"
            )

            if choice == "b":
                self._manage_battle_pokemon()
            elif choice == "i":
                self._manage_items()
            elif choice == "p":
                for key in self.pokedex:
                    print(key, self.pokedex[key])
                print()
        print(f"{Style.RESET_ALL}")

    def _manage_battle_pokemon(self):
        for i, p in enumerate(self.battle_pokemon):
            print(f" {i} - {p.get_name():10} - lvl {p.get_lvl()} - {p.get_current_hp():.2}/{p.get_hp():.2} HP")
        print()
        while True:
            sel = input("(q) to exit, (number) to pick a pokemon to manage\n")
            try:
                pokemon = self.battle_pokemon[int(sel)]
            except (ValueError, IndexError):
                break
            print("Moves: ", pokemon)
            print("1: ", pokemon.get_move_1())
            print("2: ", pokemon.get_move_2())
            slot_input = input("\nPick a move slot (1 or 2), or (q) to exit")
            if slot_input == "1":
                move = pokemon.get_move_1()
                slot = 1
            elif slot_input == "2":
                move = pokemon.get_move_2()
                slot = 2
            else:
                break
            print(f"\n\n\n\n\n\n\n {move} selected")
            action = int(input("(0) use move\n(1) learn move"))
            if action == 0:
                if move == "rock_smash":
                    self.rock_smash()
                elif move == "cut":
                    self.cut()
            elif action == 1:
                for i, m in enumerate(self.moves):
                    print(f"{i} -  {m:10} - count: {self.moves[m]}")
                pick = int(input("Which move do you pick? "))
                for i, m in enumerate(self.moves):
                    if pick == i and self.moves[m] > 0:
                        if slot == 1:
                            pokemon.set_move_1(m)
                        else:
                            pokemon.set_move_2(m)
                        print(m, " learned!")
                        break

    def _manage_items(self):
        for key in self.items:
            print(key, self.items[key])
        action = input("(r) repel, (p) potion, (q) exit: ")
        if action == "r":
            self.repel = True
        elif action == "p":
            for i, p in enumerate(self.battle_pokemon):
                print(f"(|{i}) - {p.get_name():10} - {p.get_current_hp():3}/{p.get_hp():3} HP|")

    def attack_pokemon(self, enemy):
        if not self.battle_pokemon:
            return None

        for i, p in enumerate(self.battle_pokemon):
            print(f"{Back.WHITE}{Fore.RED}|{i}) - {p} - {p.get_current_hp()}/{p.get_hp()} HP|")

        sel = int(input("Pick a pokemon to use: "))
        my_pokemon = self.battle_pokemon[sel]

        choice = ""
        while choice != "q" and my_pokemon.get_current_hp() > 0 and enemy.get_current_hp() > 0:
            self._print_battle_status(enemy, my_pokemon)
            move_choice = int(input(
                f"(1) - {my_pokemon.get_move_1()} - count: {my_pokemon.get_move_uses(1)}\n"
                f"(2) - {my_pokemon.get_move_2()} - count: {my_pokemon.get_move_uses(2)}"
            ))

            if move_choice == 1:
                damage = my_pokemon.get_attack()
            elif move_choice == 2 and randint(1, 3) < 3:
                damage = my_pokemon.get_attack() * 1.5
            else:
                damage = 0
                print(f"{my_pokemon} missed!")

            if enemy.get_speed() > my_pokemon.get_speed():
                hit = enemy.random_attack()
                if hit is not None:
                    my_pokemon.change_hp(-hit)
                if my_pokemon.get_current_hp() > 0:
                    enemy.change_hp(-damage)
            else:
                enemy.change_hp(-damage)
                if enemy.get_current_hp() > 0:
                    hit = enemy.random_attack()
                    if hit is not None:
                        my_pokemon.change_hp(-hit)

            self._print_battle_status(enemy, my_pokemon)
            if my_pokemon.get_current_hp() > 0 and enemy.get_current_hp() > 0:
                choice = input("(q) to quit, enter to continue: ")

        if enemy.get_current_hp() <= 0:
            my_pokemon.gain_xp()
            print(f"{my_pokemon} won!{Style.RESET_ALL}")
            return True

        if my_pokemon.get_current_hp() <= 0:
            my_pokemon.current_hp = 0
            print(f"{my_pokemon} fainted{Style.RESET_ALL}")
            again = input("(q) to quit, enter to try again: ")
            if again != "q":
                self.attack_pokemon(enemy)
        return False

    def _print_battle_status(self, enemy, my_pokemon):
        print(
            f"\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n----------------------------------------------------------------\n"
            f"{enemy} -  {enemy.get_current_hp():.2}/{enemy.get_hp():.2} HP   lvl {enemy.get_lvl()}\n\n"
            f"                My pokemon: {my_pokemon} -  {my_pokemon.get_current_hp():.2}/{my_pokemon.get_hp():.2} HP  lvl {my_pokemon.get_lvl()}\n"
            f"----------------------------------------------------------------"
        )

    def add_item(self, item):
        self.items[item] += 1

    def add_money(self, amount):
        self.money += amount

    def get_repel(self):
        return self.repel

    def set_direction(self, direction):
        self.direction = direction

    def rock_smash(self):
        self.grid.rock_smash(self.direction)

    def cut(self):
        pass

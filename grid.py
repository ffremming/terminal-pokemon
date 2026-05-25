import os
import random
import sys
import time

from colorama import Fore, Back, Style

from cell import Cell
from house import House
from player import Player
from pokemon import Pokemon


CLEAR_CMD = "cls" if os.name == "nt" else "clear"


class Grid:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.cells = []
        self.player = Player(90, 90, self)
        self._build()
        self.view_radius = 12
        self.start_x = self.end_x = self.start_y = self.end_y = 0
        self._recalc_viewport()
        self.found_pokemon = False
        self._scatter_grass()
        self._scatter_houses()
        self.in_house = False

    def _recalc_viewport(self):
        px, py = self.player.get_position()
        r = self.view_radius
        self.start_x = px - r
        self.end_x = px + r + 1
        self.start_y = py - r + 2
        self.end_y = py + r - 2 + 1

    def _build(self):
        for y in range(self.height):
            row = []
            for x in range(self.width):
                cell = Cell(x, y, self.player)
                if random.randint(1, 20) == 5:
                    cell.make_grass_anchor()
                elif random.randint(1, 25) == 1:
                    cell.make_pokeball()
                elif random.randint(1, 80) == 2:
                    cell.make_anchor()
                elif random.randint(1, 30) == 2:
                    cell.make_stone()
                row.append(cell)
            self.cells.append(row)

    def _scatter_grass(self):
        for row in self.cells:
            for cell in row:
                if cell.is_grass_anchor():
                    self._make_grass(cell)

    def _make_grass(self, cell):
        w = random.randint(0, 3)
        h = random.randint(0, 3)
        cx, cy = cell.get_position()
        for x in range(cx - w, cx + w):
            for y in range(cy - h, cy + h):
                neighbor = self.get_cell(x, y)
                if neighbor is not None and random.randint(0, 3) != 0:
                    neighbor.make_obstacle()

    def _scatter_houses(self):
        for row in self.cells:
            for cell in row:
                if cell.is_anchor():
                    self._make_house(cell)

    def _make_house(self, cell):
        w = random.randint(1, 3)
        h = random.randint(0, 2)
        cx, cy = cell.get_position()
        for x in range(cx - w, cx + w):
            for y in range(cy - h, cy + h):
                neighbor = self.get_cell(x, y)
                if neighbor is None:
                    continue
                if x == cx and y == cy + h - 1:
                    neighbor.make_entrance()
                neighbor.make_house()

    def get_cell(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.cells[y][x]
        return None

    def check_player_pickup(self):
        for row in self.cells:
            for cell in row:
                if cell.has_pokeball() and cell.get_position() == self.player.get_position():
                    self.player.add_item("pokeball")
                    cell.remove_pokeball()
                elif cell.is_entrance() and cell.get_position() == self.player.get_position():
                    self.in_house = True

    def render(self):
        if self.in_house:
            House(self.player).render()
            self.found_pokemon = False
            return

        self.found_pokemon = False
        buffer = ""
        for y in range(self.start_y, self.end_y):
            if not (0 <= y < self.height):
                continue
            row_drawn = False
            for x in range(self.start_x, self.end_x):
                if not (0 <= x < self.width):
                    continue
                row_drawn = True
                cell = self.cells[y][x]
                if cell.is_obstacle() and self.player.get_position() == [x, y]:
                    self.found_pokemon = True
                buffer += cell.get_symbol()
            if row_drawn:
                buffer += "\n"
        os.system(CLEAR_CMD)
        print(buffer)

    def move_player(self, direction):
        x, y = self.player.get_position()
        if direction == "h" and x < self.width - 2 and not self.get_cell(x + 1, y).is_blocked():
            self.player.right()
        elif direction == "v" and x > 0 and not self.get_cell(x - 1, y).is_blocked():
            self.player.left()
        elif direction == "o" and y > 0 and not self.get_cell(x, y - 1).is_blocked():
            self.player.up()
        elif direction == "n" and y < self.height - 2 and not self.get_cell(x, y + 1).is_blocked():
            self.player.down()
        elif direction == "b":
            self.player.open_bag()
            self.render()

    def check_pokemon_encounter(self):
        if self.found_pokemon and random.randint(2, 5) == 5 and not self.player.get_repel():
            self._pokemon_encounter()

    def _pokemon_encounter(self):
        target = random.randint(1, 151)
        counter = 0
        section = 0
        pokedex = 0
        name = ability_1 = ability_2 = None
        hp = att = defense = sp_att = sp_def = speed = 0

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

        time.sleep(0.3)
        lvl = random.randint(1, 9)
        pokemon = Pokemon(name, ability_1, ability_2, int(hp), int(att), defense, sp_att, sp_def, speed, pokedex, lvl)

        pokeball_art = """
────────▄███████████▄────────
─────▄███▓▓▓▓▓▓▓▓▓▓▓███▄─────
────███▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓███────
───██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██───
──██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██──
─██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██─
██▓▓▓▓▓▓▓▓▓███████▓▓▓▓▓▓▓▓▓██
██▓▓▓▓▓▓▓▓██░░░░░██▓▓▓▓▓▓▓▓██
██▓▓▓▓▓▓▓██░░███░░██▓▓▓▓▓▓▓██
███████████░░███░░███████████
██░░░░░░░██░░███░░██░░░░░░░██
██░░░░░░░░██░░░░░██░░░░░░░░██
██░░░░░░░░░███████░░░░░░░░░██
─██░░░░░░░░░░░░░░░░░░░░░░░██─
──██░░░░░░░░░░░░░░░░░░░░░██──
───██░░░░░░░░░░░░░░░░░░░██───
────███░░░░░░░░░░░░░░░███────
─────▀███░░░░░░░░░░░███▀─────
────────▀███████████▀────────"""
        for ch in pokeball_art:
            print(ch, end="")
            sys.stdout.flush()
            time.sleep(0.0001)

        prompt = (
            f"{Back.WHITE}{Fore.RED}\n\n\n\n\nA wild pokemon attacks!\n"
            f"{pokemon}, HP: {pokemon.get_hp():.2}, lvl: {pokemon.get_lvl()}\n"
            f"attack/catch/flee - a/c/f :\n{Style.RESET_ALL}"
        )
        for ch in prompt:
            print(ch, end="")
            sys.stdout.flush()
            time.sleep(0.05)
        time.sleep(1)

        choice = ""
        while choice == "":
            choice = input("")
            if choice == "c":
                self.player.catch_pokemon(pokemon)
            elif choice == "a":
                self.player.attack_pokemon(pokemon)
            elif choice == "f":
                print(f"You got away safely{Style.RESET_ALL}")
        time.sleep(1.5)
        self.render()

    def rock_smash(self, direction):
        x, y = self.player.get_position()
        if direction == "h":
            self.get_cell(x + 1, y).smash()
        elif direction == "v":
            self.get_cell(x - 1, y).smash()
        elif direction == "o":
            self.get_cell(x, y - 1).smash()
        elif direction == "n":
            self.get_cell(x, y + 1).smash()

    def update(self, direction):
        self.move_player(direction)
        self._recalc_viewport()
        self.render()
        self.player.set_direction(direction)
        self.check_player_pickup()
        self.check_pokemon_encounter()
        sys.stdout.flush()

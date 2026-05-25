from colorama import Fore, Back, Style


class Cell:
    def __init__(self, x, y, player):
        self.x = x
        self.y = y
        self.player = player
        self.obstacle = False
        self.pokeball = False
        self.house = False
        self.anchor = False
        self.entrance = False
        self.grass_anchor = False
        self.other_trainer = False
        self.stone = False

    def is_blocked(self):
        return self.house or self.stone or self.other_trainer

    def smash(self):
        if self.stone:
            self.stone = False

    def make_stone(self):
        self.stone = True
        self.obstacle = False

    def is_stone(self):
        return self.stone

    def make_other_trainer(self):
        self.other_trainer = True

    def is_other_trainer(self):
        return self.other_trainer

    def make_grass_anchor(self):
        self.grass_anchor = True

    def is_grass_anchor(self):
        return self.grass_anchor

    def make_entrance(self):
        self.entrance = True

    def is_entrance(self):
        return self.entrance

    def make_anchor(self):
        self.anchor = True

    def is_anchor(self):
        return self.anchor

    def make_house(self):
        self.house = True

    def is_house(self):
        return self.house

    def make_obstacle(self):
        self.obstacle = True

    def is_obstacle(self):
        return self.obstacle

    def make_pokeball(self):
        self.pokeball = True
        self.obstacle = False

    def has_pokeball(self):
        return self.pokeball

    def remove_pokeball(self):
        self.pokeball = False

    def get_position(self):
        return [self.x, self.y]

    def get_symbol(self):
        if self.get_position() == self.player.get_position():
            if self.is_obstacle():
                bg, fg = Back.GREEN, Fore.GREEN
            elif self.is_entrance():
                bg, fg = Back.BLACK, Fore.GREEN
            else:
                bg, fg = Back.WHITE, Fore.WHITE
            return f"{bg}{Fore.BLUE}O{fg}▒{Style.RESET_ALL}"

        if self.other_trainer:
            return f"{Back.WHITE}{Fore.YELLOW}O▒{Style.RESET_ALL}"
        if self.entrance:
            return f"{Back.BLACK}▒▒{Style.RESET_ALL}"
        if self.house:
            return f"{Back.RED}{Fore.BLACK}▒▒{Style.RESET_ALL}"
        if self.pokeball:
            return f"{Back.WHITE}{Fore.RED}°{Fore.WHITE}▒{Style.RESET_ALL}"
        if self.obstacle:
            return f"{Back.GREEN}{Fore.BLUE}~~{Style.RESET_ALL}"
        if self.stone:
            return f"{Back.BLACK}{Fore.WHITE}^^{Style.RESET_ALL}"
        return f"{Back.WHITE}▒▒{Style.RESET_ALL}"

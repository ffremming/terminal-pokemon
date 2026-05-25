class HouseCell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.obstacle = False

    def get_symbol(self):
        return "H" if self.obstacle else "▒▒"

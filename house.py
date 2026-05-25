from house_cell import HouseCell


class House:
    def __init__(self, player):
        self.width = 10
        self.height = 10
        self.player = player
        self.grid = self._build()

    def _build(self):
        return [
            [HouseCell(x, y) for x in range(self.width)]
            for y in range(self.height)
        ]

    def render(self):
        for row in self.grid:
            for cell in row:
                print(cell.get_symbol(), end="")
            print()

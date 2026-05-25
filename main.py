from grid import Grid


def main():
    grid = Grid(100, 100)
    grid.render()

    direction = "o"
    for _ in range(1000):
        choice = input("Direction (h, v, o, n), bag (b), or enter: ")
        if choice != "":
            direction = choice
        grid.update(direction)


if __name__ == "__main__":
    main()

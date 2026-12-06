from operator import indexOf


def main():

    tiles = {}

    with open("input.txt") as file:
        for line in file:
            line = line.strip()
            tile = line.split("-")
            tiles[int(tile[0])] = set(map(int, tile[1].split(",")))

    # Complete all connections

    for tile, connections in tiles.copy().items():
        for connected_tile in connections:
            if tiles.get(connected_tile) != None:
                tiles[connected_tile].add(tile)
            else:
                tiles[connected_tile] = {tile}

    # Find the four corners
    corners = []

    for tile, connections in tiles.items():
        if len(connections) == 2:
            corners.append(tile)

    grid = [[corners[0], list(tiles[corners[0]])[0]]]

    found_corner = False
    while not found_corner:
        for neighbor in tiles[grid[0][-1]]:
            if len(tiles[neighbor]) != 4 and neighbor not in grid[0]:
                grid[0].append(neighbor)
                if neighbor in corners:
                    found_corner = True

    next_line = []
    for element in grid[0]:
        next_line.append(list(tiles[element] - set(grid[0]))[0])
    grid.append(next_line)

    for i in range(1, len(grid[0]) - 1):
        next_line = []
        for element in grid[i]:
            next_line.append(list(tiles[element] - set(grid[i]) - set(grid[i - 1]))[0])

        grid.append(next_line)

    # i am lucky and my grid is oriented somewhat correctly, and do not need to perform rotations

    markers = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    if not index_grid(2, grid)[1] > index_grid(1, grid)[1]:  # fix y-orientation
        grid.reverse()

    x_offset = markers[1][0] - index_grid(1, grid)[0]
    y_offset = markers[1][1] - index_grid(1, grid)[1]

    requested_point = index_grid(2026, grid, (x_offset, y_offset))

    print(requested_point)


def index_grid(value, grid, offset=(0, 0)):
    for i in range(len(grid)):
        if value in grid[i]:
            return (grid[i].index(value) + offset[0], i + offset[1])

    raise ValueError(f"{value} not in grid")


main()

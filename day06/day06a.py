def main():

    tiles = {}

    with open("input.txt") as file:
        for line in file:
            line = line.strip()
            tile = line.split("-")
            tiles[int(tile[0])] = set(map(int, tile[1].split(",")))

    for tile, connections in tiles.copy().items():
        for connected_tile in connections:
            if tiles.get(connected_tile) != None:
                tiles[connected_tile].add(tile)
            else:
                tiles[connected_tile] = {tile}

    # Do the thing
    #
    while len(tiles) > 1:
        edges = []

        for tile, connections in tiles.items():
            if len(connections) != 4:
                edges.append(tile)

        for tile, connections in tiles.items():
            for edge in edges:
                try:
                    connections.remove(edge)
                except KeyError:
                    pass

        for edge in edges:
            del tiles[edge]

    print(list(tiles.keys())[0])  # 1313
    # it should have been one less...

main()

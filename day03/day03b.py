def main():

    grid_width = 0
    with open("input.txt") as file:
        trees = file.read()

    grid_width = trees.find('\n')
    trees = trees.replace('\n', '')
    tree_squares = 0

    for cti in range(len(trees)):

        if trees[cti] == "#":
            current_tree = index_to_coord(cti, grid_width)

            nti = trees.find("#", cti+1)
                        
            while nti != -1:
                next_tree = index_to_coord(nti, grid_width)

                a = next_tree[0] - current_tree[0]
                b = next_tree[1] - current_tree[1]

                calc_next_tree = (next_tree[0] - b, next_tree[1] + a)
                calc_current_tree = (current_tree[0] - b, current_tree[1] + a)

                # it had to use desmos to figure this out >.<
                # https://www.desmos.com/calculator/nbbd7ufajb

                cnt = coord_to_index(calc_next_tree, grid_width)
                cct = coord_to_index(calc_current_tree, grid_width)

                if cnt in range(len(trees)) and cct in range(len(trees)) and a > 0:
                    if trees[cnt] == "#" and trees[cct] == "#":
                        tree_squares += 1
                        # print(current_tree, next_tree, calc_next_tree, calc_current_tree, "X")

                nti = trees.find("#", nti+1)
                next_tree = index_to_coord(nti, grid_width)
    
    # t! runtime
    print(tree_squares)

def index_to_coord(index, grid_width):
    return (index % grid_width, index // grid_width)

def coord_to_index(coord, grid_width):
    if coord[0] >= 0 and coord[1] >= 0:
        return coord[1] * grid_width + coord[0]
    else:
        return -1

main()

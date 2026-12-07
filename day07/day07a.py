def main():
    instructions = {}

    with open("input.txt") as f:
        for line in f:
            label, instruction = line.split(" is ")

            instructions[label] = instruction.strip()

    print(find(instructions["SHOVEL"], instructions))


def find(instruction, instructions):
    tokens = instruction.split()

    if "from" in tokens:
        x, y = tokens[0].split(",")
        x, y = int(x), int(y)

        location = tokens[2]

        position = find(instructions[location], instructions)

        return (position[0] + x, position[1] + y)

    elif "between" in tokens:
        location1 = tokens[1]
        location2 = tokens[3]

        position1 = find(instructions[location1], instructions)
        position2 = find(instructions[location2], instructions)

        return ((position1[0] + position2[0]) // 2, (position1[1] + position2[1]) // 2)

    elif "at" in tokens:
        x, y = tokens[1].split(",")
        x, y = int(x), int(y)
        return (x, y)
    else:
        raise SyntaxError


main()

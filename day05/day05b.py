def main():

    with open("input.txt") as file:
        commands = file.read().split()

    numbers = {0}
    inputs = set()

    while numbers != inputs:
        inputs = numbers.copy()
        for i in inputs:
            for c in commands:
                first = parse(i, c)
                if len(str(first)) <= 4:
                    numbers.add(first)

    print(sum(numbers))


def parse(input, command):
    if command == "[bksp]":
        input = str(input)[:-1]
        if input == "":
            return 0
        else:
            return int(input)
    elif command == "[oct]":
        return int(oct(input)[2:])
    elif command.find("/") != -1:
        return input // int(command[2:-1])
    elif command.find("*") != -1:
        return input * int(command[2:-1])
    elif command.find("->") != -1:
        return int(str(input).replace(command[1], command[4]))
    else:
        return int(str(input) + command[1:-1])


main()

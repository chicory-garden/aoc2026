def main():

    with open("input.txt") as file:
        f = file.read().replace("\n", "")

    instructions = 1
    success = False
    r = []

    while not success:
        r = []
        for i in range((len(f) // instructions) + 1):
            r.append(
                (f + (instructions * "?"))[i * instructions : (i + 1) * instructions]
            )

        success = True
        for i in range(len(r) - 1):
            for c in range(len(r[i])):
                if not (r[i][c] == r[i + 1][c] or r[i][c] == "?" or r[i + 1][c] == "?"):
                    success = False

        if not success:
            instructions += 1

        if instructions == len(f):
            success = True

    print(instructions)


main()

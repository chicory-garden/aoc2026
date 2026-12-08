def main():
    data = []
    with open("input.txt") as f:
        for line in f:
            data.append(line.split()[-1])

    seed = data[0]
    start = int(data[1])
    length = int(data[2])

    password1 = ""
    password2 = ""

    for i in range(start, start + length):
        password1 += calculate_character(seed, i - 1)
        password2 += calculate_character(seed, (i + 10**14) - 1)

    print(f"08a: {password1}")
    print(f"08b: {password2}")


def calculate_character(string: str, n: int):
    if 0 <= n < len(string):
        return string[n]
    else:
        index = n - len(string)

        # the
        super_special = int((-1 + (1 + 8 * (index)) ** 0.5) // 2)
        # secret
        step_squad = (super_special**2 + super_special) // 2
        # is here!

        offset = index - step_squad

        return calculate_character(string, (2 * super_special - offset))


main()

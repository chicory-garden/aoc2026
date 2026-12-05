def main():

    with open("input.txt") as file:
        f = file.readlines()

    instructions = 0

    LETTERS = "roygbv"

    for barcode in f:
        barcode = barcode.replace("\n", "")

        # i got sick of this and just brute forced it

        success = False
        for l in LETTERS:
            if check(l, barcode) and not success:
                instructions += 1
                success = True

        if not success:
            for l in LETTERS:
                for m in LETTERS:
                    if check(l + m, barcode) and not success:
                        instructions += 2
                        success = True

        if not success:
            for l in LETTERS:
                for m in LETTERS:
                    for n in LETTERS:
                        if check(l + m + n, barcode) and not success:
                            instructions += 3
                            success = True

        if not success:
            for l in LETTERS:
                for m in LETTERS:
                    for n in LETTERS:
                        for o in LETTERS:
                            if check(l + m + n + o, barcode) and not success:
                                instructions += 4
                                success = True

        if not success:
            for l in LETTERS:
                for m in LETTERS:
                    for n in LETTERS:
                        for o in LETTERS:
                            for p in LETTERS:
                                if check(l + m + n + o + p, barcode) and not success:
                                    instructions += 5
                                    success = True

        if not success:
            for l in LETTERS:
                for m in LETTERS:
                    for n in LETTERS:
                        for o in LETTERS:
                            for p in LETTERS:
                                for q in LETTERS:
                                    if (
                                        check(l + m + n + o + p + q, barcode)
                                        and not success
                                    ):
                                        instructions += 6
                                        success = True

        if not success:
            for l in LETTERS:
                for m in LETTERS:
                    for n in LETTERS:
                        for o in LETTERS:
                            for p in LETTERS:
                                for q in LETTERS:
                                    for r in LETTERS:
                                        if (
                                            check(l + m + n + o + p + q + r, barcode)
                                            and not success
                                        ):
                                            instructions += 7
                                            success = True

        if not success:
            print("unsupported", barcode)
            instructions += 8

    print(instructions)


def check(string, pattern):
    for i in range(len(pattern)):
        if not (string[i % len(string)] == pattern[i] or "?" == pattern[i]):
            return False
    return True


main()

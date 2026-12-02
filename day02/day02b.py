def main():
    field = "roygbvroygbv"
    distance = 0
    cursor = 'r'

    with open("input.txt") as file:
        program = file.read().strip()

    new_program = ""

    for token in "rvbgyo":
        new_program += token * program.count(token)

    for token in new_program:
        start_slice = field.index(cursor)

        field_slice = field[start_slice+1:start_slice+7]

        distance += field_slice.index(token) + 1

        cursor = token
    
    print(distance)
    
main()

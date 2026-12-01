

def main():
    with open("input.txt") as file:
        data = file.read().split()

    counts = {}

    for key in set(data):

        key_count = data.count(key)

        if key_count not in counts:
            counts[key_count] = [int(key)]
        else:
            counts[key_count].append(int(key))

    max_factors = []
    min_factors = []

    while len(max_factors) < 3:
        max_count = max(counts.keys())
        max_factors += counts.pop(max_count)

    while len(min_factors) < 3:
        min_count = min(counts.keys())
        min_factors += counts.pop(min_count)
 
    max3_product = max_factors[0] * max_factors[1] * max_factors[2]
    min3_product = min_factors[0] * min_factors[1] * min_factors[2]
    
    print(max3_product, min3_product)
    
main()

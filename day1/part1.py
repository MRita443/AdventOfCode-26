import functools

def multiply_most_common(n: int, numbers: list[str]):
    count_dict = {}
    for number in numbers:
        current_count = count_dict.get(number, 0)
        count_dict[number] = current_count + 1

    counts = count_dict.items()
    counts = sorted(counts, key=lambda item: item[1],reverse=True)

    relevant_counts = counts[:n]
    return functools.reduce(lambda n, y: n * int(y[0]), relevant_counts, 1)


f = open('day1/part1-input2.txt', 'r')
input = f.read().splitlines()
f.close()

print(multiply_most_common(3, list(input)))
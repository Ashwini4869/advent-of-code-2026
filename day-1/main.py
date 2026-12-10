import math
from collections import Counter

INPUT_FILE = "input.txt"


def read_file(filename: str = INPUT_FILE) -> list[int]:
    with open(filename) as file:
        id_list = [int(line.strip()) for line in file]
    return id_list


def product_of_most_common_ids(id_list: list[int]):
    counts = Counter(id_list)
    most_common_ids = [item[0] for item in counts.most_common(3)]
    return math.prod(most_common_ids)


def product_of_least_common_ids(id_list: list[int]):
    counts = Counter(id_list)
    least_common_ids = [item[0] for item in counts.most_common()[:-4:-1]]
    return math.prod(least_common_ids)


if __name__ == "__main__":
    id_list = read_file()
    print(product_of_most_common_ids(id_list))
    print(product_of_least_common_ids(id_list))

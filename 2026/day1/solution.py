from collections import Counter
from math import prod


def parse_item_id(line: str) -> int:
    return int(line.strip())


def parse_item_ids(filename: str) -> list[int]:
    with open(filename, "r") as file_:
        return [parse_item_id(line) for line in file_]


def check_n_frequent(n: int, item_ids: list[int], reverse: bool) -> list[int]:
    counter = Counter(item_ids)
    return [
        item_id
        for (item_id, _), _ in zip(
            sorted(counter.items(), key=lambda x: x[1], reverse=reverse), range(n)
        )
    ]


def prod_most_often(item_ids: list[int]) -> int:
    return prod(item_ids)


if __name__ == "__main__":
    item_ids = parse_item_ids("sample.txt")
    n_most_frequent = check_n_frequent(3, item_ids, True)
    print(prod_most_often(n_most_frequent))

    item_ids = parse_item_ids("input.txt")
    n_most_frequent = check_n_frequent(3, item_ids, True)
    print(prod_most_often(n_most_frequent))

    item_ids = parse_item_ids("sample.txt")
    n_least_frequent = check_n_frequent(3, item_ids, False)
    print(prod_most_often(n_least_frequent))

    item_ids = parse_item_ids("input.txt")
    n_least_frequent = check_n_frequent(3, item_ids, False)
    print(prod_most_often(n_least_frequent))

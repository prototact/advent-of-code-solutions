from operator import add, mul
from collections.abc import Callable
from functools import reduce

OPERATIONS = [add, mul]


def concat(value: int, other: int) -> int:
    return int(str(value) + str(other))


def is_possible(
    test_value: int,
    values: list[int],
    operations: list[Callable[[int, int], int]] = OPERATIONS,
) -> bool:
    return any(
        init == test_value
        for init in reduce(
            lambda inits, value: [
                op(init_, value) for init_ in inits for op in operations
            ],
            values[1:],
            [values[0]],
        )
    )


def sum_possible_tests(
    tests: list[tuple[int, list[int]]],
    operations: list[Callable[[int, int], int]] = OPERATIONS,
):
    return sum(
        test_value
        for test_value, values in tests
        if is_possible(test_value, values, operations=operations)
    )


def read_tests(filename: str) -> list[tuple[int, list[int]]]:
    tests: list[tuple[int, list[int]]] = []
    with open(filename) as file:
        for line in map(str.strip, file.readlines()):
            first, rest = line.split(":")
            test_value = int(first)
            values = [int(num) for num in rest.strip().split()]
            tests.append((test_value, values))
    return tests


if __name__ == "__main__":
    tests = read_tests("sample.txt")
    print(sum_possible_tests(tests))
    print(sum_possible_tests(tests, operations=OPERATIONS + [concat]))

    tests = read_tests("input.txt")
    print(sum_possible_tests(tests))
    print(sum_possible_tests(tests, operations=OPERATIONS + [concat]))

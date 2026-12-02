from collections.abc import Callable


def parse_code_ranges(filename: str) -> list[range]:
    with open(filename, "r") as file:
        line = file.readline().strip()
        codes: list[range] = []
        for code_range in line.strip().split(","):
            left, right = code_range.split("-")
            rng = range(int(left), int(right) + 1)
            codes.append(rng)
    return codes


def is_invalid(code: int) -> bool:
    code_num = str(code)
    len_ = len(code_num)
    if len_ % 2 == 1:
        return False
    return code_num[: len_ // 2] == code_num[len_ // 2 :]


def is_multi_invalid(code: int) -> bool:
    code_num = str(code)
    len_ = len(code_num)
    for size in range(1, len_ // 2 + 1):
        pattern = code_num[:size]
        if (len_ % size) != 0:
            continue
        times = len_ // size
        if pattern * times == code_num:
            return True
    return False


def find_invalid_codes(
    codes: list[range], is_invalid: Callable[[int], bool]
) -> list[int]:
    return [code for code_rng in codes for code in code_rng if is_invalid(code)]


if __name__ == "__main__":
    codes = parse_code_ranges("sample.txt")
    invalids = find_invalid_codes(codes, is_invalid)
    print(sum(invalids))
    multi_invalids = find_invalid_codes(codes, is_multi_invalid)
    print(sum(multi_invalids))

    codes = parse_code_ranges("input.txt")
    invalids = find_invalid_codes(codes, is_invalid)
    print(sum(invalids))
    multi_invalids = find_invalid_codes(codes, is_multi_invalid)
    print(sum(multi_invalids))

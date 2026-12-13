from itertools import cycle, chain
from collections.abc import Iterable, Generator


COLORS = "roygbv"


def take(itr: Iterable[str], n: int) -> str:
    return str(c for _, c in zip(range(n), itr))


def pattern_fits(masked_barcode: str, pattern: str) -> bool:
    for p, m in zip(cycle(pattern), masked_barcode):
        if m != "?" and p != m:
            return False
    return True


def fill_in_color(pattern: str, color: str, position: int) -> str:
    return pattern[:position] + color + pattern[position + 1 :]


def fill_pattern(
    pattern: str, colors: str, position: int
) -> Generator[str, None, None]:
    if position == len(pattern):
        yield pattern
    elif pattern[position] != "?":
        yield from fill_pattern(pattern, colors, position + 1)
    elif pattern[position] == "?":
        for color in colors:
            new_patern = fill_in_color(pattern, color, position)
            yield from fill_pattern(new_patern, colors, position + 1)


def find_pattern(masked_barcode: str, colors: str) -> int:
    length = len(masked_barcode)
    for instructions in range(1, length + 1):
        masked_pattern = masked_barcode[:instructions]
        for pattern in fill_pattern(masked_pattern, colors, 0):
            if pattern_fits(masked_barcode, pattern):
                return instructions
    return 0


def find_patterns(filename: str, colors: str) -> list[int]:
    with open(filename, "r") as file:
        return [find_pattern(line.strip(), colors) for line in file.readlines()]


def check_against_next(pattern: str, barcode: str) -> bool:
    for p, c in zip(cycle(pattern), barcode):
        if p != "?" and c != "?" and p != c:
            return False
        elif p == "?" and c != "?":
            continue
    return True


def fill_pattern_eager(
    masked_pattern: str,
    masked_barcode: str,
    colors: str,
) -> str | None:
    pattern = masked_pattern
    position = None
    cur_colors = iter(colors)
    while pattern.find("?") != -1:
        if position is None:
            next_pattern = pattern
        else:
            # revert
            next_pattern = next_pattern[:position] + masked_pattern[position:]

        pos = next_pattern.find("?")
        try:
            color = next(cur_colors)
        except StopIteration:
            return None
        next_pattern = fill_in_color(next_pattern, color, pos)
        if check_against_next(next_pattern, masked_barcode):
            # print(next_pattern)
            pattern = next_pattern
            position = None
            cur_colors = iter(colors)
        else:
            # print(f"failure with {next_pattern}, reverting")
            position = pos
    return pattern


def find_big_pattern_(masked_barcode: str, colors: str) -> int:
    length = len(masked_barcode)
    pattern = None
    for instructions in range(1, length + 1):
        masked_pattern = masked_barcode[:instructions]
        pattern = fill_pattern_eager(masked_pattern, masked_barcode, colors)
        if pattern is not None and pattern_fits(masked_barcode, pattern):
            break
    return len(pattern) if pattern is not None else 0


def find_big_pattern(filename: str, colors: str) -> int:
    with open(filename, "r") as file:
        big_pattern = "".join(chain(line.strip() for line in file.readlines()))
    return find_big_pattern_(big_pattern, colors)


if __name__ == "__main__":
    total_instructions = find_patterns("sample.txt", COLORS)
    print(sum(total_instructions))
    big_instruction = find_big_pattern("sample2.txt", COLORS)
    print(big_instruction)

    total_instructions = find_patterns("input.txt", COLORS)
    print(sum(total_instructions))
    big_instruction = find_big_pattern("input.txt", COLORS)
    print(big_instruction)

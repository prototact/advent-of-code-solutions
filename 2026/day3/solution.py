from dataclasses import dataclass


@dataclass(frozen=True)
class Square:
    top_left: tuple[int, int]
    top_right: tuple[int, int]
    bottom_left: tuple[int, int]
    bottom_right: tuple[int, int]

    def __eq__(self, other) -> bool:
        return (
            self.top_left == other.top_left
            and self.top_right == other.top_right
            and self.bottom_left == other.bottom_left
            and self.bottom_right == other.bottom_right
        )

    def __hash__(self) -> int:
        return hash(
            (*self.top_left, *self.top_right, *self.bottom_left, *self.bottom_right)
        )


def find_squares(forest: list[str]) -> list[Square]:
    squares: list[Square] = []
    width = len(forest)
    depth = len(forest[0])
    for i, line in enumerate(forest):
        for j, point in enumerate(line):
            if point == ".":
                continue
            else:
                remaining_line = line[j + 1 :]
                for k, other_point in enumerate(remaining_line):
                    if (
                        other_point == "#"
                        and i + k + 1 < width
                        and forest[i + k + 1][j] == "#"
                        and j + k + 1 < depth
                        and forest[i + k + 1][j + k + 1] == "#"
                    ):
                        square = Square((i, j), (i, j + k), (i + k, j), (i, j + k))
                        squares.append(square)

    return squares


def find_rotated_squares(forest: list[str]) -> set[frozenset[tuple[int, int]]]:
    squares: set[frozenset[tuple[int, int]]] = set()
    width = len(forest)
    depth = len(forest[0])
    for i, line in enumerate(forest):
        for j, point in enumerate(line):
            if point == ".":
                continue
            else:
                for next_i in range(0, width - i):
                    for next_j in range(0, depth - j):
                        if next_i == 0 and next_j == 0:
                            continue
                        base_vector_x = (next_i, next_j)
                        base_vector_y = (next_j, -next_i)
                        base_vector_xy = (next_i + next_j, next_j - next_i)
                        x1 = base_vector_x[0]
                        x2 = base_vector_x[1]
                        y1 = base_vector_y[0]
                        y2 = base_vector_y[1]
                        xy1 = base_vector_xy[0]
                        xy2 = base_vector_xy[1]
                        if (
                            0 <= i + x1 < width
                            and 0 <= j + x2 < depth
                            and forest[i + x1][j + x2] == "#"
                            and 0 <= i + y1 < width
                            and 0 <= j + y2 < depth
                            and forest[i + y1][j + y2] == "#"
                            and 0 <= i + xy1 < width
                            and 0 <= j + xy2 < depth
                            and forest[i + xy1][j + xy2] == "#"
                        ):
                            square = frozenset(
                                [
                                    (i, j),
                                    (i + x1, j + x2),
                                    (i + y1, j + y2),
                                    (i + xy1, j + xy2),
                                ]
                            )
                            squares.add(square)

    return squares


def parse_forest(filename: str) -> list[str]:
    with open(filename, "r") as file:
        forest = [line.strip() for line in file.readlines()]
    return forest


if __name__ == "__main__":
    forest = parse_forest("sample.txt")
    squares = find_squares(forest)
    print(len(squares))
    rotated_squares = find_rotated_squares(forest)
    print((len(rotated_squares)))
    print(rotated_squares)

    forest = parse_forest("input.txt")
    squares = find_squares(forest)
    print(len(squares))
    rotated_squares = find_rotated_squares(forest)
    print(len(rotated_squares))

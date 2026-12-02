from enum import Enum
from itertools import cycle
from collections import Counter


class Waypoint(Enum):
    RED = 1
    ORANGE = 2
    YELLOW = 3
    GREEN = 4
    BLUE = 5
    VIOLET = 6

    @staticmethod
    def from_string(char: str) -> "Waypoint":
        match char:
            case "r":
                return Waypoint.RED
            case "o":
                return Waypoint.ORANGE
            case "y":
                return Waypoint.YELLOW
            case "g":
                return Waypoint.GREEN
            case "b":
                return Waypoint.BLUE
            case "v":
                return Waypoint.VIOLET
        raise ValueError(f"Unknown waypoint {char}")


def distance(start: Waypoint, end: Waypoint) -> int:
    waypoints = list(Waypoint)
    cycle_ = cycle(waypoints)
    dist = 0
    start_counting = False
    for waypoint in cycle_:
        if not start_counting and waypoint == start:
            start_counting = True
            continue
        if start_counting and waypoint == end:
            dist += 1
            break
        elif start_counting:
            dist += 1
    return dist


def calculate_total_distance(route: list[Waypoint]) -> int:
    current = Waypoint.RED
    total_distance = 0
    for waypoint in route:
        total_distance += distance(current, waypoint)
        current = waypoint
    return total_distance


def get_max_distance(
    current: Waypoint, choices: set[Waypoint]
) -> tuple[int, Waypoint | None]:
    choice = None
    max_dist = 0
    for next_ in choices:
        dist = distance(current, next_)
        if max_dist < dist:
            max_dist = dist
            choice = next_
    return max_dist, choice


def calculate_rearranged_distance(route: list[Waypoint]) -> int:
    cnt = Counter(route)
    current = Waypoint.RED
    total_distance = 0
    while cnt:
        choices = set(cnt.keys())
        dist, next_ = get_max_distance(current, choices)
        total_distance += dist
        if next_ is not None:
            current = next_
            cnt[next_] -= 1
            if cnt[next_] == 0:
                del cnt[next_]
    return total_distance


def parse_route(filename: str) -> list[Waypoint]:
    with open(filename, "r") as file:
        route = [Waypoint.from_string(char) for char in file.readline().strip()]
    return route


if __name__ == "__main__":
    route = parse_route("sample.txt")
    print(calculate_total_distance(route))
    print(calculate_rearranged_distance(route))

    route = parse_route("sample2.txt")
    print(calculate_total_distance(route))
    print(calculate_rearranged_distance(route))

    route = parse_route("input.txt")
    print(calculate_total_distance(route))
    print(calculate_rearranged_distance(route))

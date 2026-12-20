from dataclasses import dataclass
from abc import abstractmethod
import re
from collections.abc import Generator
from itertools import product

NUMBER = re.compile(r"\[\d+\]")
MULTIPLY = re.compile(r"\[\*\d+\]")
DIVIDE = re.compile(r"\[/\d+\]")
REPLACE = re.compile(r"\[\d+\->\d+\]")
OCT = re.compile(r"\[oct\]")
BKSP = re.compile(r"\[bksp\]")


@dataclass
class Button:
    @abstractmethod
    def calculate(self, current_value: int) -> int:
        return NotImplemented

    @classmethod
    @abstractmethod
    def create(cls, text: str) -> "Button":
        return NotImplemented


@dataclass
class Number(Button):
    value: int

    def calculate(self, current_value: int) -> int:
        val = 10 * current_value + self.value
        if val >= 10000:
            return current_value
        return val

    @classmethod
    def create(cls, text: str) -> "Number":
        nested = text[1:-1]
        value = int(nested)
        return cls(value)


@dataclass
class Multiply(Button):
    value: int

    def calculate(self, current_value: int) -> int:
        val = current_value * self.value
        if val >= 10000:
            return current_value
        return val

    @classmethod
    def create(cls, text: str) -> "Multiply":
        nested = text[2:-1]
        value = int(nested)
        return cls(value)


@dataclass
class Divide(Button):
    value: int

    def calculate(self, current_value: int) -> int:
        return current_value // self.value

    @classmethod
    def create(cls, text: str) -> "Divide":
        nested = text[2:-1]
        value = int(nested)
        return cls(value)


@dataclass
class Replace(Button):
    value: int
    other_value: int

    def calculate(self, current_value: int) -> int:
        number = str(current_value)
        number = number.replace(str(self.value), str(self.other_value))
        return int(number)

    @classmethod
    def create(cls, text: str) -> "Replace":
        nested = text[1:-1]
        values = nested.split("->")
        value = int(values[0])
        other_value = int(values[1])
        return cls(value, other_value)


@dataclass
class Oct(Button):
    def calculate(self, current_value: int) -> int:
        number = oct(current_value)
        number = number[2:]
        if int(number) >= 10000:
            return current_value
        return int(number)

    @classmethod
    def create(cls, text: str) -> "Oct":
        return cls()


@dataclass
class Bksp(Button):
    def calculate(self, current_value: int) -> int:
        number = str(current_value)
        number = number[:-1]
        if len(number) == 0:
            return 0
        return int(number)

    @classmethod
    def create(cls, text: str) -> "Bksp":
        return cls()


def parse_button(text: str) -> "Button":
    if NUMBER.match(text) is not None:
        return Number.create(text)
    elif MULTIPLY.match(text) is not None:
        return Multiply.create(text)
    elif DIVIDE.match(text) is not None:
        return Divide.create(text)
    elif REPLACE.match(text) is not None:
        return Replace.create(text)
    elif OCT.match(text) is not None:
        return Oct.create(text)
    elif BKSP.match(text) is not None:
        return Bksp.create(text)
    raise ValueError(f"Unknown pattern {text}")


def parse_buttons(filename: str) -> list[Button]:
    with open(filename, "r") as file:
        texts = file.readline().strip().split(" ")
        buttons = [parse_button(text) for text in texts]
    return buttons


def generate_buttons(
    buttons: list[Button], r: int
) -> Generator[list[Button], None, None]:
    for size in range(1, r + 1):
        for pr in product(buttons, repeat=size):
            yield list(pr)


def calculate_all_numbers(buttons: list[Button], at_most: int) -> set[int]:
    final_numbers: set[int] = set()
    for subbuttons in generate_buttons(buttons, at_most):
        current_value = 0
        for button in subbuttons:
            current_value = button.calculate(current_value)
        final_numbers.add(current_value)
    return final_numbers


def calculate_all_numbers_unbounded(buttons: list[Button]) -> set[int]:
    shell: list[int] = [0]
    membership: set[int] = set([0])
    while shell:
        next_shell: list[int] = []
        for value in shell:
            for button in buttons:
                new_value = button.calculate(value)
                if new_value not in membership:
                    next_shell.append(new_value)
                    membership.add(new_value)
        shell = next_shell

    return membership


if __name__ == "__main__":
    buttons = parse_buttons("sample.txt")
    numbers = calculate_all_numbers(buttons, 3)
    print(sum(numbers))
    numbers = calculate_all_numbers_unbounded(buttons)
    print(sum(numbers))

    buttons = parse_buttons("input.txt")
    numbers = calculate_all_numbers(buttons, 3)
    print(sum(numbers))
    numbers = calculate_all_numbers_unbounded(buttons)
    print(sum(numbers))

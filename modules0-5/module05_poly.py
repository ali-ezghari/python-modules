#!/usr/bin/env python3


# ? just explanation
# from abc import ABC, abstractmethod


# class Animal(ABC):
#     @abstractmethod
#     def make_sound(self):
#         pass

#     @property
#     @abstractmethod
#     def say_hi(self):
#         pass

#     def move(self):
#         return "moves"


# class Dog(Animal):
#     def make_sound(self):
#         return "bark"


# def main() -> None:
#     dog = Dog()
#     print(dog.make_sound())
#     print(dog.move())


# if __name__ == "__main__":
#     main()

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex00

from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        pass


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        try:
            int(data)
        except Exception:
            return False

    def ingest(self, data: int | float | list[int | float]):
        if self.validate(data) == False:
            raise ValueError("Improper numeric data")


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        pass


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        pass


def main() -> None:
    pass


if __name__ == "__main__":
    main()

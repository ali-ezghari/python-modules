from typing import Callable, Any
from functools import wraps
from time import perf_counter


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wraper(*args):
        print(f"Casting {func.__name__}")
        start_time = perf_counter()
        results = func(*args)
        end_time = perf_counter()
        print(f"Spell completed in {end_time - start_time:.3f} seconds")
        return results

    return wraper


def power_validator(min_power: int) -> Callable:
    def wraper(*args):
        print(f"Casting {func.__name__}")
        start_time = perf_counter()
        results = func(*args)
        end_time = perf_counter()
        print(f"Spell completed in {end_time - start_time:.3f} seconds")
        return results


# def retry_spell(max_attempts: int) -> Callable:
#     pass


# class MageGuild:
#     @staticmethod
#     def validate_mage_name(name: str) -> bool:
#         pass

#     def cast_spell(self, spell_name: str, power: int) -> str:
#         pass


def fireball():
    print("Boom")


if __name__ == "__main__":
    decorated = spell_timer(fireball)
    decorated()


# def decorator(func):

#     @wraps(func)
#     def wrapper():
#         print("Before")

#         print(func.__name__)
#         result = func()

#         print("After")

#         return result

#     return wrapper


# @decorator
# def fireball():
#     print("Boom")


# # fireball()
# print(fireball.__name__)

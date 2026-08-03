from functools import reduce, partial, lru_cache, singledispatch
import operator
from typing import Callable, Any


def spell_reducer(spells: list[int], operation: str) -> int:
    ops = {"add": operator.add, "multiply": operator.mul, "max": max, "min": min}

    return reduce(ops[operation], spells)


# def enchant(power, element, target):
#     return f"attacked {target} with {element}, and reduced {power} HP"
def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire: Callable = partial(base_enchantment, power=50, element="fire")
    ice: Callable = partial(base_enchantment, power=50, element="ice")
    light: Callable = partial(base_enchantment, power=50, element="Lightning")

    return {"fire": fire, "ice": ice, "light": light}


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def base_func(spell_type: Any):
        return f"Unknown spell type {spell_type}"

    @base_func.register(int)
    def _1(n: int) -> str:
        return f"{n} damage"

    @base_func.register(str)
    def _1(n: str) -> str:
        return n

    @base_func.register(list)
    def _1(n: list) -> str:
        return f"{len(n)} spells"

    return base_func


if __name__ == "__main__":
    pass
    # print(spell_reducer([10, 20, 40], "max"))

    # mydics = partial_enchanter(enchant)
    # print(mydics["fire"](target="Dragon"))

    # print(memoized_fibonacci(50))

    spell_dis = spell_dispatcher()
    print(spell_dis(100))
    print(spell_dis("Fireball"))
    print([1, 2, 3])


# ################################# for explanation
# def enchant(power, element, target):
#     return f"attacked {target} with {element}, and reduced {power} HP"
# if __name__ == "__main__":
#     # print(spell_reducer([10, 20, 40], "max"))

#     print(enchant(50, "fire", "Dragon"))

#     fire_spell = partial(enchant, power=50, element="fire")

#     print(fire_spell(target="Dragon"))

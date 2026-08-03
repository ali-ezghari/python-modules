from typing import Callable


def mage_counter() -> Callable:
    count: int = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable:
    in_power: int = initial_power

    def accumulator(in_po):
        nonlocal in_power
        in_power += in_po
        return in_power

    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    encha_to_remember = enchantment_type

    def encha_fac(item_name: str) -> str:
        nonlocal encha_to_remember
        return f"{enchantment_type} {item_name}"

    return encha_fac


def memory_vault() -> dict[str, Callable]:
    vault = {}

    def store(key, value):
        vault[key] = value

    def recall(key):
        return vault[key]

    return {"store": store, "recall": recall}


if __name__ == "__main__":
    # counter: Callable = mage_counter()
    # print(counter())
    # print(counter())

    # acc = spell_accumulator(100)
    # print(acc(20))
    # print(acc(100))

    # fire = enchantment_factory("Flaming")
    # print(fire("Sword"))
    vault = memory_vault()
    # print(vault["store"]())
    vault["store"]("secret", 42)
    print(vault["recall"]("secret"))


# def outer():
#     x = 10

#     def inner():
#         nonlocal x
#         x += 1
#         return x

#     return inner


# f = outer()
# print(f())

from ..elements import create_earth
from alchemy.potions import strength_potion


def lead_to_gold() -> str:
    return f"Recipe transmuting Lead to Gold: brew ’{create_earth()}’ and ’{strength_potion()}’ mixed with ’[created fire]’"


print(lead_to_gold())

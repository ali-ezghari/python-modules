from typing import Callable

# def spell(target: str, power: int) -> str:
#     return f"Heal restores {target} for {power} HP"


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} HP"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def spell_call(target: str, power: int) -> tuple[str, str]:
        return tuple([spell1(target, power), spell2(target, power)])

    return spell_call


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def nestedfunc(*args):
        return base_spell(args[0], args[1])

    return nestedfunc


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def caster(*args):
        if condition(*args):
            return spell(*args)
        return "Spell fizzled"

    return caster


def spell_sequence(spells: list[Callable]) -> Callable:
    def caster(*args) -> list[str]:
        return [spell(*args) for spell in spells]

    return caster


if __name__ == "__main__":
    # combined = spell_combiner(fireball, heal)
    # print(combined("Enemy2", 10))

    # mega_fireball = power_amplifier(fireball, 10)
    # print(mega_fireball("enemy2", 3))

    # castt = conditional_caster(lambda target, power: True, fireball)
    # print(castt("Alies", 12))

    spells = [fireball, heal]
    spell_caster = spell_sequence(spells)
    print(spell_caster("ALiiiii", 20))

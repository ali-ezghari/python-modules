from elements import create_air, create_earth

def healing_potion() -> str:
    return f"Healing potion brewed with’{create_earth()}’ and ’{create_air()}"


def strength_potion() -> str:
    return "Strength potion brewed with ’[created fire element]’ and ’[created water element]"

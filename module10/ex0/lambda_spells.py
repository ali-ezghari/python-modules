import typing


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    ret = sorted(artifacts, key=lambda item: item["power"], reverse=True)
    return ret


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    ret = list(filter(lambda item: int(item["power"]) >= min_power, mages))
    return ret


def spell_transformer(spells: list[str]) -> list[str]:
    ret = list(map(lambda item: "* " + item + " *", spells))
    return ret


def mage_stats(mages: list[dict]) -> dict:
    ret: dict[int, int, float] = {}

    ret[0] = min(mages, key=lambda item: item["power"])
    ret[1] = max(mages, key=lambda item: item["power"])
    ret[2] = round(sum(item["power"] for item in mages) / len(mages), 2)

    return ret


if __name__ == "__main__":
    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
        {"name": "Magic Ring", "power": 70, "type": "ring"},
    ]
    mages = [
        {"name": "Ali", "power": 90},
        {"name": "John", "power": 45},
        {"name": "Emma", "power": 81},
    ]
    spells: list[str] = ["fireball", "heal", "shield"]

    # print(artifact_sorter(artifacts))

    # print(power_filter(mages, 50))

    # print(spell_transformer(spells))

    print(mage_stats(mages))

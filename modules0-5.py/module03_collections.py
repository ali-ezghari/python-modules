#!/usr/bin/env python3

# from sys import argv # importing only a single function or method from the module

# import sys as something # this is for naming a module

# from sys import argv


# def main() -> None:
#     print("=== Command Quest ===")
#     _len: int = len(argv)
#     print(f"Program name: {argv[0]}")
#     if _len == 1:
#         print("No arguments Provided!")
#     else:
#         print(f"Arguments received: {_len - 1}")
#     for i in range(1, _len):
#         print(f"Argument {i}: {argv[i]}")
#     print(f"Total arguments: {_len}")

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex01


# from sys import argv


# def main() -> None:
#     print("=== Player Score Analytics ===")
#     players_scores: list = []

#     for i in range(1, len(argv)):
#         try:
#             players_scores.append(int(argv[i]))
#         except ValueError:
#             print(f"Invalid parameter: '{argv[i]}'")

#     if len(players_scores) < 1:
#         print("No scores provided. Usage: python3 program.py <score1> <score2> ...")
#         return None

#     print(f"Total Players: {len(players_scores)}")
#     print(f"Total score: {sum(players_scores)}")
#     print(f"Average score: {sum(players_scores) / len(players_scores)}")
#     print(f"High score: {max(players_scores)}")
#     print(f"Low score: {min(players_scores)}")

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex02

# from sys import argv
# import math


# def get_float(prompt: str) -> float:
#     while True:
#         try:
#             return float(input(prompt))
#         except ValueError:
#             print("Please enter a valid number.")


# def get_player_pos() -> tuple[float, float, float]:
#     x = get_float("Enter the x coordinate: ")
#     y = get_float("Enter the y coordinate: ")
#     z = get_float("Enter the z coordinate: ")

#     return x, y, z


# def main() -> None:
#     print("=== Player Score Analytics ===")

#     print("\nGet a first set of coordinates")
#     coord1: tuple[float, float, float] = get_player_pos()

#     print(f"Got a first tuple: {coord1}")
#     print(f"It includes: X={coord1[0]}, Y={coord1[1]}, Z={coord1[2]}")
#     distance: float = math.sqrt(
#         (0 - coord1[0]) ** 2 + (0 - coord1[1]) ** 2 + (0 - coord1[2]) ** 2
#     )
#     print(f"Distance to center: {round(distance, 4)}")

#     print("\nGet a second set of coordinates")
#     coord2: tuple[float, float, float] = get_player_pos()
#     distance: float = math.sqrt(
#         (coord2[0] - coord1[0]) ** 2
#         + (coord2[1] - coord1[1]) ** 2
#         + (coord2[2] - coord1[2]) ** 2
#     )
#     print(f"Distancebetween the 2 sets of coordinates: {round(distance, 4)}")


# if __name__ == "__main__":
#     main()


# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex03

# import random


# def gen_player_achievements() -> set[str]:
#     ach_set: set[str] = {
#         "Bonus Hunter 1",
#         "Bonus Hunter 2",
#         "Code Explorer 1",
#         "Code Explorer 2",
#         "Happy 42nd Day!",
#         "I don't know!",
#         "I have no idea what I'm doing",
#         "I'm reliable !",
#         "It's a rich man's world 1",
#         "Rigorous Basterd 1",
#         "Welcome, Learner !",
#         "Active Alumni",
#         "Advanced Slayer 1",
#         "All for One 1",
#         "Ambassador",
#     }
#     ach_len: int = random.randint(6, 9)
#     return set(random.sample(list(ach_set), ach_len))


# def main() -> None:
#     print("=== Achievement Tracker System ===")

#     players: list[tuple[str, set[str]]] = [
#         ("Ali", gen_player_achievements()),
#         ("Ahmed", gen_player_achievements()),
#         ("Aziz", gen_player_achievements()),
#     ]

#     for p_name, p_ach in players:
#         print(f"Player {p_name}: {p_ach}")

#     """ distinct achievement """
#     distinct_achievement: set[str] = players[0][1] | players[1][1] | players[2][1]
#     # distinct_achievement: set[str] = players[0][1].union(
#     #     players[1][1], players[2][1]
#     # )

#     """ common achievement """
#     common_achievments: set[str] = players[0][1] & players[1][1] & players[2][1]
#     # common_achievments2: set[str] = players[0][1].intersection(
#     #     players[1][1], players[2][1]
#     # )

#     print(f"All distinct achievements: {distinct_achievement}")
#     print(f"Common achievements: {common_achievments}")

#     print(f"Only {players[0][0]} has: {players[0][1] - players[1][1] - players[2][1]}")
#     print(f"Only {players[1][0]} has: {players[1][1] - players[0][1] - players[2][1]}")
#     print(f"Only {players[2][0]} has: {players[2][1] - players[0][1] - players[1][1]}")

# if __name__ == "__main__":
#     main()

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex04

# import sys


# def main() -> None:
#     my_dict: dict[str, int] = {
#         "Sword": 1,
#         "potion": 5,
#         "shield": 2,
#         "armor": 3,
#         "helmet": 1,
#     }
#     total_quantity: int = sum(my_dict.values())
#     print(f"Got invetory: {my_dict}")
#     print(f"Item list: {list(my_dict)}")
#     print(f"Total quantiy of the {len(my_dict)} items: {total_quantity}")

#     for name, quantity in my_dict.items():
#         print(f"Item {name} represents {round((quantity / total_quantity) * 100, 1)}%")

#     my_dict.update({"magic_item": 1})

#     print(f"Updated inventory: {my_dict}")


# if __name__ == "__main__":
#     main()

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex05

# from typing import Iterator
# import random


# def gen_event() -> Iterator[tuple[str, str]]:
#     names = [
#         "Emma",
#         "Olivia",
#         "Sophia",
#         "Liam",
#         "Noah",
#         "Oliver",
#         "James",
#         "Lucas",
#         "Henry",
#         "Ava",
#         "Sylas",
#         "Lyra",
#         "Thalia",
#         "Kaelen",
#         "Elowen",
#         "Thorin",
#         "Sigrid",
#         "Zephyr",
#         "Seraphina",
#         "Orion",
#         "Nova",
#         "Vesper",
#         "Eris",
#         "Nyx",
#         "Jax",
#         "Zane",
#         "Dax",
#         "Silas",
#         "Kael",
#         "Jinx",
#         "Aria",
#         "Mateo",
#         "Elena",
#         "Ezra",
#         "Maya",
#         "Leo",
#         "Amara",
#         "Zion",
#         "Kai",
#         "Mila",
#         "Arjun",
#         "Zara",
#         "Kenji",
#         "Fatima",
#         "Chloe",
#         "Silas",
#         "Freya",
#         "Asher",
#         "Iris",
#         "Finn",
#         "Gideon",
#         "Nadia",
#         "Caspian",
#         "Zuri",
#         "Roman",
#         "Maeve",
#         "Jasper",
#         "Kiara",
#         "Xavier",
#         "Sora",
#     ]
#     actions = [
#         "run",
#         "walk",
#         "sprint",
#         "jog",
#         "leap",
#         "jump",
#         "crawl",
#         "creep",
#         "tiptoe",
#         "dash",
#         "stomp",
#         "march",
#         "charge",
#         "lunge",
#         "trample",
#         "trudge",
#         "plod",
#         "bolt",
#         "skulk",
#         "prowl",
#         "catch",
#         "throw",
#         "toss",
#         "hurl",
#         "drop",
#         "place",
#         "arrange",
#         "stack",
#         "smash",
#         "break",
#         "shatter",
#         "crush",
#         "bash",
#         "pull",
#         "push",
#         "drag",
#         "lift",
#         "grab",
#         "seize",
#         "snatch",
#         "strike",
#         "slash",
#         "punch",
#         "kick",
#         "block",
#         "parry",
#         "stab",
#         "slice",
#         "jab",
#         "shoot",
#         "think",
#         "ponder",
#         "calculate",
#         "analyze",
#         "dream",
#         "imagine",
#         "look",
#         "gaze",
#         "stare",
#         "peer",
#     ]

#     while True:
#         yield (random.choice(names), random.choice(actions))


# def consume_event(my_list: list[tuple[str, str]]) -> Iterator[tuple[str, str]]:
#     while True:
#         ele: tuple[str, str] = random.choice(my_list)
#         my_list.remove(ele)
#         yield ele


# def main() -> None:
#     for i in range(1000):
#         event: tuple[str, str] = next(gen_event())
#         print(f"Event {i}: Player {event[0]} did action {event[1]}")

#     my_list: list[tuple[str, str]] = []
#     for i in range(10):
#         my_list.append((next(gen_event())))

#     print(f"Build  list of {len(my_list)} events: {my_list}")

#     for event in consume_event(my_list):
#         print(f"Got event from list: {event}")
#         print(f"Remains in list: {my_list}")
#         if len(my_list) < 1:
#             break

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex06

import random


def main() -> None:
    """comprehensions in python"""

    print("=== Game Data Alchemist ===")
    names: list[str] = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]
    capi_names: list[str] = [name.capitalize() for name in names]
    print(f"New list with all names capitalized: {capi_names}")

    al_capi_names: list[str] = [name for name in names if name == name.capitalize()]
    print(al_capi_names)

    score_dict: dict[str, int] = {name: random.randint(1, 1000) for name in capi_names}
    average_score: int = sum(score_dict.values()) / len(score_dict)
    print(score_dict)
    print(f"Score average is: {round(average_score, 2)}")

    new_disc: dict[str, int] = {
        name: score for name, score in score_dict.items() if score > average_score
    }
    print(f"High scores: {new_disc}")


if __name__ == "__main__":
    main()

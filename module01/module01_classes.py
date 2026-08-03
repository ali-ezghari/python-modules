#!/usr/bin/env python3

# ############## ex00
# def main() -> None:
#     print("=== Welcome to My Garden ===")
#     name: str = "Rose"
#     age: int = 5
#     print(f"{name}\n{age} days")
#     print("=== End of program === ")


# ############## ex01
# class Plant:
#     def __init__(self, name: str, height: float, plant_age: int):
#         self.name: str = name
#         self.height: float = height
#         self.plant_age: int = plant_age

#     def age(self) -> None:
#         self.plant_age += 1

#     def grow(self) -> None:
#         self.height += 0.8

#     def get_info(self) -> None:
#         print(f"{self.name}: {round(self.height, 1)}cm, {self.plant_age} days old")


# def main() -> None:
#     plant1: Plant = Plant("Rose", 25, 30)
#     # plant2: Plant = Plant("Black bat", 5)

#     growth: float = 0

#     print("=== Garden Plant Growth ===")
#     plant1.get_info()

#     for i in range(1, 8):

#         plant1.age()
#         plant1.grow()
#         growth += 0.8
#         print(f"=== Day {i} ===")
#         plant1.get_info()

#     print(f"Growth this week {round(growth,1 )}cm")


############## ex02
# class Plant:
#     def __init__(self, name: str, height: float, plant_age: int):
#         self.name: str = name
#         self.height: float = height
#         self.plant_age: int = plant_age

#     def age(self) -> None:
#         self.plant_age += 1

#     def grow(self) -> None:
#         self.height += 0.8

#     def show(self) -> None:
#         print(f"{self.name}: {round(self.height, 1)}cm, {self.plant_age} days old")


# def main() -> None:
#     plants: Plant = [
#         Plant("Rose", 25.0, 30),
#         Plant("Oak", 200.0, 365),
#         Plant("Cactus", 5.0, 90),
#         Plant("Sunflower", 80.0, 45),
#         Plant("Fern", 15.0, 120),
#     ]

#     print("=== Plant Factory Output ===")
#     for plant in plants:
#         plant.show()


############## ex03
# class Plant:
#     def __init__(self, name: str, height: float, plant_age: int):
#         # self._name: str = name
#         # self._height: float = height
#         # self._plant_age: int = plant_age
#         self.set_name(name)
#         self.set_height(height)
#         self.set_plant_age(plant_age)

#     def age(self) -> None:
#         self._plant_age += 1

#     def grow(self) -> None:
#         self._height += 0.8

#     def show(self) -> None:
#         print(
#             f"{self.get_name()}: {round(self.get_height(), 1)}cm, {self.get_plant_age()} days old"
#         )

#     def get_name(self) -> str:
#         return self._name

#     def get_height(self) -> float:
#         return self._height

#     def get_plant_age(self) -> int:
#         return self._plant_age

#     def set_name(self, name: str) -> None:
#         self._name = name

#     def set_height(self, height: float) -> None:
#         if height > 0:
#             self._height = height
#         else:
#             print("height cannot be negative")
#             self._height = 0

#     def set_plant_age(self, age: int) -> None:
#         if age > 0:
#             self._plant_age = age
#         else:
#             print("Age cannot be negative")
#             self._plant_age = 0


# def main() -> None:
#     plant1: Plant = Plant("Rose", 3.6, 30)
#     plant1.show()
#     # print(plant1._name)

############## ex04


# class Plant:
#     def __init__(self, name: str, height: float, plant_age: int):
#         self._name = name
#         self.set_height(height)
#         self.set_plant_age(plant_age)

#     def age(self) -> None:
#         self._plant_age += 1

#     def grow(self) -> None:
#         self._height += 0.8

#     def show(self) -> None:
#         print(
#             f"{self._name.capitalize()}: {round(self.get_height(), 1)}cm, {self.get_plant_age()} days old"
#         )

#     def get_name(self) -> str:
#         return self._name

#     def get_height(self) -> float:
#         return self._height

#     def get_plant_age(self) -> int:
#         return self._plant_age

#     def set_height(self, height: float) -> None:
#         if height > 0:
#             self._height = height
#         else:
#             print("height cannot be negative")
#             self._height = 0

#     def set_plant_age(self, age: int) -> None:
#         if age > 0:
#             self._plant_age = age
#         else:
#             print("Age cannot be negative")
#             self._plant_age = 0


# class Flower(Plant):
#     def __init__(self, name: str, height: float, plant_age: int, color: str):
#         super().__init__(name, height, plant_age)
#         self._color = color
#         self._is_blooming = False

#     def bloom(self) -> None:
#         self._is_blooming = True

#     def show(self) -> None:
#         super().show()
#         print(f"Color: {self._color}")
#         if self._is_blooming == True:
#             print("Rose is blooming beautifully!")
#         else:
#             print("Rose has not bloomed yet")


# class Tree(Plant):
#     def __init__(self, name: str, height: float, plant_age: int, trunk_diameter: float):
#         super().__init__(name, height, plant_age)
#         self._trunk_diameter = trunk_diameter

#     def produce_shade(self) -> None:
#         print(
#             f"Tree Oak now produces a shade of 200.0cm long and {round(self._trunk_diameter, 1)} wide."
#         )

#     def show(self) -> None:
#         super().show()
#         print(f"Trunk diameter: {round(self._trunk_diameter, 1)}cm")


# class Vegetable(Plant):
#     def __init__(
#         self,
#         name: str,
#         height: float,
#         plant_age: int,
#         harvest_season: str,
#     ):
#         super().__init__(name, height, plant_age)
#         self._harvest_season = harvest_season
#         self._nutritional_value = 0

#     def age(self) -> None:
#         super().age()
#         self._nutritional_value += 1

#     def show(self) -> None:
#         super().show()
#         print(f"Harvest season: {self._harvest_season.capitalize()}")
#         print(f"Nutritional value: {self._nutritional_value}")


# def main() -> None:

#     print("=== Garden Plant Types ===")

#     print("=== Flower")
#     rose: Flower = Flower("rose", 3.6, 30, "blue")
#     rose.show()
#     print("[asking the rose to bloom]")
#     rose.bloom()
#     rose.show()

#     print("=== Tree")
#     oak: Tree = Tree("oak", 3.6, 30, 5.0)
#     oak.show()
#     print("[asking the oak to produce shade]")
#     oak.produce_shade()
#     oak.show()

#     print("=== Vegetable")
#     tomato: Vegetable = Vegetable("tomato", 5, 10, "April")
#     tomato.show()
#     print("[Making tomato age and grow for 20 days]")
#     for _ in range(20):
#         tomato.age()
#         tomato.grow()

#     tomato.show()


############## ex05


class Plant:
    def __init__(self, name: str, height: float, plant_age: int):
        self._name = name
        self.set_height(height)
        self.set_plant_age(plant_age)
        self._grow_calls = 0
        self._age_calls = 0
        self._show_calls = 0

    def age(self) -> None:
        self._plant_age += 1
        self._age_calls += 1

    def grow(self) -> None:
        self._height += 0.8
        self._grow_calls += 1

    def show(self) -> None:
        self._show_calls += 1
        print(
            f"{self._name.capitalize()}: {round(self.get_height(), 1)}cm, {self.get_plant_age()} days old"
        )

    def get_name(self) -> str:
        return self._name

    def get_height(self) -> float:
        return self._height

    def get_plant_age(self) -> int:
        return self._plant_age

    def set_height(self, height: float) -> None:
        if height >= 0:
            self._height = height
        else:
            print("height cannot be negative")
            self._height = 0

    def set_plant_age(self, age: int) -> None:
        if age >= 0:
            self._plant_age = age
        else:
            print("Age cannot be negative")
            self._plant_age = 0

    @staticmethod
    def age_checker(age: int) -> bool:
        return age >= 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Uknown plant", 0.0, 0)

    def show_statistics(self) -> None:
        print(f"[statistics for {self._name.capitalize()}]")
        print(
            f"Stats: {self._grow_calls} grow, {self._age_calls} age, {self._show_calls} show"
        )


class Flower(Plant):
    def __init__(self, name: str, height: float, plant_age: int, color: str):
        super().__init__(name, height, plant_age)
        self._color = color
        self._is_blooming = False

    def bloom(self) -> None:
        self._is_blooming = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._is_blooming == True:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, plant_age: int, color: str):
        super().__init__(name, height, plant_age, color)
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds += 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


class Tree(Plant):
    def __init__(self, name: str, height: float, plant_age: int, trunk_diameter: float):
        super().__init__(name, height, plant_age)
        self._trunk_diameter = trunk_diameter
        self._produced_shades = 0

    def produce_shade(self) -> None:
        self._produced_shades += 1
        print(
            f"Tree Oak now produces a shade of 200.0cm long and {round(self._trunk_diameter, 1)} wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {round(self._trunk_diameter, 1)}cm")
        print(f"Shades {self._produced_shades}")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        plant_age: int,
        harvest_season: str,
    ):
        super().__init__(name, height, plant_age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season.capitalize()}")
        print(f"Nutritional value: {self._nutritional_value}")


def main() -> None:

    print("=== Garden Plant Types ===")

    print("=== Seed")
    sunflower: Seed = Seed("sunflower", 80, 45, "yellow")
    sunflower.show()
    sunflower.show_statistics()
    sunflower.show()
    sunflower.age()
    sunflower.show_statistics()
    # sunflower.bloom()
    # sunflower.show()


if __name__ == "__main__":
    main()

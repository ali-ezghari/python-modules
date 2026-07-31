#!/usr/bin/env python3


# class myException(BaseException):
#     pass


# def input_temperature(temp_str: str) -> None:

#     try:
#         n: int = int(temp_str)

#         if n > 40:
#             raise ValueError(f"{n}°C is too hot for plants (max 40°C)")
#         elif n < 0:
#             raise ValueError(f"{n}°C is too cold for plants (min 0°C)")
#         print(f"Temperature is now {n}°C")
#     except ValueError as e:
#         print(f"Caught input_temperature error: {e}")


# def test_temperature() -> None:
#     print("\n\nInput data is '25'")
#     input_temperature("25")
#     print("\nInput data is 'abc'")
#     input_temperature("abc")
#     print("\n\nInput data is '100'")
#     input_temperature("100")
#     print("\nInput data is '-50'")
#     input_temperature("-50")


# def main() -> None:
#     print("=== Garden Temperature ===")
#     test_temperature()
#     print("\nAll tests completed - program didn't crash!")

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@


# class GardenError(Exception):
#     def __init__(self, msg="Unknown garden error"):
#         self.msg = msg
#         super().__init__(self.msg)


# class PlantError(GardenError):
#     def __init__(self, msg="Unknown plant error"):
#         super().__init__(msg)


# class WaterError(GardenError):
#     def __init__(self, msg="Unknown water error"):
#         super().__init__(msg)


# def main() -> None:

#     print("=== Custom Garden Errors Demo ===")
#     print("testing PlantError")
#     try:
#         raise PlantError("The tomato plant is wilting!")
#     except PlantError as e:
#         print(f"Caught PlantError: {e}")

#     print("\ntesting WaterError")
#     try:
#         raise WaterError("Not enough water in the tank!")
#     except WaterError as e:
#         print(f"Caught WaterError: {e}")

#     print("\ntesting all garden errors")
#     try:
#         raise PlantError("The tomato plant is wilting!")
#     except GardenError as e:
#         print(f"Caught GardenError: {e}")
#     try:
#         raise WaterError("ThNot enough water in the tank!")
#     except GardenError as e:
#         print(f"Caught GardenError: {e}")

#     print("All custom error types work correctly!")

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@


class GardenError(Exception):
    def __init__(self, msg="Unknown garden error"):
        self.msg = msg
        super().__init__(self.msg)


class PlantError(GardenError):
    def __init__(self, msg="Unknown plant error"):
        super().__init__(msg)


def water_plant(plant_name: str) -> None:
    try:
        if plant_name != str.capitalize(plant_name):
            raise PlantError(f"Invalid plant name to water: '{plant_name}'")
        print(f"Watering {plant_name}: [OK]")
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    finally:
        print("Closing Watering System")


def test_watering_system() -> None:
    print("Opening watering system")
    water_plant("Tomato")
    water_plant("lettuce")
    water_plant("Carrots")


def main() -> None:
    print("=== Garden Watering System ===")
    test_watering_system()


if __name__ == "__main__":
    main()

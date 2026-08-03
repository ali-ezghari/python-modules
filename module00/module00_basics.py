# def my_function():
# 	pass

# msg = my_function()

# print(msg)


# ####################################### User Input


# def ft_garden_name():
#     msg = input("Enter A Garden Name: ")
#     print(f"Garden: {msg}")
#     print("Growing Well")


# ft_garden_name()


# @@@@@@@@@@@@@
# def ft_plot_area():
# 	len = int(input("Enter length: "))
# 	width = int(input("Enter width: "))

# 	print(f"Plot area: {len * width}")


# ft_plot_area()
# @@@@@@@@@@@@@@@@
# def ft_harvest_total():
#     day1: int = int(input("Day 1 Harvest: "))
#     day2: int = int(input("Day 2 Harvest: "))
#     day3: int = int(input("Day 3 Harvest: "))

#     print(f"Plot area: {day1 + day2 + day3}")


# ft_harvest_total()
# @@@@@@@@@@@@@@@@@@
# def ft_plant_age() -> None:
#     age: int = int(input("Enter plant age in days: "))
#     if (age > 50):
#         print("Plant is ready to harvest!")
#     else:
#         print("Plant needs more time to grow.")


# ft_plant_age()
# @@@@@@@@@@@@@@@@@@
# def ft_count_harvest_iterative() -> None:
#     num: int = range(1, int(input("Days until harvest: ")) + 1)
#     for x in num:
#         print(f"Day {x}")


# ft_count_harvest_iterative()
# @@@@@@@@@@@@@@@@@@
# def ft_count_harvest_recursive(num: int = None) -> None:
#     if num == None:
#         num: int = int(input("Days until harvest: "))
#         ft_count_harvest_recursive(num)
#         return
#     if num > 0:
#         ft_count_harvest_recursive(num - 1)
#         print(num)


# ft_count_harvest_recursive()
# @@@@@@@@@@@@@@@@@@
# def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
#     if unit == "packets":
#         print(f"{seed_type.capitalize()} seeds: {quantity} packets available")
#     elif unit == "grams":
#         print(f"{seed_type.capitalize()} seeds: {quantity} grams total")
#     elif unit == "area":
#         print(f"{seed_type.capitalize()} seeds: covers {quantity} square meters")
#     else:
#         print(f"{seed_type.capitalize()} seeds: {quantity} Unknown unit type")


# ft_seed_inventory("packets", 14, 1)

# @@@@@@@@@@@@@@@@@@

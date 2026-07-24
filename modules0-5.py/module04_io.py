#!/usr/bin/env python3

# from sys import argv
# from typing import IO

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex00


# def main() -> None:
#     if len(argv) != 2:
#         print(f"Usage: {argv[0]} <file>")
#         return 1

#     print("=== Cyber Archives Recovery ===")
#     file_name: str = argv[1]

#     print(f"Accessing file '{file_name}'")
#     try:
#         file_stream: IO[str] = open(file_name, "r")
#         content: str = file_stream.read()
#         print("-----")
#         print(content)
#         print("-----")
#     except FileNotFoundError as e:
#         print(f"Error opening file '{file_name}': {e}")
#     finally:
#         file_stream.close()

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex01

# from sys import argv
# from typing import IO


# def main() -> None:
#     if len(argv) != 2:
#         print(f"Usage: {argv[0]} <file>")
#         return 1

#     print("=== Cyber Archives Recovery ===")
#     file_name: str = argv[1]

#     print(f"Accessing file '{file_name}'")
#     try:
#         file_stream: IO[str] = open(file_name, "r")
#         content: str = file_stream.read()
#         print("-----")
#         print(content)
#         print("-----")
#     except FileNotFoundError as e:
#         print(f"Error opening file '{file_name}': {e}")
#     finally:
#         print(f"File '{file_name}' closed")
#         file_stream.close()

#     print("Transform data: ")
#     new_content: str = ""
#     for line in content.split("\n"):
#         new_content += line + "#\n"
#     print(new_content)

#     new_file_name: str = input("Enter new file name (or empty): ")
#     if new_file_name == "":
#         print("Not saving data")
#         return

#     new_file_stream: IO[str] = open(new_file_name, "w")
#     new_file_stream.write(new_content)
#     print(f"Data saved in file '{new_file_name}'.")
#     new_file_stream.close()

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex02

# import sys
# from sys import argv
# from typing import IO


# def main() -> None:
#     if len(argv) != 2:
#         print(f"Usage: {argv[0]} <file>")
#         return 1

#     print("=== Cyber Archives Recovery ===")
#     file_name: str = argv[1]

#     print(f"Accessing file '{file_name}'")
#     try:
#         file_stream: IO[str] = open(file_name, "r")
#         content: str = file_stream.read()
#         print("-----")
#         print(content)
#         print("-----")
#         print(f"File '{file_name}' closed")
#         file_stream.close()
#     except FileNotFoundError as e:
#         print(f"[STDERR] Error opening file '{file_name}': {e}", file=sys.stderr)
#         return

#     print("Transform data: ")
#     new_content: str = ""
#     for line in content.split("\n"):
#         new_content += line + "#\n"
#     print(new_content)

#     print("Enter new file name (or empty):")
#     new_file_name: str = sys.stdin.readline().rstrip("\n")
#     if new_file_name == "":
#         print("Not saving data")
#         return

#     try:
#         new_file_stream: IO[str] = open(new_file_name, "w")
#         new_file_stream.write(new_content)
#         print(f"Data saved in file '{new_file_name}'.")
#         new_file_stream.close()
#     except FileNotFoundError as e:
#         print(f"[STDERR] Error opening file '{file_name}': {e}", file=sys.stderr)

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ ex03

import sys
from sys import argv
from typing import IO


def secure__archive(
    file_name: str, perm: int | str = "r", content: str = ""
) -> tuple[True | False, str]:
    try:
        with open(file_name, perm) as my_file:
            if perm == "r":
                return True, my_file.read()
            elif perm == "w":
                my_file.write(content)
                return True, my_file.read()
    except Exception as e:
        return (False, f"{e}")


def main() -> None:
    print(secure__archive("nonexit"))
    print(secure__archive("python3", "r"))

    # print(secure__archive("le.py", "r")[1])


if __name__ == "__main__":
    main()

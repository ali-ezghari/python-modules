import sys
import os
import site

# print(dir(sys))
# print("#" * 20)
# # print(sys.path)
# print(sys.prefix)
# print(sys.base_prefix)
# print(sys.base_exec_prefix)

# print(sys.version.split(" ")[0])
# print(sys.version)

if __name__ == "__main__":

    is_venv: int = sys.base_prefix != sys.prefix

    if not is_venv:
        print("MATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate\n")
        print("Then run this program again.")
    else:
        print("MATRIX STATUS: Welcome to the construct\n")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}\n")
        print(
            "SUCCESS: You're in an isolated environment!\nSafe to install packages without affecting\nthe global system."
        )
        print("Package installation path:")
        print(site.getsitepackages()[0])

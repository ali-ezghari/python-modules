import sys

try:
    import pandas as pd
except ImportError as e:
    print("Pandas Not Installed")

try:
    import numpy as np

except ImportError as e:
    print("numpy Not Installed")


try:
    import matplotlib.pyplot as plt

except ImportError as e:
    print("matplotlib Not Installed")


if __name__ == "__main__":
    data = np.random.randint(0, 100, size=20)
    df = pd.DataFrame({"value": data})
    print(df.describe())
    plt.plot(df["value"])
    plt.title("Simulated matrix data")
    plt.show()

# if __name__ == "__main__":
#     data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}
#     df = pd.DataFrame(data)
#     print(df)

# data = pd.read_csv("/home/aezghari/Downloads/customers-100.csv")
# print(data)

# data = np.array([1, 2, 3, 4])
# matrix = np.array([[1, 2], [3, 4]])
# datt = [1, 2, 4, 5]
# print(data)
# print(matrix)

# 1. Define data
# x = [1, 2, 3, 4]
# y = [10, 20, 25, 30]

# # 2. Generate the plot
# plt.plot(x, y, color="green", marker="o", linestyle="--")

# # 3. Add metadata labels
# plt.title("Sales Growth Over Time")
# plt.xlabel("Months")
# plt.ylabel("Revenue ($)")

# # 4. Render and clean up window memory
# plt.show()

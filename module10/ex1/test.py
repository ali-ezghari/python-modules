def myDecorator(func):
    def nestedfunc(*numbers):
        # print("Before")
        # func(*numbers)
        # print("After")
        # print(type(numbers))
        for num in numbers:
            print(num)

    return nestedfunc


@myDecorator
def calculate(n1, n2):
    print(n1 + n2)


calculate("salam", "alikom")

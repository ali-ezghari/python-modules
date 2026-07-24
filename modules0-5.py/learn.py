# print(type([1,2,4])) # list
# print(type((1,2,4))) # tuple
# print(type({1: "hi",2: "hi",4: "hi"})) # dict

# # print(type({1,1,2,4}))


# print("I love\b")
# print("I love \
# python ")


# strings

# str1 = "i"
# str2 = "love"
# str3 = "I don't like python"


# print( str1 + " " + str2)


# print(str2[0])
# print(str2[-1:])
# print(str3[::3]) # start - end - steps


# #############################################
# i =[1,2,4,5]
# str = "   Hello "
# print(str.strip())
# print(str.rstrip())
# print(str.lstrip())
# # print(str.strip('#')) # removes the leading and trailing # from the string
# print(str.title()) # capitalize the str including the letters after numbers
# print(str.capitalize()) # capitalize the str not including the letter after numbers


# ######################### string formating
# print("my name is %s" %"Ali")
# print("my name is %s and my age is %d and my rank is %f" % ("Ali", 22, 15))
# long_string = "Hello this is a long string"
# print("msg: %.8s" % long_string)


# ---------------------------------
# -- Strings Formatting New Ways --
# ---------------------------------

# name, age, rank = "Osama", 36, 10
# print("My Name is: {}".format(name))
# print("My Name is: {} My Age: {}".format(name, age))
# print("My Name is: {:s} Age: {:d} & Rank is: {:f}".format(name, age, rank))

# myMoney = 500162350198
# print("My Money in Bank Is: {:_d}".format(myMoney))

# # ReArrange Items
# a, b, c = "One", "Two", "Three"
# print("Hello {1} {2} {0}".format(a, b, c))  # Hello Two Three One

# x, y, z = 10, 20, 30
# print("Hello {} {} {}".format(x, y, z))
# print("Hello {1:d} {2:d} {0:d}".format(x, y, z))
# print("Hello {2:f} {0:f} {1:.4f}".format(x, y, z))

# # Format in Version 3.6+
# myName = "Osama"
# myAge = 36

# print("My Name is : {myName} and My Age is : {myAge}")
# print(f"My Name is : {myName} and My Age is : {myAge}")


# ---------------------------------
# -- tuple						 --
# ---------------------------------

# mytuple  = (5,5,2,3,4,True , "hi")
# mytuple[4] = 7 the tuple is immutable so this will trigger an error

# print(mytuple)


# a,b,c=1,2,3
# list=  [a,b,c]

# print(list)

# myset  = {5,5,2,3,4,[5,4] , "a"}
# # myset[1] = 6
# print(myset)


# ---------------------------------
# -- dictionary 				 --
# ---------------------------------

# user = {"name": "Ali", "id": 1449, "skills": ["HTML", "CSS", "PYTHON"]}
# print(user)
# print(user["id"])
# print(user.get("id"))
# print(user.keys())
# print(user.values())

# user = {"one": {"one": {1: 2}}, "two": {1: 2}}
# print(user["one"])

# ============== methods
# user = {"name": "Ali"}
# user.clear()
# user.update({"name": "Ali"})
# user["age"] = 22
# user2 = user.copy()
# print(user)

# user3 = user.items()
# print(user3)
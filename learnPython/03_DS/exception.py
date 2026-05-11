# problem
# a = int(input("Tell your number :-"))

# print(10/a)

# print("ok i have done the divison")


# solution 
# a = int(input("Tell your number :-"))

# try:
#     print(10/a)

# except ZeroDivisionError:
#     print("Sorry you cannot divide by 0")

# print("ok i have done the divison")


# if there is no fixed error
# a = int(input("Tell your number :-"))

# try:
#     print(10/a)

# except Exception as err:
#     print(f"Sorry ther is an err as {err}")

# else:
#     print("good its working")

# finally:
#     print("i will run no matter what")

# print("ok i have done the divison")


# raise -> raising error
age = int(input("Tell your age :-"))

try:
    if age < 10 or age > 18:
        raise ValueError("your age must be between 10 and 18")
    else:
        print("welcome to the clube")

except Exception as err:
    print(f"an error accored as {err}")


print("the club will start soon")
# lets create our own decorator
# here this func -> is a paramter which is a hello function
# def decorate(func):
#     def wrapper():
#         print("I will print myself before the function")
#         func()
#         print("i will print after the function")
    
#     return wrapper


# # i will define  one decorator
# @decorate
# def hello():
#     print("hello i am rahul")

# hello()

# adding number
# def decorate(func):
#     def wrapper(a,b):
#         print("the addition to your number are")
#         func(a,b)
#         print("thankyou for adding the number")
    
#     return wrapper


# # i will define  one decorator
# @decorate
# def addition(a,b):
#     print(f"sum of two number{a+b}")

# addition(12,15)


# args and kargs
# def addition(*args):
#     # print(args)
#     sum = 0
#     for i in args:
#         sum += i
#     print(sum)

# addition(12,23,45,13)

# kwargs
# def information(**kwargs):
#     # print(kwargs)
#     print("your information is:-")
#     for i in kwargs:
#         print(f"{i}: {kwargs[i]}")

# information(name= "rahul", age = 24, designation = "WEB")


# using *args and **kwargs in decorator
# def decorate(func):
#     def wrapper(*args,**kwargs):
#         print("the addition to your number are")
#         func(*args,**kwargs)
#         print("thankyou for adding the number")
    
#     return wrapper


# # i will define  one decorator
# @decorate
# def addition(a,b):
#     print(f"sum of two number{a+b}")

# addition(12,15)

# 
# terniory condtion
# a=10
# # writing condition in one line
# print("even") if a%2 == 0 else print("odd")

# print list of even number
# l = []
# for i in range(1,21):
#     if i % 2 == 0:
#         l.append(i)

# print(l)

# in one line
# l = [i for i in range(1,21) if i%2==0]

# print(l)

# dictionary
# l = {i : i**2 for i in range(1,10)}

# print(l)


# without lambda
# def addition(a,b):
#     print(a+b)

# addition(12,13)

# # lambda
# check_even = lambda a,b : "even" if a%2 == 0 else "odd"

# print(check_even(12))

# map

# a = [1,2,3,4,5]

# # result = map(lambda x : x*2,a)
# def double(x):
#     return x*2

# result = map(double,a)

# print(list(result))


# filter
# a = [1,2,3,4,5,6,7,8,9,10]

# # def even(x):
# #     if x%2 == 0:
# #         return True
# #     else:
# #         return False

# result  = filter(lambda x : True if x%2==0 else False,a)
# print(list(result))

# importing math.py from package\

from packagess import maths
from packagess.subpackagess import hello


print(maths.addition(12,12))
hello()

# if u want to import single function from module
# from maths import addition

# print(addition(12,12))


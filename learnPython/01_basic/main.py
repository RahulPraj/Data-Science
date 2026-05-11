# print("hii i am learning python");

# # comments done in python with hashtag

# """it not a comments"""


# #variables

# trainer = "rahul"

# MyName = "rahul" #pascal case
# myName = "rahul" #camel case
# my_name = "rahul" #snake case

# #data types

# #Number 
# a = -34
# b = 56.8
# c = 12/3

# #complex data type -> imaginery value in math that is ayta -> j

# d  = 34j
# print(type(c))

# #String
# str = 'fsdfsdnjfr 232312'



# #find index value in string
# a = "rahul"
# print(a[1],a[-2]);

# #String slicying

# b= "RAHUL PRAJAPATI"
# print(a[0:4:1])
# print(a[0::1]) #it will go till last
# print(a[2::]) #it will go till last and take 1 steps

# #boolean
# name = True

# #type converstions
# a = 12
# a = str(a);
# print(type(a));

#input and output 
# printing string
# roasting string
# name = "rahul"
# age = 24

# print(f"my name is {name} and my age is {age}")
# print("My name is ",name,"and my age is ",age)

# name= input("enter your name: ")

# age = int(input("what is your age: ")) 
# print(age)
# print(name);


# def student(n):
#     print(n)

# student("hello guys")

# operators
# Arithmetic operators

# a = 10
# b=5
# print(a/b)
# print(a//b)

# comparison operators
# String compare using Ascii values
# print(ord("A"))
# print(ord("B"))

# print("A" > "B");

# logical operartor
# and
# print(123 > 100 and 34 == 34);
# print(12 != 12 or 23 == 45 or 10 > 5)
# # in case of not it reverse the conditon 
# print(12 == 12)
# print(not 12 == 12)

# conditional statement
# if 
# a = 17
# if a > 12:
#     print("i will do Task A")

# else:
#     print("I will do task c")


# # elif condition
# age = int(input("enter your age:-"))

# if age > 18 and age < 24:
#     print("i can go to the party but can have soft drink")

# elif age > 25 and age < 30:
#     print("you can have hard drink")

# else:
#     print("you are not allowed in party")

# # take two number and print greater number
# num1 = int(input("enter your first number:"))
# num2 = int(input("enter your second number:"))

# if num1 > num2:
#     print(f"{num1} is greater  than {num2}")

# elif num2 > num1:
#       print(f"{num2} is greater  than {num1}")

# else:
#      print("both number are same")

# QUES2
# gender = input("Pelase tell your gender as Character (M OR F):")


# if gender == 'M' or gender == 'm':
#     print("Good morning SIR")

# elif gender == 'F' or gender == 'f':
#     print("Good morning MAM")

# else:
#     print("Gender is not valid")


# for loop
# a = range(1,21,1)

# for i in a:
#     print(i)


# reverse a number print range from 16 to 1
# for i in range(8,1,-1):
#     print(i)


# # range from -5 to -10
# for i in range(-5, -11, -1):
#     print(i)


# # print table of any number
# n  = int(input("which table u want? : "))
# for i in range(n,(n*10)+1,n):
#     print(i)

# way-1 loop on string
#through index value
# a = "RAHUL PRAJAPATI"
# # print(len(a)); 
# # for i in range(0,5,1):
# #     print(a[i])

# # for i in range(len(a)):
# #     print(a[i])

# for i in a:
#     print(i)


# # break
# for i in range(1,15):
#     if i == 10:
#         break
#     else:
#         print(i)

# continue
# for i in range(1,15):
#     if i == 10:
#         continue
#     else:
#         print(i)

# else
#  else work with break
# for i in range(1,15):
#     if i == 12:
#         print("break statement is executed")
#         break
#     print(i)

# else:
#     print("break statement is not executed")


# Ques - print the table you want

# n = int(input("which table u want:- "))

# for i in range(1,11):
#     print(f"{n} * {i} = {n*i}")


# Ques - print sum of n terms

# n = int(input("which number u want:- "))

# sum = 0

# for i in range(1,n+1):
#     sum += i

# print(f"sum is :- {sum}")


# n = int(input("which number u want to enter:- "))

# fact = 1

# for i in range(1,n+1):
#     fact *= i

# print(f"factorial is :- {fact}")


# ques
# n = int(input("which number u want to enter:- "))

# even = 0
# odd = 0

# for i in range(1,n+1):
#     if i%2 == 0:
#         even += i
    
#     else:
#         odd += i


# print(f"the sum of even is {even} and odd is {odd}") 


# # while loop
# a = 1

# while a <= 30:
#     print(a)
#     a = a + 1


# Separate each digit of a number and print it on the new line
# a = int(input("enter a number:-"))

# while a>0:
#     print(a%10)
#     a = a // 10

# Accept a number and print its reverse
# a = int(input("enter a number:-"))
# rev = 0
# while a>0:
#     rev = rev*10 + a%10
#     a = a // 10

# print(rev)


# Accept a number and check if it is a pallindromic number (If
# number and its reverse are equal?

# a = int(input("enter a number:-"))
# copy = a
# rev = 0
# while a>0:
#     rev = rev*10 + a%10
#     a = a // 10

# if copy == rev:
#     print("number is pallindromic number")

# else:
#     print("number is not pallindromic number")    


# Create a random number guessing game with python.
# we are using library of python to find random number -> random

# import random

# num = random.randint(1,10)

# tries = 0


# while True:
#     guess = int(input("Please guess your number between 1 and 10:-"))
#     if num == guess:
#         tries +=1
#         print("wooow you guess the right number")
#         break
#     elif num < guess:
#         print("go little lower")
#         tries +=1

#     elif num > guess:
#         print("go little higher")
#         tries +=1

#     else:
#         tries +=1
#         print("sorry try next time")

# if tries == 3:
#     print("no more tries are left")
    
# else:
#     print("try again")



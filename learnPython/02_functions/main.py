# creating user function

# def keyword use to create a function
# def hello():
#     print("hello everyone its summer")


# hello()

# Functions parameters and arguments
# # sum of two number

# def sum(a,b):
#     print(f"the sum of two numbers is {a+b}")

# sum(10,12)

# # default argument
# def hello(name,age):
#     print(f"my name is {name} and age is {age}")


# hello(age = 24, name = "rahul")

# check string is pandrom or not

def palindrom(st):
    rev= ""
    for i in range(len(st)-1, -1, -1):
        rev = rev + st[i]
    
    if rev == st:
        print("its pallindrome")
    
    else:
        print("its not a pallindrome")
    

palindrom("NAMAN")
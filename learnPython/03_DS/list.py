# list data structure

# duplicate
# a = [10,20,30,40,10,True,print()]

# print(a[0])

# # slicing
# print(a[0:5:1])


# 1st way using index
# a = [10,20,30,40,50]
# for i in range(len(a)):
#     print(a[i])

# # 2st way directly on values
# a = [10,20,30,40,50]

# for i in a:
#     print(i)

# append()
# l = [1,2,3,4,5]

# l.append(6)
# print(l)

# insert
# l = [1,3,4,5]

# l.insert(1,2)
# print(l)

# change value in list
# l = [1,2,3,4,5]
# l[0] = 10
# print(l)

# ques-1
# l = [-45,67,12,-68,-69,34]

# print("positive elements are")
# for i in l:
#     if i >= 0:
#         print(i)

# print("negative elements are")
# for i in l:
#     if i < 0:
#         print(i)

# ques-2 find the mean (average )
# l = [12,34,56,78,33,32]
# sum = 0
# for i in l:
#     sum += i
    
# print(sum//len(l))


# greatest element
# l = [12,34,56,17,120,55,100]

# largest = l[0]
# index = 0

# for i in range(len(l)):
#     if l[i] > largest:
#         largest = l[i]
#         index = i

# print(f"largest number is {largest} at index {index}")


# Ques-4 find the second largest number
# l = [12,34,56,17,120,55,100]

# largest = l[0]
# sec_largest = l[0]

# for i in l:
#     if i > largest:
#         sec_largest = largest
#         largest = i
#     elif i > sec_largest:
#         sec_largest = i
   

# print(sec_largest,largest)

# # check list is sorted
# l = [12,13,14,15,16]

# for i in  range(len(l)-1):
#     if l[i] < l[i+1]:
#         continue
#     else:
#         print("your list is not sorted")
#         break
# else:
#     print("your list is sorted")


# tuples
# a = (1,2,3,4,5,True,"hello")

# a[0] = 10
# print(a[2])

# for i in a:
#     print(i)



# index method
# index = a.index(4)
# print(index)


# # count method
# a = (1,2,3,4,5,5,5,5.5,"hello")

# count  = a.count(5)
# print(count)
    


# set data structure

# s = {1,2,3,4,5,5,6,6}

# print(s[0])

# hashing a string value
# a = hash("hello")
# print(a)

# b = hash((1,2,3,4))
# print(b)

# set
# a = {1,8,9,"hello",2,3,4,5}

# for i in a:
#     print(i)

# 2 sets
# a = {1,2,3,4,5}
# b ={4,5,6,7,8}

# union
# s= a.union(b)
# or
# short cut
# s = a|b 
# print(s)

# # intersection
# # s= a.intersection(b)
# # or
# # short cut
# s = a&b 
# print(s)

# # difference
# # s= a.difference(b)
# # or
# # short cut
# s = a-b 
# print(s)


# difference
# s= a.symmetric_difference(b)
# or
# short cut
# s = a^b 
# print(s)

# # dictionary ds
# d = {1: "hello",2:24, 4:"hello"}

# print(type(d))
# # here we give keys name , not a index number
# print(d[2])

# # CRUD operation
# d = {1: "hello",2:24, 4:"hello"}

# # update 
# # we can update values not keys
# d[4] = "rahul"
# d.update({2:26})

# # create
# d[5] = True

# # delete
# del d[4]

# print(d)

# dictionary traversing
# d = {1:10,2:20,3:30,4:40}


# for i in d:
#     # it will give keys
#     print(i)
#     # it will give values
#     print(d[i])


# # direct access value
# for i in d.values():
#     print(i)

# list
# l = [1,2,3,4,5]
# b = l.copy()
# b[0] = 10
# print(b)
# print(l)

# d = {1:10,2:20,3:30,4:40}

# d2 = d.copy()

# d2[1] = 100

# print(d2)
# print(d)

# Question 1
# d1 = {10:100,20:200,30:300}
# d2 = {40:400,50:500,60:600}

# for i in d2:
#     d1[i] = d2[i]

# print(d1)

# Question 2
# d1 = {10:100,20:200,30:300}

# sum = 0
# for i in d1:
#     sum += d1[i]

# print(sum)

# Questio 03
# a = [1,1,1,1,2,2,3,3,3,4,5,5]

# d = {}

# for i in a:
#     if i in d.keys():
#         d[i] += 1
    
#     else:
#         d[i] = 1

# print(d)

# Question 04
# d1 = {10:100,20:200,30:300,40:400}
# d2 = {40:400,50:500,60:600}

# for i in d2:
#     if i in d1.keys():
#         d1[i] += d2[i]
    
#     else:
#         d1[i] = d2[i]

# print(d1)
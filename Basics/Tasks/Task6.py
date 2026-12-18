# Problem-1: Write a Python function that takes a list and returns a new list with unique elements of the first list.
#
# Exercise 1:
#
# Input:
#
# [1,2,3,3,3,3,4,5]
#
# Output:
#
# [1, 2, 3, 4, 5]

"""
def Ulist(x):
    O = []
    for i in x:
        if i not in O:
            O.append(i)
        else:
            continue
    return O

I = [1,2,3,3,3,3,4,5]

Ans = Ulist(I)
print(Ans)
"""

# Problem-2: Write a Python function that accepts a hyphen-separated sequence of words as parameter and
# returns the words in a hyphen-separated sequence after sorting them alphabetically.
#
# Example 1:
#
# Input:
#
# green-red-yellow-black-white
#
# Output:
#
# black-green-red-white-yellow

"""
def Hypn_sep(K):
    L = K.split("-")
    L.sort()
    return "-".join(L)

I = "green-red-yellow-black-white"
Ans = Hypn_sep(I)

print(Ans)
"""

# Problem 3: Write a Python function that accepts a string and calculate the number of upper case letters and lower case letters.
#
# Sample String : 'CampusX is an Online Mentorship Program fOr EnginEering studentS.'
# Expected Output :
# No. of Upper case characters :  9
# No. of Lower case Characters :  47
"""
def ULcase(x,L):
    Upper = 0
    Lower = 0
    for i in range(L):
        if x[i] >= 'a' and x[i] <= 'z':
            Lower += 1
        elif x[i] >= 'A' and x[i] <= 'Z':
            Upper += 1
        else:
            continue
    return Upper,Lower

Sample_String = "CampusX is an Online Mentorship Program fOr EnginEering studentS"
Upper,Lower = ULcase(Sample_String,len(Sample_String))

print("No. of Upper case characters : ", Upper)
print("No. of Lower case characters : ", Lower)
"""
"""
def ULcase(x):
    Upper = 0
    Lower = 0

    for i in x:
        if i.isupper():
            Upper += 1
        elif i.islower():
            Lower += 1

    return Upper, Lower
"""

# Problem 4: Write a Python program to print the even numbers from a given list.
#
# Sample List : [1, 2, 3, 4, 5, 6, 7, 8, 9]
# Expected Result : [2, 4, 6, 8]

"""
def Evenlist(x):
    A = [i for i in x if i%2 == 0]
    return A

List = [1, 2, 3, 4, 5, 6, 7, 8, 9]
Ans = Evenlist(List)

print(Ans)
"""

# Problem 5: Write a Python function to check whether a number is perfect or not.
#
# A Perfect number is a number that is half the sum of all of its positive divisors (including itself).
#
# Example :
#
# The first perfect number is 6, because 1, 2, and 3 are its proper positive divisors, and 1 + 2 + 3 = 6. 
# Equivalently, the number 6 is equal to half the sum of all its positive divisors: ( 1 + 2 + 3 + 6 ) / 2 = 6. 
#
# The next perfect number is 28 = 1 + 2 + 4 + 7 + 14. This is followed by the perfect numbers 496 and 8128.
"""
def IsPft(x):
    Sum = 0
    for i in range(1,x):
        if x%i == 0:
            Sum += i
        else:
            continue
    Half = (Sum+x)/2
    if Sum == x and Half == x:
        return "PERFECT"
    else:
        return "NOT PERFECT"

I = int(input("Enter No. too check perfectness: "))
Ans = IsPft(I)
print(Ans)
"""

# Problem-6: Write a Python function to concatenate any no of dictionaries to create a new one.
#
# Sample Dictionary :
# dic1={1:10, 2:20}
# dic2={3:30, 4:40}
# dic3={5:50,6:60}
# Expected Result : {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
"""
def Concatenate(*args):
    O = {}
    for i in args:
        for key,value in i.items():
            O[key] = value 
    return O

dic1={1:10, 2:20}
dic2={3:30, 4:40}
dic3={5:50,6:60}
Ans = Concatenate(dic1,dic2,dic3)
print(Ans)
"""
"""
def Concatenate(*args):
    O = {}
    for i in args:
        O.update(args)
    return O

dic1={1:10, 2:20}
dic2={3:30, 4:40}
dic3={5:50,6:60}
Ans = Concatenate(dic1,dic2,dic3)
print(Ans)
"""

# Problem-7 Write a python function that accepts a string as input and returns the word with most occurence.
#
# Input:
# hello how are you i am fine thank you
#
# Output
# you -> 2

"""
def MostWrd(x):
    Words = x.split()
    Max = 0
    Word = ""
    for i in Words:
        if Max < Words.count(i):
            Max = Words.count(i)
            Word = i
    return Max,Word

I = "hello how are you i am fine thank you"
Max,Word = MostWrd(I)

print(Word,"->",Max)
"""
"""
def MostWrd(x):
    Words = x.split()
    freq = {}

    for i in Words:
        freq[i] = freq.get(i, 0) + 1               ### RE-VISIT IT ### 

    Word = max(freq, key=freq.get)
    return freq[Word], Word
"""

# Problem-8 Write a python function that receives a list of integers and prints out a histogram of bin size 10
#
# Input:
# [13,42,15,37,22,39,41,50]
#
# Output:
# {11-20:2,21-30:1,31-40:2,41-50:3}
"""
def Histogram(x):
    O = {}
    SingleNo = 0
    for j in x:
        if j >= 1 and j <= 10:
            SingleNo += 1
    O["1-10"] = SingleNo

    for i in range(1,max(x)//10 + 1):
        Count = 0
        for k in x:
            if k >= 1+(10*i) and k <=(10*i)+10:
                Count += 1
        O[f"{1+(10*i)}-{(10*i)+10}"] = Count 
    return O

I = [13,42,15,37,22,39,41,50]
L = Histogram(I)
print(L)
"""
"""
def Histogram(x):
    O = {}

    for i in range(1,max(x)+1,10):
        Count = 0
        for j in x:
            if i <= j <=i+9:
                Count += 1

        if Count > 0:
            O[f"{i}-{i+9}"] = Count
    return O

I = [13,42,15,37,22,39,41,50]
L = Histogram(I)
print(L)
"""

# Problem-9 Write a python function that accepts a list of 2D co-ordinates and a query point,
# and then finds the the co-ordinate which is closest in terms of distance from the query point.
#
# List of Coordinates
# [(1,1),(2,2),(3,3),(4,4)]
# Query Point
# (0,0)
#
# Output
# Nearest to (0,0) is (1,1)

"""
def Closest(L, Q):
    Min = float('inf')            ###I NEED To REMEMBER THIS ###
    Nearest = None

    for i, j in L:
        Distance = ((i-Q[0])**2 + (j-Q[1])**2)**0.5

        if Distance < Min:
            Min = Distance
            Nearest = (i,j)

    return Nearest


Loc = [(1,1), (2,2), (3,3), (4,4)]
Qp = (0,0)

Ans = Closest(Loc, Qp)
print(Ans)
"""

# Problem-10:Write a python program that receives a list of strings and performs bag of word operation on those strings
#
# https://en.wikipedia.org/wiki/Bag-of-words_model

"""
def Bag(x):
    S = x.replace(".", "").split()   ### 1st time did this ###
    Ans = {}
    for i in S:
        C = S.count(i)
        if i not in Ans:
            Ans[i] = C
    return Ans

I = "John likes to watch movies. Mary likes movies too. Mary also likes to watch football games"
Ans = Bag(I)
print(Ans)
"""

# Problem 11: Write a Python program to add three given lists using Python map and lambda.
"""
from itertools import zip_longest

ar1 = [1, 5, 10, 20, 40, 80]
ar2 = [6, 7, 20, 80, 100]
ar3 = [3, 4, 15, 20, 30, 70, 80, 120]

Zip = list(zip_longest(ar1, ar2, ar3, fillvalue=0))

print(list(map(lambda t:t[0]+t[1]+t[2],Zip)))                      #   GOOD QUESTION
"""
"""
ar1 = [1, 5, 10, 20, 40, 80]
ar2 = [6, 7, 20, 80, 100]
ar3 = [3, 4, 15, 20, 30, 70, 80, 120]

Max = max(len(ar1), len(ar2), len(ar3))

A = list(map(lambda i: ar1[i] if i < len(ar1) else 0, range(Max)))     # [1, 5, 10, 20, 40, 80, 0, 0]
B = list(map(lambda i: ar2[i] if i < len(ar2) else 0, range(Max)))     # [6, 7, 20, 80, 100, 0, 0, 0]
C = list(map(lambda i: ar3[i] if i < len(ar3) else 0, range(Max)))     # [3, 4, 15, 20, 30, 70, 80, 120]

Ans = list(map(lambda x, y, z: x + y + z, A, B, C))

print(Ans)
"""

# Problem-12: Write a Python program to create a list containing the power of said number in bases 
# raised to the corresponding number in the index using Python map.
#
# Input:
#
# list1 = [1,2,3,4,5,6]
#
# Output:
#
# [1,2,9,64,625,-]

"""
L1 = [1,2,3,4,5,6]
Len = len(L1)
Ans = [L1[0]]
Ans.extend(map(lambda L: L1[L]**L1[L-1],range(1,Len)))
print(Ans)
"""

# Problem-13 Using filter() and list() functions and .lower() method filter all the vowels in a given string.
"""
S = "ApPlE EdUcAtIoN Is AwEsOmE"

Ans = list(filter(lambda x: x.lower() in "aeiou", S))

print(Ans)
"""

# Problem-14: Use reduce to convert a 2D list to 1D
"""
import functools

L = [[1, 2], [3, 4], [5, 6]]

Ans = functools.reduce(lambda x, y: x + y, L)

print(Ans)
"""

# Problem 15- A dictionary contains following information about 5 employees:
#
#     First name
#     Last name
#     Age
#     Grade(Skilled,Semi-skilled,Highly skilled)
#     Write a program using map/filter/reduce to a list of employees(first name + last name) who are highly skilled

# Write code here
# employees = [
#     {
#         'fname':'Nitish',
#         'lname':'Singh',
#         'age' : 33,
#         'grade':'skilled'
#     },
#     {
#         'fname':'Ankit',
#         'lname':'Verma',
#         'age' : 34,
#         'grade':'semi-skilled'
#     },
#     {
#         'fname':'Neha',
#         'lname':'Singh',
#         'age' : 35,
#         'grade':'highly-skilled'
#     },
#     {
#         'fname':'Anurag',
#         'lname':'Kumar',
#         'age' : 30,
#         'grade':'skilled'
#     },
#     {
#         'fname':'Abhinav',
#         'lname':'Sharma',
#         'age' : 37,
#         'grade':'highly-skilled'
#     }
#
# ]

"""
list(map(lambda x:x['fname'] + ' ' + x['lname'],list(filter(lambda x:True if x['grade'] == 'highly-skilled' else False,employees))))
"""

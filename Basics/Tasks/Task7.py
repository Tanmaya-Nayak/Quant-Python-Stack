# Q-1: Rectangle Class
#
#     1. Write a Rectangle class in Python language, allowing you to build a rectangle with length and width attributes.
#     2. Create a Perimeter() method to calculate the perimeter of the rectangle and a Area() method 
#        to calculate the area of the rectangle.
#     3. Create a method display() that display the length, width, perimeter and area of an object 
#        created using an instantiation on rectangle class.
# -------------------------------------#########----------------------------------------------------------------------------
# Eg. After making above classes and methods, on executing below code:-
#
# my_rectangle = Rectangle(3 , 4)
# my_rectangle.display()
#
# Output:
#
# The length of rectangle is:  3
# The width of rectangle is:  4
# The perimeter of rectangle is:  14
# The area of rectangle is:  12
#-------------------------------------#########----------------------------------------------------------------------------
"""
class Rectangle:

    def __init__(self,length,width):
        self.length = length
        self.width = width

    def Perimeter(self):
        return 2*(self.length + self.width)
    
    def Area(self):
        return (self.length)*(self.width)

    def display(self):
        print("The length of rectangle is : ",self.length)
        print("The width of rectangle is : ",self.width)
        print("The Perimeter of rectangle is : ", self.Perimeter())
        print("The area of rectangle is : ",self.Area())

my_rectangle = Rectangle(3,4)
my_rectangle.display()
"""

# Q-2: Bank Class
#
#     1.Create a Python class called BankAccount which represents a bank account, having as attributes: 
#       accountNumber (numeric type), name (name of the account owner as string type), balance.
#     2.Create a constructor with parameters: accountNumber, name, balance.
#     3.Create a Deposit() method which manages the deposit actions.
#     4.Create a Withdrawal() method which manages withdrawals actions.
#     5.Create an bankFees() method to apply the bank fees with a percentage of 5% of the balance account.
#     6.Create a display() method to display account details. Give the complete code for the BankAccount class.
# -------------------------------------#########----------------------------------------------------------------------------
# Eg. After making above classes and methods, on executing below code:-
#
# newAccount = BankAccount(2178514584, "Mandy" , 2800)
#
# newAccount.Withdrawal(700)
#
# newAccount.Deposit(1000)
#
# newAccount.display()
#
# Output:
#
# Account Number :  2178514584
# Account Name :  Mandy
# Account Balance :  3100 ₹
# -------------------------------------#########----------------------------------------------------------------------------
"""
class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount

    def withdrawal(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("INSUFFICIENT BALANCE TO WITHDRAW")

    def bank_fees(self):
        fee = self.balance * 0.05
        self.balance -= fee
        return fee

    def display(self):
        print("Account Number :", self.account_number)
        print("Account Name :", self.name)
        print("Account Balance :", self.balance, "₹")


newAccount = BankAccount(2178514584, "Mandy", 2800)
newAccount.Withdrawal(700)
newAccount.Deposit(1000)
newAccount.display()
"""

# Q-3:Computation class
#
#     1.Create a Computation class with a default constructor 
#       (without parameters) allowing to perform various calculations on integers numbers.
#
#     2.Create a method called Factorial() which allows to calculate the factorial of an integer n. Integer n as parameter for this method
#
#     3.Create a method called naturalSum() allowing to calculate the sum of the first n integers 1 + 2 + 3 + .. + n. 
#     Integer n as parameter for this method.
#
#     4.Create a method called testPrime() in the Calculation class to test the primality of a given integer n, n is Prime or Not? 
#     Integer n as parameter for this method.
#
#     5.Create a method called testPrims() allowing to test if two numbers are prime between them. 
#     Two integers are prime to one another if they have only 1 as their common divisor. Eg. 4 and 9 are prime to each other.
#
#     6.Create a tableMult() method which creates and displays the multiplication table of a given integer. 
#     Then create an allTablesMult() method to display all the integer multiplication tables 1, 2, 3, ..., 9.
#
#     7.Create a static listDiv() method that gets all the divisors of a given integer on new list called Ldiv. 
#     Create another listDivPrim() method that gets all the prime divisors of a given integer.
"""
import math

class Computation:

    def __init__(self):
        pass

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b

    def square(self, a):
        return a * a

    def cube(self, a):
        return a * a * a

    def power(self, base, exponent):
        return base ** exponent

    def factorial(self,n):
        if n < 0:
            return "Factorial not defined for negative numbers"
        fac = 1
        for i in range(1,n+1):
            fac *= i
        return fac
    def naturalSum(self,n):
        if n == 0:
            print("Natural no. starts form 1 onwards")
        else:
            Sum = 0
            for i in range(1,n+1):
                Sum += i
            return Sum

    @staticmethod
    def testPrime(n):
        if n <= 1:
            return False
        for i in range(2,math.isqrt(n) + 1):   # check divisors up to sqrt(n)
            if n % i == 0:
                return False
        return True

    def testPrims(self,x,y):
        a,b = abs(x),abs(y)
        
        while b != 0:
            a,b = b,a%b
        return a == 1
    
    def tableMult(self,n):
        for i in range(1,11):
            print(n,"X",i,"=",n*i)

    def allTablesMult(self):
        N = 1
        while N <= 9:
            for i in range(1, 11):
                print(N, "X", i, "=", N * i)
            print()
            N = N+1 

    @staticmethod
    def listDiv(n):   # as it is static i can able to call it without object --- Computation.listDiv(12)
        Ldiv = []
        for i in range(1,n+1):
            if n%i == 0:
                Ldiv.append(i)
        return Ldiv

    
    @staticmethod
    def listDivPrim(n):
        Pdiv = []
        for i in Computation.listDiv(n):
            if Computation.testPrime(i):
                Pdiv.append(i)
        return Pdiv
"""

# Q-4: Build flashcard using class in Python.
#
# Build a flashcard using class in python. A flashcard is a card having information on both sides, which can be used as an aid in memoization. Flashcards usually have a question on one side and an answer on the other.
#
# Example 1:
#
# Approach:
#
#     1.Create a class named FlashCard.
#     2.Initialize dictionary fruits using init() method. 
#     Here you have to define fruit name as key and it's color as value. E.g., {"Banana": "yellow", "Strawberries": "pink"}
#     3.Now randomly choose a pair from fruits by using random module and store the key in variable fruit and value in variable color.
#     4.Now prompt the user to answer the color of the randomly chosen fruit.
#     5.If correct print correct else print wrong.
#
# Output:
# welcome to fruit quiz
# What is the color of Strawberries
# pink
# Correct answer
# Enter 0, if you want to play again: 0
# What is the color of watermelon
# green
# Correct answer
# Enter 0, if you want to play again: 1
"""
import random

class FlashCard:

    def __init__(self):
        self.fruits = {"Banana": "yellow", "Strawberries": "pink", "Watermelon": "green"}
        self.fruit = random.choice(list(self.fruits.keys()))
        self.color = self.fruits[self.fruit]


print("Welcome to fruit quiz")
Enter = 0

while Enter == 0:
    frt = FlashCard()
    print("What is the color of",frt.fruit)
    usr_ans = input()
    if usr_ans == frt.color:
        print("Correct answer")
    else:
        print("Wrong answer")
    Enter = int(input("Enter 0, if you want to play again: "))
"""

# Q-5: Problem 5 based on OOP Python.
#
# TechWorld, a technology training center, wants to allocate courses for instructors. 
# An instructor is identified by name, technology skills, experience and average feedback. 
# An instructor is allocated a course, if he/she satisfies the below two conditions:
#
#     eligibility criteria:
#         if experience is more than 3 years, average feedback should be 4.5 or more
#         if experience is 3 years or less, average feedback should be 4 or more
#     he/she should posses the technology skill for the course
#
# Identify the class name and attributes to represent instructors. 
# Write a Python program to implement the class chosen with its attributes and methods.
#
# Note:
#
#     Consider all instance variables to be private and methods to be public.
#     An instructor may have multiple technology skills, so consider instance variable, technology_skill to be a list.
#     check_eligibility(): Return true if eligibility criteria is satisfied by the instructor. Else, return false
#     allocate_course(technology): Return true if the course which requires the given technology can be allocated to the instructor.
#     Else, return false.
#
# Represent a few objects of the class, initialize instance variables using setter methods, invoke appropriate methods and test your program.
"""
class Instructor:
    def __init__(self):
        self.__name = ""
        self.__technology_skill = []   # list (as question says)
        self.__experience = 0
        self.__avg_feedback = 0.0

    # setter methods
    def set_name(self, name):
        self.__name = name

    def set_technology_skill(self, technology_skill):
        self.__technology_skill = technology_skill

    def set_experience(self, experience):
        self.__experience = experience

    def set_avg_feedback(self, avg_feedback):
        self.__avg_feedback = avg_feedback

    def check_eligibility(self):
        if self.__experience > 3 and self.__avg_feedback >= 4.5:
            return True
        elif self.__experience <= 3 and self.__avg_feedback >= 4:
            return True
        return False

    def allocate_course(self, technology):
        if self.check_eligibility() and technology in self.__technology_skill:
            return True
        return False

ins = Instructor()
ins.set_name("Mandy")
ins.set_technology_skill(["Python", "Data Science", "SQL"])
ins.set_experience(4)
ins.set_avg_feedback(4.7)

print(ins.check_eligibility())        
print(ins.allocate_course("Python"))
print(ins.allocate_course("Java")) 
"""

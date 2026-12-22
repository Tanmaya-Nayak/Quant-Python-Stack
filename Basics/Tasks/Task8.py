# Q1:Count number of instances of a class created in Python?
#
# Example: Say Car is any class.
#
# maruti = Car()
# bmw = Car()
# honda = Car()
#
# So after creating above instances. We want to count how many instances are created of Car class.
#
# For above example no of instances = 3.
#
# Write a program for above problem.
"""
class Car:
    Count = 0
    
    def __init__(self):
        Car.Count += 1

maruti = Car()
bmw = Car()
honda = Car()
print(Car.Count)
"""

# Q-2: Create a deck of cards class. Internally, the deck of cards should use another class, a card class. Your requirements are:
#
#     1.The Deck class should have a deal method to deal a single card from the deck
#     1.After a card is dealt, it is removed from the deck.
#     1.There should be a shuffle method which makes sure the deck of cards has all 52 cards and then rearranges them randomly.
#     1.The Card class should have a suit (Hearts, Diamonds, Clubs, Spades) and a value (A,2,3,4,5,6,7,8,9,10,J,Q,K)
#
# Deck Class
#
#     2.It is class of all possible cards in a deck. Total 52 cards.
#     2.Methods - deal() it will take out one card from the deck of cards.
#     2.Deck of cards should get shuffeled while creating the deck object.
#     2.no of cards remaining in deck - <number> should dsiplay on printing any deck object.
#
# Card class
#
#     3.It is a class of card
#     3.Atrributes - suit and value
#     3.<suit> of <value> should dsiplay on printing any card object.
"""
import random

class Card:

    def __init__(self, suit, value):
        self.suit = suit
        self.value = value

    def __str__(self):
        return f"{self.suit} of {self.value}"


class Deck:

    def __init__(self):
        self.cards = []
        self.shuffle()

    def shuffle(self):
        self.cards = []

        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

        values = ["A", "2", "3", "4", "5", "6", "7",
                  "8", "9", "10", "J", "Q", "K"]

        for i in suits:
            for j in values:
                c = Card(i, j)
                self.cards.append(c)

        random.shuffle(self.cards)

    def deal(self):
        if len(self.cards) == 0:
            return "No cards remaining"

        return self.cards.pop()

    def __str__(self):
        return f"Cards remaining in deck: {len(self.cards)}"
"""

# Q-3: Find the area of a rectangle.
#
# Approach:
#
#     1.The class name should be Rectangle.
#     1.The constructor should accept two parameters length and height but you can't pass the values directly to it 
#       while creating the constructor. E.g., rectangle = Rectangle(length=10, height=8) <-- you can't do that while creating the instances.
#     1.Create a method called area() which has no parameters.
#     1.Create a method called is_square() which also has no parameters. Return True if the rectangle is a square otherwise return False.
#     1.If you are using a if-else block inside the is_square() method, then use the one-linear syntax.
"""
class Rectangle:

    def __init__(self):
        self.length = int(input("Enter length: "))
        self.height = int(input("Enter height: "))

    def area(self):
        return self.length*self.height

    def is_square(self):
        return True if self.length == self.height else False


r = Rectangle()

print(r.area())
print(r.is_square())
"""

# Q-4: Problem 4
#
# Statement: Write a program that uses datetime module within a class. Enter manufacturing date and expiry date of the product. 
# The program must display the years, months and days that are left for expiry.
"""
from datetime import datetime, timedelta

class TimeLeft:
    def __init__(self, manfDate, expDate, fmt="%Y-%m-%d"):
        self.manfDate = manfDate
        self.expDate = expDate
        self.fmt = fmt

    def left(self):
        d1 = datetime.strptime(self.manfDate, self.fmt).date()  # manufacturing
        d2 = datetime.strptime(self.expDate, self.fmt).date()   # expiry

        if d2 < d1:
            print("Product already expired!")
            return

        years = d2.year - d1.year
        months = d2.month - d1.month
        days = d2.day - d1.day

        if days < 0:
            months -= 1
            # borrow days from the previous month of expiry date
            prev_month_last_day = (d2.replace(day=1) - timedelta(days=1)).day
            days += prev_month_last_day

        if months < 0:
            years -= 1
            months += 12

        print(f"Years: {years}, Months: {months}, Days: {days}")


mfg = input("Enter manufacturing date (YYYY-MM-DD): ")
exp = input("Enter expiry date (YYYY-MM-DD): ")

t = TimeLeft(mfg, exp)
t.left()
"""

# Q-5: Problem 5
#
# Statement: A university wants to automate their admission process. Students are admitted based on the marks scored in the qualifying exam. A student is identified by student id, age and marks in qualifying exam. Data are valid, if:
#
#     Age is greater than 20
#     Marks is between 0 and 100 (both inclusive)
#
# A student qualifies for admission, if
#
#     Age and marks are valid and
#     Marks is 65 or more
#
# Write a python program to represent the students seeking admission in the university. The details of student class are given below.
"""
class Student:

    def __init__(self):
        self.__student_id = None
        self.__marks = None
        self.__age = None

    def getter_student_id(self):
        return self.__student_id

    
    def setter_student_id(self,new_student_id):
        self.__student_id = new_student_id 

    
    def getter_marks(self):
        return self.__marks

    
    def setter_marks(self,new_marks):
        self.__marks = new_marks

    
    def getter_age(self):
        return self.__age

    
    def setter_age(self,new_age):
        self.__age = new_age

    def validate_marks(self):
        return 0 <= self.getter_marks() <= 100

    def validate_age(self):
        return self.__age > 20

    def check_qualification(self):
        if self.validate_marks() and self.validate_age():
            if self.getter_marks() >= 65:
                return True
            else:
                return False
        else:
            return False

s1 = Student()

s1.setter_student_id(101)
s1.setter_marks(85)
s1.setter_age(22)

print(s1.check_qualification())
"""

# Q-6: Ice-Cream Scoops and Bowl shop
#
#     Create a class Scoop which has one public property flavor and one private proptery price. Take flavor values during object creation.
#
#     Create a class Bowl with private prperty scoop_list which will have list of scoopd object.
#
#     Create a method add_scoops in Bowl class which will add any no of Scoop objects given as parameter and store it in scoops_list.
#
#     Make getter and setter method for price property.
#
#     Make a method display to display flavour and price of each Scoop in scoop_list 
#     and print total price of the bowl by adding all flavour scoops prices.
#
#     Make a method sold in both Scoop class and Bowl class to print no of quantity sold.

# Ex.-
#
# choco = Scoop('chocolate')
# print(choco)
# choco.set_price(100)
#
# berry = Scoop('berry')
# berry.set_price(120)
# print(berry)
#
# vanilla = Scoop('vanilla')
# vanilla.set_price(150)
#
# bowl = Bowl()
#
# bowl.add_scoops(choco) # Giving one parameter
# bowl.add_scoops(berry, vanilla) # Multiple
# # add_scoops should handle both scenerios
#
# print(bowl)
#
# bowl.display()
#
# Scoop.sold()
# Bowl.sold()
#
# Output
#
# Flavor - chocolate Price - None
# Flavor - berry Price - 120
# chocolate
# berry
# vanilla
# Dsiplaying Bowl
# Flavor - chocolate Price - 100
# Flavor - berry Price - 120
# Flavor - vanilla Price - 150
# Price of Bowl - 370
# 3 scoops sold
# 1 bowls sold

"""
class Scoop:
    Count = 0
    def __init__(self,flavor):
        Scoop.Count += 1
        self.flavor = flavor
        self.__price = None

    def get_price(self):
        return self.__price

    def set_price(self,price):
        self.__price = price

    @classmethod
    def sold(cls):
        return f"{cls.Count} Scoop sold"

class Bowl:
    Count = 0
    def __init__(self):
        Bowl.Count += 1
        self.__scoop_list = []

    def add_scoops(self,*args):
        self.__scoop_list.extend(args)

    def display(self):
        total = 0
        for i in self.__scoop_list:
            print(f"Flavor -{i.flavor} Price - {i.get_price()}")
            total += i.get_price() 
        print(f"Price of Bowl - {total}")

    @classmethod
    def Sold(cls):
        return f"{cls.Count} bowls Sold"
"""

# Q-7:Ice-Cream Bowl continue..
#
# Making advancement in the above classes. Scoop and Bowl
#
#    1.Introduce a property max_scoops in Bowl class to signify maximum scoops that a bowl can have, 
#      exceeding that it will display Bowl is full. Take default value as 3.
#
#    1. no_of_scoop in Scoop class with default value of 1
#
#    1. Print <flavour> added with every scoop added.

"""
class Scoop:
    Count = 0

    def __init__(self, flavor, no_of_scoop=1):
        Scoop.Count += 1
        self.flavor = flavor
        self.__price = None
        self.no_of_scoop = no_of_scoop

    def get_price(self):
        return self.__price

    def set_price(self, price):
        self.__price = price

    @classmethod
    def sold(cls):
        return f"{cls.Count} scoops sold"


class Bowl:
    Count = 0

    def __init__(self):
        Bowl.Count += 1
        self.__scoop_list = []
        self.max_scoops = 3

    def add_scoops(self, *args):
        count_scoop = 0
        for scoop in self.__scoop_list:
            count_scoop += scoop.no_of_scoop

        for i in args:
            if count_scoop + i.no_of_scoop <= self.max_scoops:
                self.__scoop_list.append(i)

                for j in range(i.no_of_scoop):
                    print(f"{i.flavor} added")

                count_scoop += i.no_of_scoop

            else:
                print("Bowl is full")

    def display(self):
        total = 0

        for i in self.__scoop_list:
            print(
                f"Flavor - {i.flavor}, "
                f"No. of Scoops - {i.no_of_scoop}, "
                f"Price - {i.get_price()}"
            )
            total += i.get_price()

        print(f"Price of Bowl - {total}")

    @classmethod
    def sold(cls):
        return f"{cls.Count} bowls sold"
"""

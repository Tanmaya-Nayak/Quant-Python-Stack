# Problem-1: Class inheritence
#
# Create a Bus child class that inherits from the Vehicle class. The default fare charge of any vehicle is seating capacity * 100. 
# If Vehicle is Bus instance, we need to add an extra 10% on full fare as a maintenance charge. 
# So total fare for bus instance will become the final amount = total fare + 10% of the total fare.
#
# Note: The bus seating capacity is 50. so the final fare amount should be 5500. 
# You need to override the fare() method of a Vehicle class in Bus class.

"""
class Vehicle:

    def __init__(self,capacity):
        self.capacity = capacity
        
    def fare(self):
        return self.capacity * 100

class Bus(Vehicle):

    def fare(self):
        print(f"Total Bus fare is: {(super().fare()) + (0.1*super().fare())}")

Obj = Bus(50)
Obj.fare()
"""

# Problem-2: Class Inheritence
#
# Create a Bus class that inherits from the Vehicle class. Give the capacity argument of Bus.seating_capacity() a default value of 50.
#
# Use the following code for your parent Vehicle class.

"""
class Vehicle:

    def __init__(self):
        pass

class Bus(Vehicle):

    def seating_capacity(self,capacity = 50):
        return capacity

Obj = Bus()
print(Obj.seating_capacity(24))
"""

# Problem-3: Write a program that has a class Point. 
# Define another class Location which has two objects (Location & Destination) of class Point. 
# Also define a function in Location that prints the reflection of Destination on the x axis.

"""
class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y


class Location:

    def __init__(self, location, destination):
        self.location = location
        self.destination = destination

    def reflection(self):
        x = self.destination.x
        y = -self.destination.y

        print(f"Reflection of Destination: ({x}, {y})")


Location_Point = Point(2, 3)
Destination_Point = Point(5, 7)

obj = Location(Location_Point, Destination_Point)

obj.reflection()
"""

# Problem-4: Write a program that has an abstract class Polygon. 
# Derive two classes Rectangle and Triangle from Polygon and 
# write methods to get the details of their dimensions and hence calculate the area.

"""
from abc import ABC, abstractmethod
from typing import Any

class Polygon(ABC):

    @abstractmethod
    def dimensions(self):
        pass

    @abstractmethod
    def area(self):
        pass

class Rectangle(Polygon):

    def __init__(self,l,b):
        self.length = l
        self.breadth = b

    def dimensions(self):
        return self.length,self.breadth

    def area(self):
        return self.length*self.breadth

class Triangle(Polygon):
    
    def __init__(self,b,h):
        self.base = b
        self.height = h

    
    def dimensions(self):
        return self.base,self.height

    def area(self):
        return 0.5*self.base*self.height

r = Rectangle(10, 5)
print("Rectangle dimensions:", r.dimensions())
print("Rectangle area:", r.area())

t = Triangle(10, 6)
print("Triangle dimensions:", t.dimensions())
print("Triangle area:", t.area())
"""

# Problem-5: Write a program with class Bill. The users have the option to pay the bill either by cheque or by cash.
# Use the inheritance to model this situation.

"""
class Bill:

    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        pass


class CashPayment(Bill):

    def pay(self):
        print(f"Bill of Rs. {self.amount} paid by Cash.")


class ChequePayment(Bill):

    def pay(self):
        print(f"Bill of Rs. {self.amount} paid by Cheque.")


cash = CashPayment(500)
cash.pay()

cheque = ChequePayment(1000)
cheque.pay()
"""

# Q-6: FlexibleDict
#
# As of now we are accessing values from dictionary with exact keys. Now we want to amend accessing values functionality. 
# if a dict have key 1 (int) the even if we try to access values by giving '1' (1 as str) as key, we should get the same result and vice versa.
#
# Write a class FlexibleDict upon builtin dict class with above required functionality.
#
# Hint- dict[key] => dict.__getitem__(key)

# Ex.
#
# fd = FlexibleDict()
# fd['a'] = 100
# print(fd['a']) # Like regular dict
#
# fd[5] = 500
# print(fd[5]) # Like regular dict
#
# fd[1] = 100
# print(fd['1']) # actual Key is int but still trying to access through str key.
# fd['1'] = 100
# print(fd[1])

# Output:
#
# 100
# 500
# 100
# 100
"""
class FlexibleDict(dict):

    def __getitem__(self,key):
        return dict.__getitem__(self,key)

d = FlexibleDict()
d[1] = "Apple"

print(d[1])
"""

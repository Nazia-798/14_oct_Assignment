# Employee class
class Employee:
    total_employees = 0  

    def __init__(self, name, salary):   
        self.name = name
        self.salary = salary
        Employee.total_employees += 1

    # Instance method
    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")

    # Class method
    @classmethod
    def show_total(cls):
        print(f"Total Employees: {cls.total_employees}")


# Testing Employee
emp1 = Employee("Ali", 50000)
emp2 = Employee("nazia", 60000)

emp1.display_details()
emp2.display_details()
Employee.show_total()
print("-" * 30)


# Math class
class Math:
    @staticmethod
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True


# Testing Math
print(Math.is_prime(7))  
print(Math.is_prime(10))  
print("-" * 30)


# Account class
class Account:
    def __init__(self, balance):  
        self._balance = balance   

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self._balance = amount
        else:
            print(" Balance cannot be negative!")



acc1 = Account(1000)
print("Current Balance:", acc1.balance)
acc1.balance = 2000
print("Updated Balance:", acc1.balance)
acc1.balance = -100  
print("-" * 30)


# Book class
class Book:
    def __init__(self, title, author, price): 
        self.title = title
        self.author = author
        self.price = price

    def show_info(self):
        print(f"Title: {self.title}")
        print(f" Author: {self.author}")
        print(f" Price: Rs.{self.price}")
        print("-" * 25)


# Testing Book
book1 = Book("Python Basics", "salar ", 500)
book2 = Book("AI for Beginners", "jihan", 750)
book3 = Book("Data Science", "yaram", 900)

book1.show_info()
book2.show_info()
book3.show_info()

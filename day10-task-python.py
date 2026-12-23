class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        if not marks:
            raise ValueError("Marks cannot be empty")
        self.marks = marks

    def display(self):
        average = sum(self.marks) / len(self.marks)
        print(f"{self.name}: {average:.1f}")


s = Student("Meena", [72, 90, 84])
s.display()



class Wallet:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            return False
        self.__balance -= amount
        return True


wallet = Wallet(100)
rejected = []

operations = [
    ("withdraw", 70),
    ("deposit", 20),
    ("withdraw", 60),
    ("deposit", 0)
]

for i, (operation, amount) in enumerate(operations, 1):
    if operation == "deposit":
        result = wallet.deposit(amount)
    else:
        result = wallet.withdraw(amount)

    if not result:
        rejected.append(i)

print("Rejected:", rejected)
print("Balance:", wallet.balance)




from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def pay(self):
        pass


class SalariedEmployee(Employee):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def pay(self):
        return self.salary


class HourlyEmployee(Employee):
    def __init__(self, name, hours, rate):
        super().__init__(name)
        self.hours = hours
        self.rate = rate

    def pay(self):
        return self.hours * self.rate


employees = [
    SalariedEmployee("Ravi", 25000),
    HourlyEmployee("Anu", 80, 200)
]

total = 0

for employee in employees:
    amount = employee.pay()
    print(f"{employee.name}: {amount}")
    total += amount

print("Total:", total)




class AlertTracker:
    def __init__(self, threshold):
        self.__threshold = threshold

    def longest_streak(self, readings):
        longest = 0
        current = 0

        for value in readings:
            if self.is_alert(value):
                current += 1
                longest = max(longest, current)
            else:
                current = 0

        return longest


class HighAlert(AlertTracker):
    def is_alert(self, value):
        return value > self._AlertTracker__threshold


class LowAlert(AlertTracker):
    def is_alert(self, value):
        return value < self._AlertTracker__threshold


readings = [12, 14, 10, 8, 7, 6, 11]
threshold = 10

high = HighAlert(threshold)
low = LowAlert(threshold)

print("HighAlert:", high.longest_streak(readings))
print("LowAlert:", low.longest_streak(readings))



students = [
    ("Anu", 70, 80),
    ("Dev", 90, 75),
    ("Raj", 69, 95),
    ("Ira", 85, 90)
]

selected = list(filter(
    lambda s: s[1] >= 70 and s[2] >= 80,
    students
))

names = list(map(lambda s: s[0], selected))

print(names)



from functools import reduce

orders = [
    (50, 3),
    (20, 0),
    (-5, 4),
    (12, 5)
]

valid_orders = filter(
    lambda order: order[0] > 0 and order[1] > 0,
    orders
)

values = list(map(
    lambda order: order[0] * order[1],
    valid_orders
))

total = reduce(lambda a, b: a + b, values, 0)

print(total)
#question1
def fizzbuzz(n):
    
    for i in range(1, n-1):
        if i % 3 == 0 and i % 5 == 0:
            print("fizzbuzz")
        elif i % 5 == 0:
            print("buzz")
        elif i % 3 == 0:
            print("fizz")
        else:
            print(i)
            

n = int(input("enter a number: ")) 
fizzbuzz(n)
#question2
def count_vowels(s):
          vowel ="eioua"
          count = 0
          for char in (s):
            if char in vowel:
             count +=1
             print(f"number of vowel: {count}")
            
                 

w = input("enter a  word")
count_vowels(w)
#question3
def is_palindrome(s):
    clean = s.replace(" ", "")
    if clean == clean[::-1]:
        return True
    else:
        return False


print(is_palindrome("racecar"))
#question4
def find_duplicates(lst):
    seen = set()
    duplicates = set()
    
    for item in lst:
        if item in seen:
            duplicates.add(item)  
        else:
            seen.add(item)        
            
    return list(duplicates)  

print(find_duplicates([1, 2, 3, 2, 4, 3, 5]))  
print(find_duplicates([1, 2, 3]))              
print(find_duplicates([5, 5, 5]))             
    #question5
    import string

def word_frequency(text: str)  dict:
    cleaned_text = text.translate(str.maketrans("", "", string.punctuation))
    
    words = cleaned_text.lower().split()
    
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
        
    return freq
 #question6

 def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = {}
    for word in words:
        sorted_key = "".join(sorted(word))
        if sorted_key not in groups:
            groups[sorted_key] = []
        groups[sorted_key].append(word)
        
    return list(groups.values())

    #question7

    def read_numbers(filename: str)  list[int]:
    numbers = []
    try:
        with open(filename, 'r') as file:
            for line_num, line in enumerate(file, 1):
                clean_line = line.strip()
                if not clean_line:
                    continue
                try:
                    numbers.append(int(clean_line))
                except ValueError:
                    print(f"Warning: Line {line_num} ('{clean_line}') cannot be converted to an integer.")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return []
        
    return numbers

    #question8

    class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0):
        self.owner = owner
        self._balance = initial_balance

    @property
    def balance(self)  float:
        return self._balance

    def deposit(self, amount: float)  None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount: float)  None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount

    def __str__(self)  str:
        return f"BankAccount(owner={self.owner}, balance={self._balance})"

        #question9

        class Student:
    def __init__(self, name: str):
        self.name = name
        self.grades = {}

    def add_grade(self, subject: str, score: float) -> None:
        self.grades[subject] = score

    def average(self)  float:
        if not self.grades:
            return 0.0
        return sum(self.grades.values()) / len(self.grades)

    def highest(self)  tuple[str, float] | None:
        if not self.grades:
            return None
        subject = max(self.grades, key=self.grades.get)
        return (subject, self.grades[subject])

    def __repr__(self)  str:
        return f"Student(name='{self.name}', grades={len(self.grades)})"

        #question10

        from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self)  float:
        pass

    def describe(self)  None:
        print(f"I am a {self.__class__.__name__} with area {self.area():.2f}")


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self)  float:
        return 3.14159 * (self.radius ** 2)


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self)  float:
        return self.width * self.height


class Triangle(Shape):
    def __init__(self, base: float, height: float):
        self.base = base
        self.height = height

    def area(self) float:
        return 0.5 * self.base * self.height


def total_area(shapes: list[Shape])  float:
    return sum(shape.area() for shape in shapes)
  
  #question11

  from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name: str, base_salary: float = 0.0):
        self.name = name
        self.base_salary = base_salary

    @abstractmethod
    def pay(self)  float:
        pass


class FullTimeEmployee(Employee):
    def pay(self)  float:
        return self.base_salary


class PartTimeEmployee(Employee):
    def __init__(self, name: str, hourly_rate: float, hours_worked: float):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def pay(self) -> float:
        return self.hourly_rate * self.hours_worked


class ContractEmployee(Employee):
    def __init__(self, name: str, base_salary: float, bonus: float):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def pay(self)  float:
        return self.base_salary + self.bonus


def print_payroll(employees: list[Employee])  None:
    for emp in employees:
        print(f"Employee: {emp.name} | Pay: ${emp.pay():,.2f}")

        #question12

        from abc import ABC, abstractmethod

class NotificationChannel(ABC):
    @abstractmethod
    def send(self, message: str)  None:
        pass


class EmailChannel(NotificationChannel):
    def __init__(self, smtp_server: str):
        self.smtp_server = smtp_server

    def send(self, message: str)  None:
        print(f"Sending Email via {self.smtp_server}: {message}")


class SMSChannel(NotificationChannel):
    def __init__(self, phone_number: str):
        self.phone_number = phone_number

    def send(self, message: str)  None:
        print(f"Sending SMS to {self.phone_number}: {message}")


class NotificationService:
    def __init__(self):
        self.channels: list[NotificationChannel] = []

    def add_channel(self, channel: NotificationChannel) -> None:
        self.channels.append(channel)

    def notify_all(self, message: str) -> None:
        for channel in self.channels:
            channel.send(message)

            #question13

            class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance.logs = []
        return cls._instance

    def log(self, level: str, message: str) -> None:
        self.logs.append(f"[{level.upper()}] {message}")

    def get_logs(self)  list[str]:
        return self.logs
   
   #question14

   def is_valid(s: str)  bool:
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}

    for char in s:
        if char in mapping.values():
            stack.append(char)
        elif char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False

    return len(stack) == 0

#question15

def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


'''Question 1: Employee Details
Write a Python program to create a class named Employee.
Requirements:
Create a class variable company = "Infosys".
Create a constructor with three parameters: name, age, and salary.
Initialize them using instance variables.
Create a method named display() to display all employee details, including the company name.
Create two employee objects:

Employee 1: Anu, 25, 30000
Employee 2: Rahul, 28, 45000

Call the display method for both objects.'''

class Employee:
    __company = "Infosys"

    def __init__(self,name,age,salary):
        self.name = name
        self.age = age
        self.salary = salary

    def display(self):
        print("=============================")
        print("Name is",self.name)
        print("Age is",self.age)
        print(f"Salary is {self.salary:,.2f}")
        print("Company name is", self.__company)
        print("=============================")

e1 = Employee("Sneha",30,50000)
e2 = Employee("Maya", 28, 48000)
print ("*** Q1: Employee details ***")
#print("\n")
e1.display()
e2.display()
print("\n")

'''Question 2: Mobile Details
Write a Python program to create a class named Mobile.

Requirements:
Create a class variable brand = "Samsung".
Create a constructor with model, price, and color.
Create a method named display() to display all mobile details.

Create three mobile objects:

Galaxy S24, 75000, Black
Galaxy A55, 40000, Blue
Galaxy M35, 20000, Green

Display the details of all three mobiles.'''

class Mobile:
    __brand= "Samsung"

    def __init__(self,model,price,color):
        self.model = model
        self.price = price
        self.color = color
    
    def display(self):
        print("=============================")
        print("Model is",self.model)
        print(f"Price is {self.price:,.2f}")
        print("Color is",self.color)
        print("Brand is",self.__brand)
        print("=============================")

print ("*** Q2: Mobile details ***")
#print("\n")
m1 = Mobile("Galaxy S24",75000,"Black")
m1.display()
m2 = Mobile("Galaxy A55",40000,"Blue")
m2.display()
m3 = Mobile("Galaxy M35",20000,"Green")
m3.display()
print("\n")

'''Question 3: Book Details
Write a Python program to create a class named Book.

Requirements:

Create a class variable library = "Central Library".
Create a constructor with bookname, author, and price.
Create a method named display() to print all book details.

Create two book objects:
Python Basics, John, 450
Java Programming, James, 600

Display both book details.'''

class Book:
    __library = "Central Library"

    def __init__(self,bookname,author,price):
        self.bookname = bookname
        self.author = author
        self.price = price
    
    def display(self):
        print("============================")
        print("Book name is ", self.bookname)
        print("Author is",self.author)
        print(f"Price is {self.price:,.2f}")
        print("Library is",self.__library)
        print("============================")
        
b1 = Book("Python Basics", "John", 450)
b2 = Book("Java Programming", "James", 600)
print("*** Q3: Book details ***")
b1.display()
b2.display()

'''Question 4: College Student
Write a Python program to create a class named CollegeStudent.

Requirements:
Create a class variable college = "ABC College".
Create a constructor with name, rollno, and department.
Create a method named display() to display student details.

Create three student objects:
Amal, 101, Computer Science
Anu, 102, Commerce
Rahul, 103, Mathematics

Display all student details. '''

class Student:
    __college = "ABC College"

    def __init__(self,name,rollno,department):
        self.name = name
        self.rollno = rollno
        self.department = department
    
    def display(self):
         print("============================")
         print("Student name is",self.name)
         print("Roll number is",self.rollno)
         print("Department is",self.department)
         print("College is",self.__college)
         print("============================")

s1 = Student("Amal", 101, "Computer Science")
s2 = Student("Anu", 102, "Commerce")
s3 = Student("Rahul", 103, "Mathematics")
print("*** Q4: College Student Details ***")
s1.display()
s2.display()
s3.display()

'''Question 5: Car Details
Write a Python program to create a class named Car.

Requirements:
Create a class variable fuel_type = "Petrol".
Create a constructor with brand, model, and price.
Create a method named display() to display car details.

Create two car objects:
Toyota, Fortuner, 3500000
Hyundai, Creta, 1800000
Display the details of both cars.'''

class Car:
    __fuel_type = "Petrol"

    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price
    
    def display(self):
         print("============================")
         print("Car Brand Name is", self.brand)
         print("Car Model is", self.model)
         print(f"Car price is {self.price:,.2f}")
         print("Car fuel type is", self.__fuel_type)
         print("============================")

c1 = Car("Toyota", "Fortuner", 3500000)
c2 = Car("Hyundai", "Creta", 1800000)
print("*** Q5: Car Details ***")
c1.display()
c2.display()